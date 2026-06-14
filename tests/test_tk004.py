from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_next_month_navigation():
    response = client.get("/api/calendar/next")
    assert response.status_code == 200
    assert response.json()["month"] == "February"
    assert response.json()["year"] == 2023

def test_previous_month_navigation():
    response = client.get("/api/calendar/previous")
    assert response.status_code == 200
    assert response.json()["month"] == "December"
    assert response.json()["year"] == 2022

def test_month_year_displayed():
    response = client.get("/api/calendar/current")
    assert response.status_code == 200
    assert "month" in response.json()
    assert "year" in response.json()

def test_holidays_update():
    current = client.get("/api/calendar/current").json()
    next_month = client.get("/api/calendar/next").json()
    assert current["month"] != next_month["month"]
    assert "holidays" in next_month