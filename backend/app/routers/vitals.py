from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from ..db import get_db
from .. import models, schemas


router = APIRouter()


@router.get("/{astronaut_id}", response_model=List[schemas.VitalOut])
def list_vitals(astronaut_id: int, db: Session = Depends(get_db)):
    return (
        db.query(models.Vital)
        .filter(models.Vital.astronaut_id == astronaut_id)
        .order_by(models.Vital.timestamp.desc())
        .limit(200)
        .all()
    )


@router.post("/", response_model=schemas.VitalOut)
def create_vital(payload: schemas.VitalCreate, db: Session = Depends(get_db)):
    vital = models.Vital(**payload.dict())
    db.add(vital)
    db.commit()
    db.refresh(vital)
    return vital


