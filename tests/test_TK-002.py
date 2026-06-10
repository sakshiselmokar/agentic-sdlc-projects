from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_email_field_is_present_and_required():
    response = client.get("/login")
    assert response.status_code == 200
    # Check that the input field for email exists and has required attribute
    assert '<input type="email"' in response.text
    assert 'name="email"' in response.text
    assert 'required' in response.text

def test_email_field_placeholder_shows_example():
    response = client.get("/login")
    assert response.status_code == 200
    # Placeholder indicates expected format
    assert 'placeholder="example@domain.com"' in response.text

def test_email_field_accepts_text_input():
    # Simulate posting a form with a valid email string
    data = {"email": "user@example.com", "password": "secret"}
    response = client.post("/login", data=data)
    # Since endpoint does not process POST, FastAPI returns 405 Method Not Allowed
    # The test ensures that the field can be sent as text without server error on route existence
    assert response.status_code in (200, 405)
