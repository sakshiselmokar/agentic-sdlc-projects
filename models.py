from sqlalchemy import Column, Integer, String, Boolean, Time
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Alarm(Base):
    __tablename__ = "alarms"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    time = Column(String, index=True)  # store as HH:MM string for simplicity
    repeat_daily = Column(Boolean, default=False)
