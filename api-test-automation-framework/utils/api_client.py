import requests

def get_request(base_url, endpoint):
    full_url = base_url + endpoint
    response = requests.get(full_url)
    return response