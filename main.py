from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create static directory if it doesn't exist
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/api/calendar/current")
async def get_current_month():
    return {"month": "January", "year": 2023, "holidays": []}

@app.get("/api/calendar/next")
async def get_next_month():
    return {"month": "February", "year": 2023, "holidays": []}

@app.get("/api/calendar/previous")
async def get_previous_month():
    return {"month": "December", "year": 2022, "holidays": []}

@app.get("/api/holiday/{holiday_id}")
async def get_holiday_details(holiday_id: int):
    return {
        "name": "Republic Day",
        "date": "2023-01-26",
        "type": "National Holiday",
        "description": "Celebrates the adoption of the Constitution of India"
    }