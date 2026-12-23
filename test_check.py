import requests

def test_smoke():
    response = requests.get("https://httpbin.org")
    assert response.status_code == 200
