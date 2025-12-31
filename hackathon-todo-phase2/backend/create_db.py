"""
Create database tables using SQLModel.
Run this script to initialize the database.
"""
from sqlmodel import SQLModel, create_engine
from src.models.user import User
from src.models.task import Task
from src.core.config import settings

# Create engine
engine = create_engine(settings.DATABASE_URL, echo=True)

# Create all tables
print("Creating database tables...")
SQLModel.metadata.create_all(engine)
print("✅ Database tables created successfully!")
print(f"Database location: {settings.DATABASE_URL}")
