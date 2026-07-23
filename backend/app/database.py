import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

POSTGRES_USER = os.getenv("DB_USER", os.getenv("POSTGRES_USER", "samarth"))
POSTGRES_PASSWORD = os.getenv(
    "DB_PASSWORD",
    os.getenv("DB_PASS", os.getenv("POSTGRES_PASSWORD", "samarth")),
)
POSTGRES_HOST = os.getenv("DB_HOST", os.getenv("POSTGRES_HOST", "localhost"))
POSTGRES_PORT = os.getenv("DB_PORT", os.getenv("POSTGRES_PORT", "5432"))
POSTGRES_DB = os.getenv("DB_NAME", os.getenv("POSTGRES_DB", "samarth"))

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}",
)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
