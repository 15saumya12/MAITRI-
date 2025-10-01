from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from ..db import get_db
from .. import models, schemas


router = APIRouter()


@router.get("/{astronaut_id}", response_model=List[schemas.AlertOut])
def list_alerts(astronaut_id: int, db: Session = Depends(get_db)):
    return (
        db.query(models.Alert)
        .filter(models.Alert.astronaut_id == astronaut_id)
        .order_by(models.Alert.timestamp.desc())
        .limit(100)
        .all()
    )


@router.post("/", response_model=schemas.AlertOut)
def create_alert(payload: schemas.AlertCreate, db: Session = Depends(get_db)):
    alert = models.Alert(**payload.dict())
    db.add(alert)
    db.commit()
    db.refresh(alert)
    return alert


