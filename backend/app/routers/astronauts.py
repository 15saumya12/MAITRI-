from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..db import get_db
from .. import models, schemas


router = APIRouter()


@router.get("/", response_model=List[schemas.AstronautOut])
def list_astronauts(db: Session = Depends(get_db)):
    return db.query(models.Astronaut).all()


@router.post("/", response_model=schemas.AstronautOut)
def create_astronaut(payload: schemas.AstronautCreate, db: Session = Depends(get_db)):
    astro = models.Astronaut(**payload.dict())
    db.add(astro)
    db.commit()
    db.refresh(astro)
    return astro


@router.get("/{astronaut_id}", response_model=schemas.AstronautOut)
def get_astronaut(astronaut_id: int, db: Session = Depends(get_db)):
    astro = db.get(models.Astronaut, astronaut_id)
    if not astro:
        raise HTTPException(status_code=404, detail="Astronaut not found")
    return astro


