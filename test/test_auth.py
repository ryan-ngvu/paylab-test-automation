import httpx

from paylab_test.config import BASE_URL


def test_alice_can_login():
    response = httpx.post(
        f"{BASE_URL}/auth/token",
        json={"username": "alice", "password": "alice123"},
    )

    assert response.status_code == 200, response.text
    body = response.json()
    assert body["token_type"] == "bearer"
    assert body["role"] == "customer"
    assert body["access_token"] != ""


def test_admin_can_login():
    response = httpx.post(
        f"{BASE_URL}/auth/token",
        json={"username": "admin", "password": "admin123"},
    )

    assert response.status_code == 200, response.text
    body = response.json()
    assert body["token_type"] == "bearer"
    assert body["role"] == "admin"
    assert body["access_token"] != ""
