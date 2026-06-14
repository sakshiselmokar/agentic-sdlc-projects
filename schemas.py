from pydantic import BaseModel

class Holiday(BaseModel):
    name: str
    date: str
    month: str
    year: int
    type: str
    description: str
    
    class Config:
        orm_mode = True

class CalendarMonth(BaseModel):
    month: str
    year: int
    holidays: list[Holiday]