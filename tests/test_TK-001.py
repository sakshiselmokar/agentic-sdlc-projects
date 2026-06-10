import time
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_login_page_loads_under_2_seconds():
    start = time.time()
    response = client.get("/login")
    duration = time.time() - start
    assert response.status_code == 200
    assert duration < 2

def test_login_page_url_and_header():
    response = client.get("/login")
    assert response.status_code == 200
    assert "<h1>Sign In</h1>" in response.text
