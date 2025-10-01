from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    email: EmailStr
    role: str
    created_at: datetime

    class Config:
        from_attributes = True


class AstronautBase(BaseModel):
    name: str
    call_sign: Optional[str] = None
    age: Optional[int] = None
    mission: Optional[str] = None


class AstronautCreate(AstronautBase):
    pass


class AstronautOut(AstronautBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class VitalCreate(BaseModel):
    astronaut_id: int
    heart_rate: Optional[float] = None
    sleep_hours: Optional[float] = None
    stress_level: Optional[float] = None
    oxygen_saturation: Optional[float] = None
    temperature_c: Optional[float] = None


class VitalOut(VitalCreate):
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True


class MoodLogCreate(BaseModel):
    astronaut_id: int
    mood: str
    note: Optional[str] = None


class MoodLogOut(MoodLogCreate):
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True


class AlertCreate(BaseModel):
    astronaut_id: int
    level: str
    message: str


class AlertOut(AlertCreate):
    id: int
    timestamp: datetime
    acknowledged: bool

    class Config:
        from_attributes = True


class AIChatRequest(BaseModel):
    message: str
    astronaut_id: Optional[int] = None


class AIChatResponse(BaseModel):
    reply: str
    suggestions: Optional[List[str]] = None


