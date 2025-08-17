import requests

COMMENTS_SERVICE_URL = 'http://comments-service:8000'

def cascade_delete_comments(video_id):
    resp = requests.delete(f'{COMMENTS_SERVICE_URL}/comments/video/{video_id}')
    return resp.status_code == 200
