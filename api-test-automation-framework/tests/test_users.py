from utils.api_client import get_request

def test_get_users():
    base_url = "https://jsonplaceholder.typicode.com"
    endpoint = "/users"
    response = get_request(base_url, endpoint)
    data = response.json()

    assert response.status_code == 200, "Status code is not 200"

    assert isinstance(data, list), "Data is not a list"

    assert len(data) > 0, "Data is empty"
    first_user = data[0]
    assert isinstance(first_user, dict), "first_user is not a dictionary"

    verify_key_list = ["id", "name", "username", "email"]

    for key in verify_key_list:
        assert key in first_user, f"Key named {key} is missing in first_user"
