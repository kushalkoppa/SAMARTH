from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import organizations, programs, projects, service_requests, work_packages, effort_entries, artifacts

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SAMARTH API",
    description="Simulation-Assisted Mobility Assessment and Regulatory Testing Hub",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(organizations.router, prefix="/api/v1")
app.include_router(programs.router, prefix="/api/v1")
app.include_router(projects.router, prefix="/api/v1")
app.include_router(service_requests.router, prefix="/api/v1")
app.include_router(work_packages.router, prefix="/api/v1")
app.include_router(effort_entries.router, prefix="/api/v1")
app.include_router(artifacts.router, prefix="/api/v1")


@app.get("/")
def root():
    return {"message": "SAMARTH API", "version": "0.1.0"}


@app.get("/health")
def health():
    return {"status": "ok"}
