from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_holiday_details_endpoint():
    response = client.get("/api/holiday/1")
    assert response.status_code == 200
    assert "name" in response.json()
    assert "type" in response.json()
    assert "description" in response.json()

def test_holiday_type_included():
    response = client.get("/api/holiday/1")
    assert response.json()["type"] == "National Holiday"

def test_holiday_description_included():
    response = client.get("/api/holiday/1")
    assert "Constitution" in response.json()["description"]