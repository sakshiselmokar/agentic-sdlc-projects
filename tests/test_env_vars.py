import os
from fastapi.testclient import TestClient
from main import app

# Set an environment variable before importing database
os.environ["DATABASE_URL"] = "sqlite:///./custom.db"

# Import after setting env var
from database import DATABASE_URL

client = TestClient(app)

def test_health_endpoint_returns_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_database_url_is_read_from_env():
    assert DATABASE_URL == "sqlite:///./custom.db"
