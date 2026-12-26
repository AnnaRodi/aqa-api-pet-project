import requests

def test_get_users():
    response = requests.get("https://jsonplaceholder.typicode.com/users", timeout=10)

    assert response.status_code == 200

    users = response.json()
    # pprint.pprint(users)
    assert isinstance(users, list)
    assert len(users)>0

    assert "id" in users[0]
    assert "email" in users[0]
    assert "username" in users[0]

    assert "@" in users[0].get("email", "")
        



  