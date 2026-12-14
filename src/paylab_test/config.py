import os

BASE_URL = os.getenv("PAYLAB_URL", "http://localhost:8000")
PROVIDER_URL = os.getenv("PAYLAB_PROVIDER_URL", "http://localhost:8001")

USERS = {
    "alice": "alice123",
    "bob": "bob123",
    "admin": "admin123"
}
