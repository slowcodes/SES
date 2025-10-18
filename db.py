import logging
import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Declare the Base here so models can import it safely (avoid circular import)
Base = declarative_base()

# Database URL environment variable
SQLALCHEMY_DATABASE_URL = os.getenv("DB_URL")  # e.g. "postgresql://user:pass@localhost/dbname"

if not SQLALCHEMY_DATABASE_URL:
    # Optional: log or raise depending on your preference
    print("Warning: DB_URL environment variable is not set. engine creation may fail.")

# Create engine and session factory
engine = create_engine(SQLALCHEMY_DATABASE_URL, echo=False)
print(f"Database URL: {SQLALCHEMY_DATABASE_URL}")

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# application-scoped session (used in bootstrap scripts in the repo)
session = SessionLocal()


# Dependency for FastAPI endpoints
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()