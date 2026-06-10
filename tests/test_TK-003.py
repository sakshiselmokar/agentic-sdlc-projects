from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_calculator_ui_contains_two_inputs():
    response = client.get('/')
    assert response.status_code == 200
    html = response.text
    assert '<input type="number" id="num1"' in html
    assert '<input type="number" id="num2"' in html

def test_calculator_ui_contains_operation_buttons():
    response = client.get('/')
    html = response.text
    for label in ['Add', 'Sub', 'Mul', 'Div']:
        assert f'>{label}<' in html

def test_calculator_ui_contains_result_area():
    response = client.get('/')
    html = response.text
    assert 'id="result"' in html
