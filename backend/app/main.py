from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import auth, astronauts, vitals, alerts, ai
from .db import init_db


def create_app() -> FastAPI:
    app = FastAPI(title="MAITRI – AI Assistant for Astronaut Well-being", version="0.1.0")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
    app.include_router(astronauts.router, prefix="/api/astronauts", tags=["astronauts"])
    app.include_router(vitals.router, prefix="/api/vitals", tags=["vitals"])
    app.include_router(alerts.router, prefix="/api/alerts", tags=["alerts"])
    app.include_router(ai.router, prefix="/api/ai", tags=["ai"])

    @app.on_event("startup")
    async def on_startup() -> None:
        init_db()

    @app.get("/api/health")
    async def health_check() -> dict:
        return {"status": "ok"}

    return app


app = create_app()


