from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_password_field_is_present_type_password_and_required():
    response = client.get("/login")
    assert response.status_code == 200
    # Ensure password input exists, is of type password and required
    assert '<input type="password"' in response.text
    assert 'name="password"' in response.text
    assert 'required' in response.text

def test_password_field_has_minlength_of_8():
    response = client.get("/login")
    assert response.status_code == 200
    # Check minlength attribute
    assert 'minlength="8"' in response.text
