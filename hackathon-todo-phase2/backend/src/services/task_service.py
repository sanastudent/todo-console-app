"""
Task service for CRUD operations on tasks.

Handles task creation, retrieval, updating, completion, and deletion with user ownership verification.
"""
from datetime import datetime
from typing import Optional
from uuid import UUID

from sqlmodel import Session, select

from src.models.task import Task


class TaskService:
    """Service for task CRUD operations."""

    @staticmethod
    async def create_task(
        session: Session,
        user_id: UUID,
        title: str,
        description: str = ""
    ) -> Task:
        """
        Create a new task for a user.

        Args:
            session: Database session
            user_id: Owner user's UUID
            title: Task title (1-100 chars)
            description: Task description (max 500 chars, default empty)

        Returns:
            Task: Created task object

        Example:
            >>> task = await TaskService.create_task(session, user.id, "Buy groceries")
            >>> task.status
            'pending'
        """
        task = Task(
            user_id=user_id,
            title=title,
            description=description
        )

        session.add(task)
        session.commit()
        session.refresh(task)

        return task

    @staticmethod
    async def get_task_by_id(session: Session, task_id: str) -> Optional[Task]:
        """
        Retrieve a task by ID.

        Args:
            session: Database session
            task_id: Task UUID as string

        Returns:
            Task | None: Task object if found, None otherwise

        Example:
            >>> task = await TaskService.get_task_by_id(session, task_id)
            >>> task.title
            'Buy groceries'
        """
        try:
            task_uuid = UUID(task_id)
            statement = select(Task).where(Task.id == task_uuid)
            result = session.exec(statement)
            task = result.first()
            return task
        except ValueError:
            # Invalid UUID format
            return None

    @staticmethod
    async def get_user_tasks(session: Session, user_id: UUID) -> list[Task]:
        """
        Retrieve all tasks for a user.

        Args:
            session: Database session
            user_id: User's UUID

        Returns:
            List[Task]: List of user's tasks (empty list if none)

        Example:
            >>> tasks = await TaskService.get_user_tasks(session, user.id)
            >>> len(tasks)
            5
        """
        statement = select(Task).where(Task.user_id == user_id).order_by(Task.created_at.desc())
        result = session.exec(statement)
        tasks = result.all()
        return list(tasks)

    @staticmethod
    async def update_task(
        session: Session,
        task_id: str,
        title: Optional[str] = None,
        description: Optional[str] = None,
        status: Optional[str] = None
    ) -> Optional[Task]:
        """
        Update a task's fields.

        Only provided fields will be updated.

        Args:
            session: Database session
            task_id: Task UUID as string
            title: New title (optional)
            description: New description (optional)
            status: New status (optional)

        Returns:
            Task | None: Updated task object if found, None otherwise

        Example:
            >>> task = await TaskService.update_task(session, task_id, title="New Title")
            >>> task.title
            'New Title'
        """
        task = await TaskService.get_task_by_id(session, task_id)

        if not task:
            return None

        # Update provided fields
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        if status is not None:
            task.status = status

        # Update timestamp
        task.updated_at = datetime.utcnow()

        session.add(task)
        session.commit()
        session.refresh(task)

        return task

    @staticmethod
    async def complete_task(session: Session, task_id: str) -> Optional[Task]:
        """
        Mark a task as completed.

        Sets status to 'completed' and sets completed_at timestamp.

        Args:
            session: Database session
            task_id: Task UUID as string

        Returns:
            Task | None: Completed task object if found, None otherwise

        Example:
            >>> task = await TaskService.complete_task(session, task_id)
            >>> task.status
            'completed'
            >>> task.completed_at is not None
            True
        """
        task = await TaskService.get_task_by_id(session, task_id)

        if not task:
            return None

        task.status = "completed"
        task.completed_at = datetime.utcnow()
        task.updated_at = datetime.utcnow()

        session.add(task)
        session.commit()
        session.refresh(task)

        return task

    @staticmethod
    async def delete_task(session: Session, task_id: str) -> bool:
        """
        Delete a task.

        Args:
            session: Database session
            task_id: Task UUID as string

        Returns:
            bool: True if task was deleted, False if not found

        Example:
            >>> deleted = await TaskService.delete_task(session, task_id)
            >>> deleted
            True
        """
        task = await TaskService.get_task_by_id(session, task_id)

        if not task:
            return False

        session.delete(task)
        session.commit()

        return True

    @staticmethod
    async def verify_task_ownership(
        session: Session,
        task_id: str,
        user_id: UUID
    ) -> bool:
        """
        Verify that a task belongs to a specific user.

        Args:
            session: Database session
            task_id: Task UUID as string
            user_id: User's UUID

        Returns:
            bool: True if user owns the task, False otherwise

        Example:
            >>> is_owner = await TaskService.verify_task_ownership(session, task_id, user.id)
            >>> is_owner
            True
        """
        task = await TaskService.get_task_by_id(session, task_id)

        if not task:
            return False

        return task.user_id == user_id
