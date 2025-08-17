from fastapi import APIRouter, UploadFile, File, Response
import os
from fastapi.responses import StreamingResponse, FileResponse, JSONResponse
import random
import string
from app.video_model import Video
from app.video_crud import (
    get_videos_by_user,
    get_video_by_id,
    update_video_metadata,
    delete_video_by_id,
    add_video,
    delete_videos_by_user,
    get_all_videos
)
from app.services.thumbnail import generate_thumbnail
from app.services.user_client import get_user_info
from app.services.comments_client import cascade_delete_comments

STATIC_DIR = os.environ.get("STATIC_DIR", os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'static')))
VIDEO_DIR = os.path.join(STATIC_DIR, 'videos')
THUMBNAIL_DIR = os.path.join(STATIC_DIR, 'thumbnails')
os.makedirs(VIDEO_DIR, exist_ok=True)
os.makedirs(THUMBNAIL_DIR, exist_ok=True)

router = APIRouter()

# List videos uploaded by a specific user
@router.get('/users/{user_id}/videos')
def list_user_videos(user_id: int):
    videos = get_videos_by_user(user_id)
    return [{
        'video_id': v.video_id,
        'title': v.title,
        'description': v.description,
        'video_path': v.video_path,
        'thumbnail_path': v.thumbnail_path
    } for v in videos]

# Get metadata for a specific video
@router.get('/videos/{video_id}')
def get_video_metadata(video_id: int):
    video = get_video_by_id(video_id)
    if not video:
        return JSONResponse({'error': 'Video not found'}, status_code=404)
    uploader = get_user_info(video.user_id)
    return {
        'video_id': video.video_id,
        'title': video.title,
        'description': video.description,
        'video_path': video.video_path,
        'thumbnail_path': video.thumbnail_path,
        'uploader': uploader
    }

# Stream or download the video file
@router.get('/videos/{video_id}/stream')
def stream_video(video_id: int):
    import mimetypes
    video = get_video_by_id(video_id)
    if not video or not os.path.exists(video.video_path):
        return JSONResponse({'error': 'Video not found'}, status_code=404)
    mime_type, _ = mimetypes.guess_type(video.video_path)
    def iterfile():
        with open(video.video_path, mode='rb') as file_like:
            while True:
                chunk = file_like.read(1024 * 1024)  # 1MB chunks
                if not chunk:
                    break
                yield chunk
    return StreamingResponse(iterfile(), media_type=mime_type or 'application/octet-stream')

# Update metadata for a video
@router.put('/videos/{video_id}')
def update_video(video_id: int, title: str = None, description: str = None):
    video = update_video_metadata(video_id, title, description)
    if not video:
        return JSONResponse({'error': 'Video not found'}, status_code=404)
    return {'message': 'Video updated'}

# Delete a video and its file
@router.delete('/videos/{video_id}')
def delete_video(video_id: int):
    video = get_video_by_id(video_id)
    if not video:
        return JSONResponse({'error': 'Video not found'}, status_code=404)
    # Delete video file
    if video.video_path and os.path.exists(video.video_path):
        os.remove(video.video_path)
    # Delete thumbnail
    if video.thumbnail_path and os.path.exists(video.thumbnail_path):
        os.remove(video.thumbnail_path)
    # Cascade delete comments (return warning if fails)
    warning = None
    try:
        cascade_delete_comments(video_id)
    except Exception as e:
        warning = f"Warning: Comments service error: {str(e)}"
    delete_video_by_id(video_id)
    response = {'message': 'Video deleted'}
    if warning:
        response['warning'] = warning
    return response

# Get video thumbnail
@router.get('/videos/{video_id}/thumbnail')
def get_thumbnail(video_id: int):
    video = get_video_by_id(video_id)
    if not video or not video.thumbnail_path or not os.path.exists(video.thumbnail_path):
        return JSONResponse({'error': 'Thumbnail not found'}, status_code=404)
    return FileResponse(video.thumbnail_path, media_type='image/jpeg')

# Upload video
@router.post('/videos/upload')
def upload_video(user_id: int, file: UploadFile = File(...), title: str = '', description: str = ''):
    # Generate random string for uniqueness
    rand_str = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    # Save video file
    video_filename = f"{user_id}_{rand_str}_{file.filename}"
    video_path = os.path.join(VIDEO_DIR, video_filename)
    with open(video_path, 'wb') as f:
        f.write(file.file.read())
    # Generate thumbnail
    thumbnail_filename = f"thumb_{user_id}_{rand_str}_{file.filename}.jpg"
    thumbnail_path = os.path.join(THUMBNAIL_DIR, thumbnail_filename)
    generate_thumbnail(video_path, thumbnail_path)
    # Store metadata
    video = add_video(user_id, title, description, video_path, thumbnail_path)
    return {'video_id': video.video_id, 'message': 'Video uploaded'}

# List all videos
@router.get('/videos')
def list_all_videos():
    videos = get_all_videos()
    return [
        {
            'video_id': v.video_id,
            'title': v.title,
            'description': v.description,
            'video_path': v.video_path,
            'thumbnail_path': v.thumbnail_path,
            'user_id': v.user_id,
            'uploader': get_user_info(v.user_id)
        }
        for v in videos
    ]

# Delete all videos for a user
@router.delete('/users/{user_id}/videos')
def delete_all_user_videos(user_id: int):
    videos = get_videos_by_user(user_id)
    deleted_count = 0
    for video in videos:
        # Delete video file
        if video.video_path and os.path.exists(video.video_path):
            os.remove(video.video_path)
        # Delete thumbnail
        if video.thumbnail_path and os.path.exists(video.thumbnail_path):
            os.remove(video.thumbnail_path)
        # Cascade delete comments
        try:
            cascade_delete_comments(video.video_id)
        except Exception:
            pass
        deleted_count += 1
    delete_videos_by_user(user_id)
    return {'message': f'Deleted {deleted_count} videos for user {user_id}'}
