from sqlalchemy import Column, Integer, String, Date
from database import Base

class Holiday(Base):
    __tablename__ = "holidays"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    date = Column(Date)
    month = Column(String)
    year = Column(Integer)
    type = Column(String)
    description = Column(String)