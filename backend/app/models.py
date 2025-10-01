from datetime import datetime
from typing import Optional

from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey, Boolean, Text
from sqlalchemy.orm import relationship, Mapped, mapped_column

from .db import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(50), default="astronaut")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Astronaut(Base):
    __tablename__ = "astronauts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    call_sign: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    age: Mapped[int] = mapped_column(Integer, nullable=True)
    mission: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    vitals: Mapped[list["Vital"]] = relationship("Vital", back_populates="astronaut", cascade="all, delete-orphan")
    moods: Mapped[list["MoodLog"]] = relationship("MoodLog", back_populates="astronaut", cascade="all, delete-orphan")
    alerts: Mapped[list["Alert"]] = relationship("Alert", back_populates="astronaut", cascade="all, delete-orphan")


class Vital(Base):
    __tablename__ = "vitals"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    astronaut_id: Mapped[int] = mapped_column(Integer, ForeignKey("astronauts.id"), index=True)
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)
    heart_rate: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    sleep_hours: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    stress_level: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    oxygen_saturation: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    temperature_c: Mapped[Optional[float]] = mapped_column(Float, nullable=True)

    astronaut: Mapped[Astronaut] = relationship("Astronaut", back_populates="vitals")


class MoodLog(Base):
    __tablename__ = "mood_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    astronaut_id: Mapped[int] = mapped_column(Integer, ForeignKey("astronauts.id"), index=True)
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)
    mood: Mapped[str] = mapped_column(String(50))
    note: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    astronaut: Mapped[Astronaut] = relationship("Astronaut", back_populates="moods")


class Alert(Base):
    __tablename__ = "alerts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    astronaut_id: Mapped[int] = mapped_column(Integer, ForeignKey("astronauts.id"), index=True)
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    level: Mapped[str] = mapped_column(String(20), default="info")  # info|warning|critical
    message: Mapped[str] = mapped_column(String(255))
    acknowledged: Mapped[bool] = mapped_column(Boolean, default=False)

    astronaut: Mapped[Astronaut] = relationship("Astronaut", back_populates="alerts")


