import requests

USER_SERVICE_URL = 'http://user-management:8000'

def get_user_info(user_id):
    resp = requests.get(f'{USER_SERVICE_URL}/users/{user_id}')
    if resp.status_code == 200:
        return resp.json()
    return None
