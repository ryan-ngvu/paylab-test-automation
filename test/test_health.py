import httpx

from paylab_test.config import BASE_URL, PROVIDER_URL


def test_health_check():
    response = httpx.get(f"{BASE_URL}/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_health_check_mock_payment_provider():
    response = httpx.get(f"{PROVIDER_URL}/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
