from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import date

from ..database import get_db
from .. import models

router = APIRouter(prefix="/reminders", tags=["Reminders"])


@router.post("/send")
def send_reminders(db: Session = Depends(get_db)):
    today = date.today()

    due_fees = db.query(models.Fee).filter(
        models.Fee.due_date < today,
        models.Fee.status == "PENDING"
    ).all()

    sent = []

    for fee in due_fees:
        student = db.query(models.Student).get(fee.student_id)

        # 🔔 Simulated reminder
        print(
            f"Reminder sent to {student.name} "
            f"({student.phone_number}) "
            f"for ₹{fee.amount}"
        )

        log = models.ReminderLog(fee_id=fee.id)
        db.add(log)
        sent.append(fee.id)

    db.commit()
    return {"reminders_sent_for_fee_ids": sent}
