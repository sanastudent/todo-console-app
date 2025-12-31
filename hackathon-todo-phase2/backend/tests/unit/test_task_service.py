"""
Unit tests for TaskService (TDD - tests written FIRST).

These tests MUST fail initially until the TaskService is implemented in T027.
"""
from datetime import datetime
from uuid import UUID

import pytest
from sqlmodel import Session

from src.services.auth_service import AuthService

# Will be implemented in T027
# from src.services.task_service import TaskService


@pytest.mark.unit()
async def test_create_task(session: Session):
    """
    Test creating a new task for a user.

    MUST fail until TaskService is implemented in T027.
    """
    from src.services.task_service import TaskService

    # Create user first
    user = await AuthService.register_user(session, "user@example.com", "password", "User")

    # Create task
    task = await TaskService.create_task(
        session=session,
        user_id=user.id,
        title="Buy groceries",
        description="Milk, eggs, bread"
    )

    assert task is not None
    assert isinstance(task.id, UUID)
    assert task.user_id == user.id
    assert task.title == "Buy groceries"
    assert task.description == "Milk, eggs, bread"
    assert task.status == "pending"
    assert task.completed_at is None
    assert task.created_at is not None


@pytest.mark.unit()
async def test_create_task_minimal(session: Session):
    """
    Test creating a task with minimal data (no description).

    MUST fail until TaskService is implemented in T027.
    """
    from src.services.task_service import TaskService

    user = await AuthService.register_user(session, "user@example.com", "password", "User")

    task = await TaskService.create_task(
        session=session,
        user_id=user.id,
        title="Simple task"
    )

    assert task.title == "Simple task"
    assert task.description == ""  # Default empty string
    assert task.status == "pending"


@pytest.mark.unit()
async def test_get_task_by_id(session: Session):
    """
    Test retrieving a task by ID.

    MUST fail until TaskService is implemented in T027.
    """
    from src.services.task_service import TaskService

    user = await AuthService.register_user(session, "user@example.com", "password", "User")
    created_task = await TaskService.create_task(session, user.id, "Task 1")

    # Get task by ID
    task = await TaskService.get_task_by_id(session, str(created_task.id))

    assert task is not None
    assert task.id == created_task.id
    assert task.title == "Task 1"


@pytest.mark.unit()
async def test_get_task_by_id_not_found(session: Session):
    """
    Test that getting non-existent task returns None.

    MUST fail until TaskService is implemented in T027.
    """
    from src.services.task_service import TaskService

    fake_id = "123e4567-e89b-12d3-a456-426614174000"
    task = await TaskService.get_task_by_id(session, fake_id)

    assert task is None


@pytest.mark.unit()
async def test_get_user_tasks(session: Session):
    """
    Test retrieving all tasks for a user.

    MUST fail until TaskService is implemented in T027.
    """
    from src.services.task_service import TaskService

    user = await AuthService.register_user(session, "user@example.com", "password", "User")

    # Create multiple tasks
    task1 = await TaskService.create_task(session, user.id, "Task 1")
    task2 = await TaskService.create_task(session, user.id, "Task 2")
    task3 = await TaskService.create_task(session, user.id, "Task 3")

    # Get all user tasks
    tasks = await TaskService.get_user_tasks(session, user.id)

    assert len(tasks) == 3
    task_ids = [t.id for t in tasks]
    assert task1.id in task_ids
    assert task2.id in task_ids
    assert task3.id in task_ids


@pytest.mark.unit()
async def test_get_user_tasks_empty(session: Session):
    """
    Test that user with no tasks returns empty list.

    MUST fail until TaskService is implemented in T027.
    """
    from src.services.task_service import TaskService

    user = await AuthService.register_user(session, "user@example.com", "password", "User")

    tasks = await TaskService.get_user_tasks(session, user.id)

    assert tasks == []


@pytest.mark.unit()
async def test_get_user_tasks_data_isolation(session: Session):
    """
    Test that users can only see their own tasks.

    MUST fail until TaskService is implemented in T027.
    """
    from src.services.task_service import TaskService

    user1 = await AuthService.register_user(session, "user1@example.com", "password", "User 1")
    user2 = await AuthService.register_user(session, "user2@example.com", "password", "User 2")

    # Create tasks for each user
    await TaskService.create_task(session, user1.id, "User 1 Task 1")
    await TaskService.create_task(session, user1.id, "User 1 Task 2")
    await TaskService.create_task(session, user2.id, "User 2 Task 1")

    # Get tasks for each user
    user1_tasks = await TaskService.get_user_tasks(session, user1.id)
    user2_tasks = await TaskService.get_user_tasks(session, user2.id)

    # Each user should only see their own tasks
    assert len(user1_tasks) == 2
    assert len(user2_tasks) == 1
    assert all(t.user_id == user1.id for t in user1_tasks)
    assert all(t.user_id == user2.id for t in user2_tasks)


@pytest.mark.unit()
async def test_update_task(session: Session):
    """
    Test updating a task's title and description.

    MUST fail until TaskService is implemented in T027.
    """
    from src.services.task_service import TaskService

    user = await AuthService.register_user(session, "user@example.com", "password", "User")
    task = await TaskService.create_task(session, user.id, "Original Title", "Original Description")

    # Update task
    updated_task = await TaskService.update_task(
        session=session,
        task_id=str(task.id),
        title="Updated Title",
        description="Updated Description"
    )

    assert updated_task is not None
    assert updated_task.id == task.id
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Updated Description"
    assert updated_task.status == "pending"  # Status unchanged


@pytest.mark.unit()
async def test_update_task_partial(session: Session):
    """
    Test updating only some fields of a task.

    MUST fail until TaskService is implemented in T027.
    """
    from src.services.task_service import TaskService

    user = await AuthService.register_user(session, "user@example.com", "password", "User")
    task = await TaskService.create_task(session, user.id, "Title", "Description")

    # Update only title
    updated_task = await TaskService.update_task(
        session=session,
        task_id=str(task.id),
        title="New Title"
    )

    assert updated_task.title == "New Title"
    assert updated_task.description == "Description"  # Unchanged


@pytest.mark.unit()
async def test_update_task_not_found(session: Session):
    """
    Test that updating non-existent task returns None.

    MUST fail until TaskService is implemented in T027.
    """
    from src.services.task_service import TaskService

    fake_id = "123e4567-e89b-12d3-a456-426614174000"
    updated_task = await TaskService.update_task(session, fake_id, title="New Title")

    assert updated_task is None


@pytest.mark.unit()
async def test_complete_task(session: Session):
    """
    Test marking a task as completed.

    MUST fail until TaskService is implemented in T027.
    """
    from src.services.task_service import TaskService

    user = await AuthService.register_user(session, "user@example.com", "password", "User")
    task = await TaskService.create_task(session, user.id, "Task to complete")

    # Complete task
    completed_task = await TaskService.complete_task(session, str(task.id))

    assert completed_task is not None
    assert completed_task.status == "completed"
    assert completed_task.completed_at is not None
    assert isinstance(completed_task.completed_at, datetime)


@pytest.mark.unit()
async def test_complete_task_already_completed(session: Session):
    """
    Test that completing an already completed task updates completed_at.

    MUST fail until TaskService is implemented in T027.
    """
    from src.services.task_service import TaskService

    user = await AuthService.register_user(session, "user@example.com", "password", "User")
    task = await TaskService.create_task(session, user.id, "Task")

    # Complete task first time
    first_completion = await TaskService.complete_task(session, str(task.id))
    first_completed_at = first_completion.completed_at

    # Complete task second time
    second_completion = await TaskService.complete_task(session, str(task.id))

    assert second_completion.status == "completed"
    assert second_completion.completed_at >= first_completed_at


@pytest.mark.unit()
async def test_complete_task_not_found(session: Session):
    """
    Test that completing non-existent task returns None.

    MUST fail until TaskService is implemented in T027.
    """
    from src.services.task_service import TaskService

    fake_id = "123e4567-e89b-12d3-a456-426614174000"
    completed_task = await TaskService.complete_task(session, fake_id)

    assert completed_task is None


@pytest.mark.unit()
async def test_delete_task(session: Session):
    """
    Test deleting a task.

    MUST fail until TaskService is implemented in T027.
    """
    from src.services.task_service import TaskService

    user = await AuthService.register_user(session, "user@example.com", "password", "User")
    task = await TaskService.create_task(session, user.id, "Task to delete")

    # Delete task
    deleted = await TaskService.delete_task(session, str(task.id))

    assert deleted is True

    # Verify task is gone
    task_after_delete = await TaskService.get_task_by_id(session, str(task.id))
    assert task_after_delete is None


@pytest.mark.unit()
async def test_delete_task_not_found(session: Session):
    """
    Test that deleting non-existent task returns False.

    MUST fail until TaskService is implemented in T027.
    """
    from src.services.task_service import TaskService

    fake_id = "123e4567-e89b-12d3-a456-426614174000"
    deleted = await TaskService.delete_task(session, fake_id)

    assert deleted is False


@pytest.mark.unit()
async def test_verify_task_ownership(session: Session):
    """
    Test verifying that a task belongs to a specific user.

    MUST fail until TaskService is implemented in T027.
    """
    from src.services.task_service import TaskService

    user1 = await AuthService.register_user(session, "user1@example.com", "password", "User 1")
    user2 = await AuthService.register_user(session, "user2@example.com", "password", "User 2")

    task = await TaskService.create_task(session, user1.id, "User 1's Task")

    # Verify ownership
    is_owner = await TaskService.verify_task_ownership(session, str(task.id), user1.id)
    is_not_owner = await TaskService.verify_task_ownership(session, str(task.id), user2.id)

    assert is_owner is True
    assert is_not_owner is False


@pytest.mark.unit()
async def test_verify_task_ownership_not_found(session: Session):
    """
    Test that verifying ownership of non-existent task returns False.

    MUST fail until TaskService is implemented in T027.
    """
    from src.services.task_service import TaskService

    user = await AuthService.register_user(session, "user@example.com", "password", "User")
    fake_id = "123e4567-e89b-12d3-a456-426614174000"

    is_owner = await TaskService.verify_task_ownership(session, fake_id, user.id)

    assert is_owner is False
