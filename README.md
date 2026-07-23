# SAMARTH

**Simulation-Assisted Mobility Assessment and Regulatory Testing Hub**

A multi-tenant platform for virtual automotive testing, engineering-service delivery, artifact exchange and regulatory evidence management for Indian OEMs, testing agencies, engineering providers and tool vendors.

---

## Quick Start with Docker Compose

### Prerequisites
- Docker ≥ 24 and Docker Compose ≥ 2

### 1. Clone and start
```bash
git clone https://github.com/kushalkoppa/SAMARTH.git
cd SAMARTH
docker compose up --build
```

### 2. Seed the database
```bash
docker compose exec backend python -m app.seed
```

### 3. Open the app
- **Frontend:** http://localhost:3000
- **API docs:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

---

## Running Locally (without Docker)

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Set individual connection vars (or a full DATABASE_URL) then start:
export DB_HOST=localhost DB_PORT=5432 DB_NAME=samarth DB_USER=samarth DB_PASSWORD=samarth
uvicorn app.main:app --reload --port 8000

# Seed data
python -m app.seed
```

### Frontend

```bash
cd frontend
npm install
npm run dev
# Open http://localhost:5173
```

---

## Running Tests

```bash
cd backend
pip install -r requirements.txt
pytest -v
```

---

## Architecture

```text
SAMARTH/
├── backend/               # FastAPI + SQLAlchemy
│   ├── app/
│   │   ├── main.py        # App entry-point, CORS, router registration
│   │   ├── database.py    # Engine + session factory
│   │   ├── models.py      # SQLAlchemy ORM models
│   │   ├── schemas.py     # Pydantic schemas
│   │   ├── crud.py        # CRUD helpers
│   │   ├── seed.py        # Seed data script
│   │   ├── routers/       # One router per resource
│   │   └── services/      # Business logic
│   ├── tests/             # pytest unit tests
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/              # React + TypeScript + Material UI
│   ├── src/
│   │   ├── api/           # Axios API clients
│   │   ├── components/    # AppShell (nav + layout)
│   │   ├── mock/          # Mock auth & git commits
│   │   ├── pages/         # All 8 page components
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   └── theme.ts
│   └── Dockerfile
└── docker-compose.yml
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET/POST | `/api/v1/organizations/` | List / create organizations |
| GET/PUT/DELETE | `/api/v1/organizations/{id}` | Read / update / delete |
| GET/POST | `/api/v1/programs/` | List / create programs |
| GET/PUT/DELETE | `/api/v1/programs/{id}` | Read / update / delete |
| GET/POST | `/api/v1/projects/` | List / create projects |
| GET/POST | `/api/v1/service-requests/` | List / create service requests |
| GET/PUT/DELETE | `/api/v1/service-requests/{id}` | Read / update / delete |
| GET/POST | `/api/v1/work-packages/` | List / create work packages |
| GET/POST | `/api/v1/effort-entries/` | Log effort entries |
| GET/POST | `/api/v1/artifacts/` | List / upload artifact metadata |

## Seed Data

Running `python -m app.seed` populates:
- **3 organizations**: Tata Motors (OEM), Mahindra & Mahindra (OEM), KPIT Technologies (Provider)
- **2 programs**: Tata Nexon EV Gen-3 Certification, Mahindra BE.07 Regulatory Clearance
- **3 service requests** with work packages and artifacts:
  1. Full-Vehicle Frontal Impact Simulation — 64 km/h ODB (IN_PROGRESS)
  2. Side-Impact Pole Test — 32 km/h (PLANNED)
  3. BE.07 Road Noise Transfer Function Analysis (IN_PROGRESS)

## Pages

| Page | Description |
|------|-------------|
| Dashboard | KPI cards, program overview, service-request progress |
| Programs | Table of OEM programs with dates |
| Virtual Assets | FE model & CAD asset library |
| Engineering Services | Cost, hours, work packages, artifacts, commits, delivery status |
| Artifact Exchange | Artifact catalogue with type/version/checksum |
| Test Campaigns | Virtual test suite progress |
| Regulatory Evidence | Evidence status per standard/test |
| Administration | Organization management |

## Known Limitations

- Authentication uses mock data only (no JWT/OAuth in this baseline).
- Repository activity (commits) is mocked; no real VCS integration.
- No file upload for artifacts — metadata only.
- No multi-tenancy authorization middleware yet.
- Frontend has no form-based create/edit UIs — data is seeded via script.
