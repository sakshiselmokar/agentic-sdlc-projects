from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# In‑memory SQLite engine for tests
TEST_ENGINE = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
Base = declarative_base()
TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=TEST_ENGINE)

class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)

def init_test_db():
    Base.metadata.create_all(bind=TEST_ENGINE)

def get_test_db():
    """Return a new session with a fresh in‑memory database."""
    init_test_db()
    return TestSessionLocal()

class MockNotificationService:
    """Simple mock that records sent notifications."""
    def __init__(self):
        self.sent = []

    def send(self, user_id: int, message: str) -> bool:
        self.sent.append((user_id, message))
        return True
