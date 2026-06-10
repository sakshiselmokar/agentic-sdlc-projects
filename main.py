from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import engine, SessionLocal
from models import Base, Alarm
from schemas import AlarmCreate, AlarmOut

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create tables
Base.metadata.create_all(bind=engine)

# Dependency

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.post("/alarms", response_model=AlarmOut)
async def create_alarm(alarm: AlarmCreate, db: Session = Depends(get_db)):
    db_alarm = Alarm(user_id=alarm.user_id, time=alarm.time, repeat_daily=alarm.repeat_daily)
    db.add(db_alarm)
    db.commit()
    db.refresh(db_alarm)
    return db_alarm

@app.get("/alarms", response_model=list[AlarmOut])
async def read_alarms(db: Session = Depends(get_db)):
    return db.query(Alarm).all()

@app.put("/alarms/{alarm_id}", response_model=AlarmOut)
async def update_alarm(alarm_id: int, alarm: AlarmCreate, db: Session = Depends(get_db)):
    db_alarm = db.query(Alarm).filter(Alarm.id == alarm_id).first()
    if not db_alarm:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Alarm not found")
    db_alarm.time = alarm.time
    db_alarm.repeat_daily = alarm.repeat_daily
    db.commit()
    db.refresh(db_alarm)
    return db_alarm

@app.delete("/alarms/{alarm_id}")
async def delete_alarm(alarm_id: int, db: Session = Depends(get_db)):
    db_alarm = db.query(Alarm).filter(Alarm.id == alarm_id).first()
    if not db_alarm:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Alarm not found")
    db.delete(db_alarm)
    db.commit()
    return {"detail": "Alarm deleted"}
