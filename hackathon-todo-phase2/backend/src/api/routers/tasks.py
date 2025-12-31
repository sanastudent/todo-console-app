"""
Task CRUD API endpoints.

Provides task creation, retrieval, updating, completion, and deletion with user ownership verification.
"""
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlmodel import Session

from src.api.dependencies import get_current_user
from src.core.database import get_session
from src.models.user import User
from src.schemas.task import TaskCreate, TaskResponse, TaskUpdate
from src.services.task_service import TaskService

router = APIRouter()


@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(
    task_data: TaskCreate,
    current_user: Annotated[User, Depends(get_current_user)],
    session: Annotated[Session, Depends(get_session)]
) -> TaskResponse:
    """
    Create a new task for the authenticated user.

    Args:
        task_data: Task creation data (title, description)
        current_user: Authenticated user from JWT token
        session: Database session

    Returns:
        TaskResponse: Created task with all fields

    Example:
        POST /tasks
        Headers: Authorization: Bearer <token>
        Body: {"title": "Buy groceries", "description": "Milk, eggs, bread"}

        Response (201):
        {
            "id": "...",
            "user_id": "...",
            "title": "Buy groceries",
            "description": "Milk, eggs, bread",
            "status": "pending",
            "created_at": "...",
            "updated_at": "...",
            "completed_at": null
        }
    """
    task = await TaskService.create_task(
        session=session,
        user_id=current_user.id,
        title=task_data.title,
        description=task_data.description
    )

    return TaskResponse.model_validate(task)


@router.get("", response_model=list[TaskResponse])
async def get_all_tasks(
    current_user: Annotated[User, Depends(get_current_user)],
    session: Annotated[Session, Depends(get_session)]
) -> list[TaskResponse]:
    """
    Get all tasks for the authenticated user.

    Data isolation: Only returns tasks belonging to the current user.

    Args:
        current_user: Authenticated user from JWT token
        session: Database session

    Returns:
        List[TaskResponse]: List of user's tasks (empty list if none)

    Example:
        GET /tasks
        Headers: Authorization: Bearer <token>

        Response (200):
        [
            {"id": "...", "title": "Task 1", ...},
            {"id": "...", "title": "Task 2", ...}
        ]
    """
    tasks = await TaskService.get_user_tasks(session, current_user.id)
    return [TaskResponse.model_validate(task) for task in tasks]


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(
    task_id: str,
    current_user: Annotated[User, Depends(get_current_user)],
    session: Annotated[Session, Depends(get_session)]
) -> TaskResponse:
    """
    Get a specific task by ID.

    Data isolation: Returns 404 if task doesn't exist or belongs to another user.

    Args:
        task_id: Task UUID
        current_user: Authenticated user from JWT token
        session: Database session

    Returns:
        TaskResponse: Task details

    Raises:
        HTTPException: 404 if task not found or not owned by user

    Example:
        GET /tasks/{task_id}
        Headers: Authorization: Bearer <token>

        Response (200):
        {
            "id": "...",
            "title": "Buy groceries",
            ...
        }
    """
    # Verify task exists and belongs to current user
    is_owner = await TaskService.verify_task_ownership(session, task_id, current_user.id)

    if not is_owner:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    task = await TaskService.get_task_by_id(session, task_id)
    return TaskResponse.model_validate(task)


@router.patch("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: str,
    task_data: TaskUpdate,
    current_user: Annotated[User, Depends(get_current_user)],
    session: Annotated[Session, Depends(get_session)]
) -> TaskResponse:
    """
    Update a task's title, description, or status.

    Data isolation: Returns 404 if task doesn't exist or belongs to another user.
    Only provided fields will be updated.

    Args:
        task_id: Task UUID
        task_data: Fields to update (all optional)
        current_user: Authenticated user from JWT token
        session: Database session

    Returns:
        TaskResponse: Updated task

    Raises:
        HTTPException: 404 if task not found or not owned by user

    Example:
        PATCH /tasks/{task_id}
        Headers: Authorization: Bearer <token>
        Body: {"title": "Updated Title"}

        Response (200):
        {
            "id": "...",
            "title": "Updated Title",
            ...
        }
    """
    # Verify task exists and belongs to current user
    is_owner = await TaskService.verify_task_ownership(session, task_id, current_user.id)

    if not is_owner:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Update task
    updated_task = await TaskService.update_task(
        session=session,
        task_id=task_id,
        title=task_data.title,
        description=task_data.description,
        status=task_data.status
    )

    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return TaskResponse.model_validate(updated_task)


@router.post("/{task_id}/complete", response_model=TaskResponse)
async def complete_task(
    task_id: str,
    current_user: Annotated[User, Depends(get_current_user)],
    session: Annotated[Session, Depends(get_session)]
) -> TaskResponse:
    """
    Mark a task as completed.

    Data isolation: Returns 404 if task doesn't exist or belongs to another user.
    Sets status to 'completed' and sets completed_at timestamp.

    Args:
        task_id: Task UUID
        current_user: Authenticated user from JWT token
        session: Database session

    Returns:
        TaskResponse: Completed task

    Raises:
        HTTPException: 404 if task not found or not owned by user

    Example:
        POST /tasks/{task_id}/complete
        Headers: Authorization: Bearer <token>

        Response (200):
        {
            "id": "...",
            "status": "completed",
            "completed_at": "2025-12-28T12:34:56Z",
            ...
        }
    """
    # Verify task exists and belongs to current user
    is_owner = await TaskService.verify_task_ownership(session, task_id, current_user.id)

    if not is_owner:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Complete task
    completed_task = await TaskService.complete_task(session, task_id)

    if not completed_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return TaskResponse.model_validate(completed_task)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: str,
    current_user: Annotated[User, Depends(get_current_user)],
    session: Annotated[Session, Depends(get_session)]
) -> Response:
    """
    Delete a task.

    Data isolation: Returns 404 if task doesn't exist or belongs to another user.

    Args:
        task_id: Task UUID
        current_user: Authenticated user from JWT token
        session: Database session

    Returns:
        Response: 204 No Content on success

    Raises:
        HTTPException: 404 if task not found or not owned by user

    Example:
        DELETE /tasks/{task_id}
        Headers: Authorization: Bearer <token>

        Response (204): No content
    """
    # Verify task exists and belongs to current user
    is_owner = await TaskService.verify_task_ownership(session, task_id, current_user.id)

    if not is_owner:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Delete task
    deleted = await TaskService.delete_task(session, task_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)
