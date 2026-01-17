from fastapi import FastAPI

from .database import engine, Base
from .routes import students, fees, remainders

app = FastAPI(title="Coaching Fee Reminder API")

# Create DB tables
Base.metadata.create_all(bind=engine)

app.include_router(students.router)
app.include_router(fees.router)
app.include_router(remainders.router)

@app.get("/")
def root():
    return {"message": "Coaching Fee Reminder API is running"}
