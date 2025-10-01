from datetime import datetime, timedelta
import random

from sqlalchemy.orm import Session

from .db import SessionLocal, init_db
from . import models


def seed() -> None:
    init_db()
    db: Session = SessionLocal()
    try:
        if db.query(models.Astronaut).count() > 0:
            return

        astronauts = [
            models.Astronaut(name="Ava Patel", call_sign="ORION", age=34, mission="Lunar-12"),
            models.Astronaut(name="Liam Chen", call_sign="NOVA", age=37, mission="Mars-3"),
            models.Astronaut(name="Sofia Reyes", call_sign="PULSAR", age=32, mission="LEO-Exp"),
        ]
        db.add_all(astronauts)
        db.commit()

        now = datetime.utcnow()
        for astro in astronauts:
            for i in range(14):
                ts = now - timedelta(days=13 - i)
                hr = random.randint(58, 92)
                sleep = round(random.uniform(5.0, 8.2), 1)
                stress = round(random.uniform(0.1, 0.8), 2)
                vit = models.Vital(
                    astronaut_id=astro.id,
                    timestamp=ts,
                    heart_rate=hr,
                    sleep_hours=sleep,
                    stress_level=stress,
                    oxygen_saturation=round(random.uniform(95.0, 99.0), 1),
                    temperature_c=round(random.uniform(36.1, 37.6), 1),
                )
                db.add(vit)

                mood = random.choice(["calm", "focused", "stressed", "tired", "motivated"])
                db.add(models.MoodLog(astronaut_id=astro.id, timestamp=ts, mood=mood, note=None))

            db.add(models.Alert(astronaut_id=astro.id, message="Hydration recommended", level="info"))
            db.add(models.Alert(astronaut_id=astro.id, message="Elevated stress trend detected", level="warning"))

        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    seed()


