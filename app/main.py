from fastapi import FastAPI

app = FastAPI(title="Coaching Fee Reminder API")


@app.get("/")
def root():
    return {
        "message": "Coaching Fee Reminder API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "OK"
    }
