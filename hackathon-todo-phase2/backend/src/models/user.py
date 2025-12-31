"""
User model for authentication and task ownership.

SQLModel definition for the users table with validation.
"""
from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from pydantic import EmailStr, field_validator
from sqlalchemy import Column, String
from sqlmodel import Field, Relationship, SQLModel


class User(SQLModel, table=True):
    """
    User model representing authenticated users.

    Attributes:
        id: Unique user identifier (UUID)
        email: User email address (unique, lowercase, validated format)
        password_hash: Bcrypt hashed password
        name: User's display name
        created_at: Timestamp when user was created
        updated_at: Timestamp when user was last updated
        tasks: Relationship to user's tasks (cascade delete)
    """

    __tablename__ = "users"

    id: Optional[UUID] = Field(default_factory=uuid4, primary_key=True)
    email: EmailStr = Field(sa_column=Column(String(255), unique=True, index=True))
    password_hash: str = Field(max_length=255)
    name: str = Field(max_length=100)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationship to tasks
    tasks: list["Task"] = Relationship(  # type: ignore[name-defined]
        back_populates="user",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"},
    )

    @field_validator("email", mode="before")
    @classmethod
    def email_to_lowercase(cls, v: str | EmailStr) -> str:
        """Convert email to lowercase for case-insensitive matching."""
        if v is None or v == "":
            raise ValueError("Email cannot be empty")
        if isinstance(v, str):
            return v.lower().strip()
        return str(v).lower().strip()

    @field_validator("name", mode="before")
    @classmethod
    def name_not_empty(cls, v: str) -> str:
        """Validate that name is not empty or whitespace-only."""
        if v is None or v == "":
            raise ValueError("Name cannot be empty")
        if isinstance(v, str):
            stripped = v.strip()
            if not stripped:
                raise ValueError("Name cannot be empty or whitespace-only")
            return stripped
        raise ValueError("Name must be a string")

    @field_validator("password_hash", mode="before")
    @classmethod
    def password_hash_not_empty(cls, v: str | None) -> str:
        """Validate that password_hash is not empty."""
        if v is None or v == "":
            raise ValueError("Password hash cannot be empty")
        if isinstance(v, str) and not v.strip():
            raise ValueError("Password hash cannot be empty")
        return v
