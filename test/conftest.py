import httpx
import pytest

from paylab_test.config import BASE_URL


@pytest.fixture
def products():
    response = httpx.get(f"{BASE_URL}/products")
    return response.json()["items"]
