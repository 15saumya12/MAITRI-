from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from typing import List

from ..db import get_db
from ..schemas import AIChatRequest, AIChatResponse
from ..services import nlp, audio, vision, forecasting


router = APIRouter()


@router.post("/chat", response_model=AIChatResponse)
def chat(req: AIChatRequest, db: Session = Depends(get_db)):
    reply = nlp.generate_response(req.message)
    suggestions = nlp.suggest_interventions(req.message)
    return AIChatResponse(reply=reply, suggestions=suggestions)


@router.post("/audio/sentiment")
async def audio_sentiment(file: UploadFile = File(...)):
    data = await file.read()
    result = audio.analyze_audio_sentiment(data)
    return result


@router.post("/vision/fatigue")
async def vision_fatigue(file: UploadFile = File(...)):
    data = await file.read()
    result = vision.detect_fatigue_from_image_bytes(data)
    return result


@router.get("/predict/{astronaut_id}")
def predict(astronaut_id: int, db: Session = Depends(get_db)):
    return forecasting.predict_health_risks(db, astronaut_id)


