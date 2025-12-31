"""
Task model for todo items.

SQLModel definition for the tasks table with validation and status enum.
"""
from datetime import datetime
from enum import Enum
from typing import Literal, Optional
from uuid import UUID, uuid4

from pydantic import field_validator
from sqlalchemy import ForeignKey
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlmodel import Column, Field, Relationship, SQLModel


# Task status enum (only 'pending' or 'completed' allowed)
class TaskStatus(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"


# Type alias for typing
TaskStatusType = Literal["pending", "completed"]


class Task(SQLModel, table=True):
    """
    Task model representing todo items.

    Attributes:
        id: Unique task identifier (UUID)
        user_id: Foreign key to users table (CASCADE delete)
        title: Task title (1-100 characters)
        description: Task description (max 500 characters, default empty string)
        status: Task status ('pending' or 'completed')
        created_at: Timestamp when task was created
        updated_at: Timestamp when task was last updated
        completed_at: Timestamp when task was completed (null if pending)
        user: Relationship to task owner
    """

    __tablename__ = "tasks"

    id: Optional[UUID] = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(sa_column=Column(PG_UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), index=True))
    title: str = Field(max_length=100)
    description: str = Field(default="", max_length=500)
    status: str = Field(default="pending", max_length=20)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    completed_at: Optional[datetime] = Field(default=None)

    # Relationship to user
    user: "User" = Relationship(back_populates="tasks")  # type: ignore[name-defined]

    @field_validator("title", mode="before")
    @classmethod
    def title_not_empty(cls, v: str) -> str:
        """Validate that title is not empty or whitespace-only."""
        if v is None or v == "":
            raise ValueError("Title cannot be empty")
        if not isinstance(v, str):
            raise ValueError("Title must be a string")
        stripped = v.strip()
        if not stripped:
            raise ValueError("Title cannot be empty or whitespace-only")
        if len(stripped) > 100:
            raise ValueError("Title cannot exceed 100 characters")
        return stripped

    @field_validator("description", mode="before")
    @classmethod
    def description_max_length(cls, v: str | None) -> str:
        """Validate that description does not exceed 500 characters."""
        if v is None or v == "":
            return ""
        if not isinstance(v, str):
            raise ValueError("Description must be a string")
        if len(v) > 500:
            raise ValueError("Description cannot exceed 500 characters")
        return v

    @field_validator("status", mode="before")
    @classmethod
    def status_valid(cls, v: str) -> str:
        """Validate that status is either 'pending' or 'completed'."""
        if v not in ["pending", "completed"]:
            raise ValueError("Status must be 'pending' or 'completed'")
        return v
