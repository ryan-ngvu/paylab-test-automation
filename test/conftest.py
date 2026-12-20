import httpx
import pytest

from paylab_test.config import BASE_URL, USERS


def login(username):
    response = httpx.post(
        f"{BASE_URL}/auth/token",
        json={"username": username, "password": USERS[username]},
    )

    assert response.status_code == 200, response.text
    return response.json()["access_token"]


@pytest.fixture
def alice():
    token = login("alice")
    client = httpx.Client(
        base_url=BASE_URL, headers={"Authorization": f"Bearer {token}"}
    )
    yield client
    client.close()


@pytest.fixture
def bob():
    token = login("bob")
    client = httpx.Client(
        base_url=BASE_URL, headers={"Authorization": f"Bearer {token}"}
    )
    yield client
    client.close()


@pytest.fixture
def admin():
    token = login("admin")
    client = httpx.Client(
        base_url=BASE_URL, headers={"Authorization": f"Bearer {token}"}
    )
    yield client
    client.close()


@pytest.fixture
def products():
    response = httpx.get(f"{BASE_URL}/products")
    return response.json()["items"]
