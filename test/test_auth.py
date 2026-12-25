import httpx
import pytest

from paylab_test.config import BASE_URL, USERS


@pytest.mark.parametrize(
    "username, expected_role",
    [("alice", "customer"), ("bob", "customer"), ("admin", "admin")],
)
def test_login_returns_role(username, expected_role):
    response = httpx.post(
        f"{BASE_URL}/auth/token",
        json={"username": username, "password": USERS[username]},
    )

    assert response.status_code == 200, response.text
    body = response.json()
    assert body["token_type"] == "bearer"
    assert body["role"] == expected_role
    assert body["access_token"] != ""


@pytest.mark.parametrize(
    "username, password",
    [("alice", "customer"), ("bob222", "customer"), ("admin", "")],
    ids=["wrong_password", "unknown_user", "empty_password"],
)
def test_bad_credentials(username, password):
    response = httpx.post(
        f"{BASE_URL}/auth/token",
        json={"username": username, "password": password},
    )

    assert response.status_code == 401, response.text
    body = response.json()
    assert body["error"] == "invalid_credentials"
    assert body["message"] == "Invalid username or password"
    assert "access_token" not in body


def test_login_rejects_unknown_fields():
    response = httpx.post(
        f"{BASE_URL}/auth/token",
        json={"username": "alice", "password": "alice123", "extra_field": "value"},
    )

    assert response.status_code == 422, response.text
    body = response.json()
    error = body["details"][0]
    assert body["error"] == "validation_error"
    assert body["message"] == "Request validation failed"
    assert error["loc"] == ["body", "extra_field"]
    assert error["type"] == "extra_forbidden"


def test_alice_can_list_orders(alice):
    response = alice.get("/orders")
    assert response.status_code == 200, response.text


@pytest.mark.parametrize(
    "headers",
    [
        {"Authorization": "Bearer invalid_token"},
        {"Authorization": "Basic sadasdasd"},
        {},
    ],
    ids=["garbage_token", "wrong_scheme", "no_header"],
)
def test_requests_without_valid_token_are_rejected(headers):
    response = httpx.get(f"{BASE_URL}/orders", headers=headers)

    assert response.status_code == 401, response.text
    assert response.json()["error"] == "unauthorized"


def test_customer_cannot_list_vouchers(alice):
    response = alice.get("/vouchers")

    assert response.status_code == 403, response.text
    assert response.json()["error"] == "forbidden"


@pytest.mark.parametrize(
    "suffix", ["", "/payments", "/refunds"], ids=["order", "payments", "refunds"]
)
def test_customer_cannot_see_other_customers_orders(alice, bob_order, suffix):
    response = alice.get(f"/orders/{bob_order}{suffix}")

    assert response.status_code == 404, response.text
    assert response.json()["error"] == "not_found"


def test_admin_can_read_any_order(admin, bob_order):
    response = admin.get(f"/orders/{bob_order}")

    assert response.status_code == 200, response.text
    body = response.json()
    assert body["order_id"] == bob_order
    assert body["customer"] == "bob"
