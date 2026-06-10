from pydantic import BaseModel

class AlarmCreate(BaseModel):
    user_id: int
    time: str
    repeat_daily: bool = False

class AlarmOut(AlarmCreate):
    id: int

    class Config:
        orm_mode = True
