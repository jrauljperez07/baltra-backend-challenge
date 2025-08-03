"""
Synchronous database module for SQLAlchemy with PostgreSQL.
path: database/database_sync.py
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config.settings import settings

DATABASE_URL = (
    f"postgresql://{settings.POSTGRES_USER}:"
    f"{settings.POSTGRES_PASSWORD}@{settings.POSTGRES_HOST}:"
    f"{settings.POSTGRES_PORT}/{settings.POSTGRES_DB}"
)

engine = create_engine(DATABASE_URL)

SessionSync = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)
