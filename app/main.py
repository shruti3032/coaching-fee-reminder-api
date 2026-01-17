from fastapi import FastAPI

from .database import engine, Base
from .routes import students

app = FastAPI(title="Coaching Fee Reminder API")

# Create DB tables
Base.metadata.create_all(bind=engine)

app.include_router(students.router)


@app.get("/")
def root():
    return {"message": "Coaching Fee Reminder API is running"}
