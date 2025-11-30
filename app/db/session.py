from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.core.config import settings


class Base(DeclarativeBase):
    pass


# engine: connects to DB
engine = create_engine(settings.DATABASE_URL, echo=True, future=True)

# session factory used per-request
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
