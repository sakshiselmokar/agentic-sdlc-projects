import os
from fastapi.testclient import TestClient
from main import app
from database import engine, SessionLocal
from models import Base, Alarm

# Use in-memory SQLite for tests
os.environ["DATABASE_URL"] = "sqlite:///:memory:"
# Recreate engine with new env var
from database import engine as test_engine
from sqlalchemy.orm import sessionmaker
TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)

# Create tables
Base.metadata.create_all(bind=test_engine)

client = TestClient(app)

def test_user_can_choose_repeat():
    payload = {"user_id": 1, "time": "08:00", "repeat_daily": True}
    response = client.post("/alarms", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["repeat_daily"] is True
    assert data["time"] == "08:00"

def test_alarm_repeats_daily():
    # Retrieve the alarm and check repeat flag
    response = client.get("/alarms")
    alarms = response.json()
    assert len(alarms) == 1
    alarm = alarms[0]
    assert alarm["repeat_daily"] is True

def test_user_can_edit_recurrence():
    # Update to non-repeating
    payload = {"user_id": 1, "time": "08:00", "repeat_daily": False}
    response = client.put("/alarms/1", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["repeat_daily"] is False

def test_user_can_delete_recurrence():
    response = client.delete("/alarms/1")
    assert response.status_code == 200
    # Ensure no alarms remain
    response = client.get("/alarms")
    assert response.json() == []
