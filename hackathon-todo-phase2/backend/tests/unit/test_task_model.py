"""
Unit tests for Task model (TDD - tests written FIRST).

These tests MUST fail initially until the Task model is implemented in T015.
"""
from datetime import datetime
from uuid import UUID

import pytest
from pydantic import ValidationError
from sqlmodel import Session, select

from src.models.task import Task
from src.models.user import User


@pytest.mark.unit()
def test_task_model_creation(session: Session):
    """
    Test creating a Task model with valid data.

    MUST fail until Task model is implemented in T015.
    """
    # Create user first
    user = User(email="test@example.com", password_hash="hash", name="Test")
    session.add(user)
    session.commit()
    session.refresh(user)

    # Create task
    task = Task(
        user_id=user.id,
        title="Buy groceries",
        description="Milk, eggs, bread"
    )
    session.add(task)
    session.commit()
    session.refresh(task)

    assert task.id is not None
    assert isinstance(task.id, UUID)
    assert task.user_id == user.id
    assert task.title == "Buy groceries"
    assert task.description == "Milk, eggs, bread"
    assert task.status == "pending"  # Default status
    assert task.created_at is not None
    assert task.updated_at is not None
    assert task.completed_at is None  # Not completed yet


@pytest.mark.unit()
def test_task_foreign_key_cascade(session: Session):
    """
    Test that deleting a user cascades to delete their tasks.

    MUST fail until Task model is implemented in T015.
    """
    # Create user
    user = User(email="test@example.com", password_hash="hash", name="Test")
    session.add(user)
    session.commit()
    session.refresh(user)

    # Create tasks for user
    task1 = Task(user_id=user.id, title="Task 1")
    task2 = Task(user_id=user.id, title="Task 2")
    session.add(task1)
    session.add(task2)
    session.commit()

    # Verify tasks exist
    tasks = session.exec(select(Task).where(Task.user_id == user.id)).all()
    assert len(tasks) == 2

    # Delete user
    session.delete(user)
    session.commit()

    # Verify tasks were cascade deleted
    tasks = session.exec(select(Task)).all()
    assert len(tasks) == 0


@pytest.mark.unit()
def test_task_title_validation(session: Session):
    """
    Test that task title validation works (not empty, max 100 chars).

    MUST fail until Task model is implemented in T015.
    """
    user = User(email="test@example.com", password_hash="hash", name="Test")
    session.add(user)
    session.commit()
    session.refresh(user)

    # Empty title should fail
    with pytest.raises((ValidationError, ValueError)):
        Task(user_id=user.id, title="")

    # Whitespace-only title should fail
    with pytest.raises((ValidationError, ValueError)):
        Task(user_id=user.id, title="   ")

    # Title > 100 chars should fail
    long_title = "a" * 101
    with pytest.raises((ValidationError, ValueError)):
        Task(user_id=user.id, title=long_title)

    # Valid title (100 chars exactly) should pass
    valid_title = "a" * 100
    task = Task(user_id=user.id, title=valid_title)
    session.add(task)
    session.commit()
    assert task.title == valid_title


@pytest.mark.unit()
def test_task_status_enum(session: Session):
    """
    Test that only 'pending' or 'completed' status values are allowed.

    MUST fail until Task model is implemented in T015.
    """
    user = User(email="test@example.com", password_hash="hash", name="Test")
    session.add(user)
    session.commit()
    session.refresh(user)

    # Valid statuses
    task1 = Task(user_id=user.id, title="Task 1", status="pending")
    task2 = Task(user_id=user.id, title="Task 2", status="completed")
    session.add(task1)
    session.add(task2)
    session.commit()

    assert task1.status == "pending"
    assert task2.status == "completed"

    # Invalid status should fail
    with pytest.raises((ValidationError, ValueError)):
        Task(user_id=user.id, title="Task", status="invalid")  # type: ignore

    with pytest.raises((ValidationError, ValueError)):
        Task(user_id=user.id, title="Task", status="in_progress")  # type: ignore


@pytest.mark.unit()
def test_task_completed_at_constraint(session: Session):
    """
    Test that completed_at is set when status='completed' and null when 'pending'.

    MUST fail until Task model is implemented in T015.
    """
    user = User(email="test@example.com", password_hash="hash", name="Test")
    session.add(user)
    session.commit()
    session.refresh(user)

    # Pending task should have completed_at = None
    task = Task(user_id=user.id, title="Task", status="pending")
    session.add(task)
    session.commit()
    session.refresh(task)
    assert task.completed_at is None

    # Mark as completed
    task.status = "completed"
    task.completed_at = datetime.utcnow()
    session.add(task)
    session.commit()
    session.refresh(task)

    assert task.status == "completed"
    assert task.completed_at is not None
    assert isinstance(task.completed_at, datetime)

    # Mark back to pending
    task.status = "pending"
    task.completed_at = None
    session.add(task)
    session.commit()
    session.refresh(task)

    assert task.status == "pending"
    assert task.completed_at is None


@pytest.mark.unit()
def test_task_description_max_length(session: Session):
    """
    Test that task description cannot exceed 500 characters.

    MUST fail until Task model is implemented in T015.
    """
    user = User(email="test@example.com", password_hash="hash", name="Test")
    session.add(user)
    session.commit()
    session.refresh(user)

    # Description > 500 chars should fail
    long_desc = "a" * 501
    with pytest.raises((ValidationError, ValueError)):
        Task(user_id=user.id, title="Task", description=long_desc)

    # Description exactly 500 chars should pass
    valid_desc = "a" * 500
    task = Task(user_id=user.id, title="Task", description=valid_desc)
    session.add(task)
    session.commit()
    assert task.description == valid_desc


@pytest.mark.unit()
def test_task_default_values(session: Session):
    """
    Test that task model has correct default values.

    MUST fail until Task model is implemented in T015.
    """
    user = User(email="test@example.com", password_hash="hash", name="Test")
    session.add(user)
    session.commit()
    session.refresh(user)

    # Create task with minimal data
    task = Task(user_id=user.id, title="Task")
    session.add(task)
    session.commit()
    session.refresh(task)

    # Check defaults
    assert task.description == ""  # Empty string default
    assert task.status == "pending"  # Pending default
    assert task.completed_at is None  # Null default
    assert task.created_at is not None  # Auto-set
    assert task.updated_at is not None  # Auto-set


@pytest.mark.unit()
def test_task_user_relationship(session: Session):
    """
    Test that task has a relationship to its user.

    MUST fail until Task model is implemented in T015.
    """
    user = User(email="test@example.com", password_hash="hash", name="Test")
    session.add(user)
    session.commit()
    session.refresh(user)

    task = Task(user_id=user.id, title="Task")
    session.add(task)
    session.commit()
    session.refresh(task)

    # Can access user from task
    assert task.user is not None
    assert task.user.id == user.id
    assert task.user.email == "test@example.com"

    # Can access tasks from user
    assert len(user.tasks) == 1
    assert user.tasks[0].id == task.id
    assert user.tasks[0].title == "Task"
