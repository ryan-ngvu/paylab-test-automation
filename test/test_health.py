import httpx

def test_health_check():
    response = httpx.get("http://localhost:8000/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_health_check_mock_payment_provider():
    response = httpx.get("http://localhost:8000/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}