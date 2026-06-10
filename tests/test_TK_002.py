from fastapi.testclient import TestClient
from main import app
from utils import get_test_db, MockNotificationService, Item

client = TestClient(app)

def test_utils_can_provide_test_db_and_perform_crud():
    # Obtain a fresh test DB session
    db = get_test_db()
    # Create
    new_item = Item(name="test-item")
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    assert new_item.id is not None
    # Read
    fetched = db.query(Item).filter(Item.id == new_item.id).first()
    assert fetched.name == "test-item"
    # Update
    fetched.name = "updated"
    db.commit()
    db.refresh(fetched)
    assert fetched.name == "updated"
    # Delete
    db.delete(fetched)
    db.commit()
    assert db.query(Item).filter(Item.id == new_item.id).first() is None
    db.close()

def test_mock_notification_service_can_simulate_triggers():
    mock_service = MockNotificationService()
    result = mock_service.send(user_id=123, message="Wake up!")
    assert result is True
    assert mock_service.sent == [(123, "Wake up!")]
