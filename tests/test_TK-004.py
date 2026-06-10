from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_non_numeric_input_shows_error():
    response = client.post("/validate", json={"num1": "abc", "num2": "5"})
    assert response.status_code == 400
    assert "numeric" in response.json()["detail"]

def test_empty_fields_treated_as_zero():
    response = client.post("/validate", json={"num1": "", "num2": ""})
    assert response.status_code == 200
    assert response.json() == {"ok": True}

def test_error_clears_when_valid_input_entered():
    # First invalid
    response1 = client.post("/validate", json={"num1": "x", "num2": "2"})
    assert response1.status_code == 400
    # Then valid
    response2 = client.post("/validate", json={"num1": "3", "num2": "2"})
    assert response2.status_code == 200
    assert response2.json() == {"ok": True}
