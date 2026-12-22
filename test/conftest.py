import httpx
import pytest

from paylab_test.auth import login
from paylab_test.config import BASE_URL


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
