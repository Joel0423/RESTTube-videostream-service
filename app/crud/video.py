from app.models.video import Video
from app.db.session import SessionLocal


def get_videos_by_user(user_id):
    db = SessionLocal()
    videos = db.query(Video).filter(Video.user_id == user_id).all()
    db.close()
    return videos

def get_all_videos():
    db = SessionLocal()
    videos = db.query(Video).all()
    db.close()
    return videos

def get_video_by_id(video_id):
    db = SessionLocal()
    video = db.query(Video).filter(Video.video_id == video_id).first()
    db.close()
    return video

def update_video_metadata(video_id, title=None, description=None):
    db = SessionLocal()
    video = db.query(Video).filter(Video.video_id == video_id).first()
    if not video:
        db.close()
        return None
    if title:
        video.title = title
    if description:
        video.description = description
    db.commit()
    db.refresh(video)
    db.close()
    return video

def delete_video_by_id(video_id):
    db = SessionLocal()
    video = db.query(Video).filter(Video.video_id == video_id).first()
    if not video:
        db.close()
        return None
    db.delete(video)
    db.commit()
    db.close()
    return video

def add_video(user_id, title, description, video_path, thumbnail_path):
    db = SessionLocal()
    video = Video(user_id=int(user_id), title=title, description=description, video_path=video_path, thumbnail_path=thumbnail_path)
    db.add(video)
    db.commit()
    db.refresh(video)
    db.close()
    return video

def delete_videos_by_user(user_id):
    db = SessionLocal()
    videos = db.query(Video).filter(Video.user_id == user_id).all()
    for video in videos:
        db.delete(video)
    db.commit()
    db.close()
    return len(videos)
