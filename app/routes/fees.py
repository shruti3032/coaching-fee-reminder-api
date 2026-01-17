from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import date

from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/fees", tags=["Fees"])


@router.post("/", response_model=schemas.FeeResponse)
def create_fee(fee: schemas.FeeCreate, db: Session = Depends(get_db)):
    db_fee = models.Fee(
        student_id=fee.student_id,
        amount=fee.amount,
        due_date=fee.due_date
    )
    db.add(db_fee)
    db.commit()
    db.refresh(db_fee)
    return db_fee


@router.get("/due", response_model=list[schemas.FeeResponse])
def get_due_fees(db: Session = Depends(get_db)):
    today = date.today()
    return db.query(models.Fee).filter(
        models.Fee.due_date < today,
        models.Fee.status == "PENDING"
    ).all()


@router.post("/{fee_id}/mark-paid")
def mark_fee_paid(fee_id: int, db: Session = Depends(get_db)):
    fee = db.query(models.Fee).get(fee_id)
    fee.status = "PAID"
    db.commit()
    return {"message": "Fee marked as paid"}
