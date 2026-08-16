"""
Database setup — SQLite for local/dev, easy to switch to Postgres/Supabase.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# SQLite for zero-setup demo. For production / Supabase:
# DATABASE_URL = "postgresql://user:pass@host:5432/autoapply"
DATABASE_URL = "sqlite:///./autoapply.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},  # needed for SQLite
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    from app import models  # noqa: F401
    Base.metadata.create_all(bind=engine)
