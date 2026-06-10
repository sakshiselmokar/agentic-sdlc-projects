from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_operation_buttons_have_click_handler_and_active_class():
    response = client.get('/')
    assert response.status_code == 200
    html = response.text
    # Ensure buttons have the op-btn class
    for btn_id in ['add', 'sub', 'mul', 'div']:
        assert f'id="{btn_id}"' in html
        assert 'class="op-btn"' in html
    # Ensure the script contains logic to remove and add 'active' class
    assert "buttons.forEach(b => b.classList.remove('active'))" in html
    assert "btn.classList.add('active')" in html
