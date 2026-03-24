from utils.api_client import get_request

def test_negative_cases():
    base_url = "https://jsonplaceholder.typicode.com"
    endpoint = "/invalid_endpoint"
    response = get_request(base_url, endpoint)
    assert response.status_code == 404, "Status code is not 404"

