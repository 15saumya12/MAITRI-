MAITRI – AI Assistant for Astronaut Well-being

Modern full-stack app providing real-time psychological and physical health support to astronauts. Hackathon-ready, runs locally with Docker in ~10 minutes.

Stack
- Frontend: React (Vite) + Tailwind + Recharts + React Router
- Backend: FastAPI (Python) + SQLAlchemy ORM
- Database: SQLite for demo (Postgres-ready via `DATABASE_URL`)
- AI/ML: NLP, audio, vision, predictive stubs (offline-capable)
- Deployment: Docker + docker-compose

Quickstart
```
# 1) Seed demo data
npm run seed

# 2) Dev mode (frontend + backend)
npm run dev
# Frontend: http://localhost:5173  (proxy -> backend)
# Backend:  http://localhost:8000

# OR run via Docker
npm start
# Frontend: http://localhost:5173
# Backend:  http://localhost:8000
```

Env
Copy `.env.example` to `.env` and adjust if needed.

- `DATABASE_URL` (default `sqlite:///./maitri_demo.db`)

CLI scripts
- `npm run dev` – run frontend and backend in parallel
- `npm run seed` – seed demo data (3 astronauts, vitals, moods, alerts)
- `npm start` – docker-compose up
- `npm run migrate` – schema ensured on startup via SQLAlchemy

API (selected)
- `POST /api/auth/register` `{ email, password }`
- `POST /api/auth/login` `{ email, password }`
- `GET /api/astronauts/`
- `GET /api/vitals/{astronaut_id}`
- `POST /api/vitals/`
- `GET /api/alerts/{astronaut_id}`
- `POST /api/alerts/`
- `POST /api/ai/chat` `{ message }`
- `POST /api/ai/audio/sentiment` (file)
- `POST /api/ai/vision/fatigue` (file)
- `GET /api/ai/predict/{astronaut_id}`

Frontend Pages
- Login/Register
- Dashboard (vitals, trends, predictions)
- Chat Assistant (voice stub + text)
- Alerts & Interventions
- Team/Admin Panel
- VR/AR mock module stub

Architecture
- `backend/app` – FastAPI, models, routers, services
- `frontend` – Vite React app with Tailwind and pages

Tests
Run backend tests:
```
cd backend
pytest -q
```

Production notes
- Add Postgres and set `DATABASE_URL` accordingly
- Add auth tokens/JWT and RBAC for roles
- Replace AI stubs with on-device or server models
- Consider background workers for analytics
- Add HTTPS, logging, metrics, tracing


