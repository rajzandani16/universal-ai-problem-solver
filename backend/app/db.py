from datetime import datetime, timezone
from sqlalchemy import create_engine, String, Text, DateTime, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker
from .config import settings

connect_args = {"check_same_thread": False} if settings.database_url.startswith("sqlite") else {}
engine = create_engine(settings.database_url, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

class Base(DeclarativeBase):
    pass

class SolveRecord(Base):
    __tablename__ = "solves"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    problem: Mapped[str] = mapped_column(Text)
    domain: Mapped[str] = mapped_column(String(40), default="general")
    answer: Mapped[str] = mapped_column(Text)
    engine: Mapped[str] = mapped_column(String(40))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
