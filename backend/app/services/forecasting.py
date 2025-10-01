from __future__ import annotations

from datetime import datetime, timedelta
from statistics import mean
from typing import Dict

from sqlalchemy.orm import Session

from .. import models


def predict_health_risks(db: Session, astronaut_id: int) -> Dict[str, float | str]:
    window = datetime.utcnow() - timedelta(days=7)
    vitals = (
        db.query(models.Vital)
        .filter(models.Vital.astronaut_id == astronaut_id, models.Vital.timestamp >= window)
        .order_by(models.Vital.timestamp.desc())
        .all()
    )
    if not vitals:
        return {"risk": "unknown", "fatigue_risk": 0.2, "stress_risk": 0.2}

    hr = [v.heart_rate for v in vitals if v.heart_rate is not None]
    sleep = [v.sleep_hours for v in vitals if v.sleep_hours is not None]
    stress = [v.stress_level for v in vitals if v.stress_level is not None]

    avg_hr = mean(hr) if hr else 70.0
    avg_sleep = mean(sleep) if sleep else 6.5
    avg_stress = mean(stress) if stress else 0.3

    fatigue_risk = max(0.0, min(1.0, (7 - avg_sleep) / 7 + (avg_hr - 60) / 100))
    stress_risk = max(0.0, min(1.0, avg_stress))
    overall = (fatigue_risk * 0.6 + stress_risk * 0.4)
    level = "low" if overall < 0.33 else ("moderate" if overall < 0.66 else "high")

    return {
        "risk": level,
        "fatigue_risk": round(fatigue_risk, 2),
        "stress_risk": round(stress_risk, 2),
        "avg_hr": round(avg_hr, 1),
        "avg_sleep": round(avg_sleep, 2),
    }


