"""
Pydantic schemas for Task model API requests and responses.

Separates API contracts from database models for better validation and security.
"""
from datetime import datetime
from typing import Literal, Optional
from uuid import UUID

from pydantic import BaseModel, Field

# Task status type (same as model)
TaskStatus = Literal["pending", "completed"]


class TaskBase(BaseModel):
    """Base Task schema with common fields."""

    title: str = Field(..., min_length=1, max_length=100, description="Task title")
    description: str = Field(default="", max_length=500, description="Task description")


class TaskCreate(TaskBase):
    """Schema for creating a new task."""

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Buy groceries",
                "description": "Milk, eggs, bread",
            }
        }


class TaskUpdate(BaseModel):
    """Schema for updating a task."""

    title: Optional[str] = Field(None, min_length=1, max_length=100, description="Updated task title")
    description: Optional[str] = Field(None, max_length=500, description="Updated task description")
    status: Optional[TaskStatus] = Field(None, description="Updated task status")

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Buy groceries (updated)",
                "description": "Milk, eggs, bread, butter",
                "status": "completed",
            }
        }


class TaskResponse(TaskBase):
    """Schema for task response."""

    id: UUID = Field(..., description="Unique task identifier")
    user_id: UUID = Field(..., description="Owner user identifier")
    status: TaskStatus = Field(..., description="Task status (pending or completed)")
    created_at: datetime = Field(..., description="Task creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    completed_at: Optional[datetime] = Field(None, description="Completion timestamp")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "user_id": "987fcdeb-51a2-43d9-b456-789012345678",
                "title": "Buy groceries",
                "description": "Milk, eggs, bread",
                "status": "pending",
                "created_at": "2025-01-01T00:00:00Z",
                "updated_at": "2025-01-01T00:00:00Z",
                "completed_at": None,
            }
        }


class TaskCompleteRequest(BaseModel):
    """Schema for marking a task as complete."""

    status: Literal["completed"] = Field(..., description="Mark task as completed")

    class Config:
        json_schema_extra = {
            "example": {
                "status": "completed",
            }
        }
