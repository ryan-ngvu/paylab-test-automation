import httpx
import pytest

from paylab_test.config import BASE_URL, USERS


@pytest.mark.parametrize(
    "username, expected_role",
    [("alice", "customer"), ("bob", "customer"), ("admin", "admin")],
)
def test_login_return_role(username, expected_role):
    response = httpx.post(
        f"{BASE_URL}/auth/token",
        json={"username": username, "password": USERS[username]},
    )

    assert response.status_code == 200, response.text
    body = response.json()
    assert body["token_type"] == "bearer"
    assert body["role"] == expected_role
    assert body["access_token"] != ""
