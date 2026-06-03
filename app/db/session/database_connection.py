# database_connection.py
import os, urllib.parse
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Load environment variables
load_dotenv()


load_dotenv()

DB_USER = os.getenv("DATA_BASE_USER")
DB_PASSWORD = urllib.parse.quote_plus(os.getenv("DATA_BASE_PASSWORD"))  # encodes special chars
DB_HOST = os.getenv("DATA_BASE_HOST")
DB_PORT = os.getenv("DATA_BASE_PORT")
DB_NAME = os.getenv("DATA_BASE_NAME")

SQLALCHEMY_DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
# Create engine
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()

# Dependency for FastAPI routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()