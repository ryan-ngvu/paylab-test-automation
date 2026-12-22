import httpx

from paylab_test.config import BASE_URL, USERS


def login(username):
    response = httpx.post(
        f"{BASE_URL}/auth/token",
        json={"username": username, "password": USERS[username]},
    )

    assert response.status_code == 200, response.text
    return response.json()["access_token"]
