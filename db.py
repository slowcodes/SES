import logging
from sqlalchemy import create_engine, MetaData
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from models import *  # Import all models to register them with SQLAlchemy

# Configure SQLAlchemy logger
# logging.basicConfig()
# logging.getLogger('sqlalchemy.engine').setLevel(logging.INFO)

SQLALCHEMY_DATABASE_URL = os.getenv("DB_URL")  # + "?options=-csearch_path=public"

# MySQL and Postgress
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, echo=False
)

print(f"Database URL: {SQLALCHEMY_DATABASE_URL}")
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

session = SessionLocal()


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
