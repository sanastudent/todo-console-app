"""
Integration tests for task endpoints (TDD - tests written FIRST).

These tests MUST fail initially until the task router is implemented in T029.
"""
import pytest
from fastapi.testclient import TestClient


def get_auth_token(client: TestClient, email: str = "user@example.com", password: str = "password123") -> str:
    """Helper to register a user and get JWT token."""
    response = client.post(
        "/auth/register",
        json={"email": email, "name": "Test User", "password": password}
    )
    return response.json()["access_token"]


@pytest.mark.integration()
def test_create_task_success(client: TestClient):
    """
    Test POST /tasks creates a new task for authenticated user.

    MUST fail until task router is implemented in T029.
    """
    token = get_auth_token(client)

    response = client.post(
        "/tasks",
        json={"title": "Buy groceries", "description": "Milk, eggs, bread"},
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 201
    data = response.json()

    assert "id" in data
    assert data["title"] == "Buy groceries"
    assert data["description"] == "Milk, eggs, bread"
    assert data["status"] == "pending"
    assert data["completed_at"] is None
    assert "created_at" in data
    assert "updated_at" in data
    assert "user_id" in data


@pytest.mark.integration()
def test_create_task_minimal(client: TestClient):
    """
    Test POST /tasks with only title (no description).

    MUST fail until task router is implemented in T029.
    """
    token = get_auth_token(client)

    response = client.post(
        "/tasks",
        json={"title": "Simple task"},
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Simple task"
    assert data["description"] == ""


@pytest.mark.integration()
def test_create_task_unauthorized(client: TestClient):
    """
    Test POST /tasks without token returns 401.

    MUST fail until task router is implemented in T029.
    """
    response = client.post(
        "/tasks",
        json={"title": "Task"}
    )

    assert response.status_code == 401


@pytest.mark.integration()
def test_create_task_invalid_title(client: TestClient):
    """
    Test POST /tasks with empty title returns 422.

    MUST fail until task router is implemented in T029.
    """
    token = get_auth_token(client)

    response = client.post(
        "/tasks",
        json={"title": ""},
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 422


@pytest.mark.integration()
def test_get_all_tasks(client: TestClient):
    """
    Test GET /tasks returns all tasks for authenticated user.

    MUST fail until task router is implemented in T029.
    """
    token = get_auth_token(client)

    # Create multiple tasks
    client.post("/tasks", json={"title": "Task 1"}, headers={"Authorization": f"Bearer {token}"})
    client.post("/tasks", json={"title": "Task 2"}, headers={"Authorization": f"Bearer {token}"})
    client.post("/tasks", json={"title": "Task 3"}, headers={"Authorization": f"Bearer {token}"})

    # Get all tasks
    response = client.get("/tasks", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200
    data = response.json()

    assert isinstance(data, list)
    assert len(data) == 3
    assert all("id" in task for task in data)
    assert all("title" in task for task in data)


@pytest.mark.integration()
def test_get_all_tasks_empty(client: TestClient):
    """
    Test GET /tasks returns empty list when user has no tasks.

    MUST fail until task router is implemented in T029.
    """
    token = get_auth_token(client)

    response = client.get("/tasks", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200
    data = response.json()
    assert data == []


@pytest.mark.integration()
def test_get_all_tasks_data_isolation(client: TestClient):
    """
    Test GET /tasks only returns current user's tasks (data isolation).

    MUST fail until task router is implemented in T029.
    """
    token1 = get_auth_token(client, "user1@example.com")
    token2 = get_auth_token(client, "user2@example.com")

    # User 1 creates tasks
    client.post("/tasks", json={"title": "User 1 Task 1"}, headers={"Authorization": f"Bearer {token1}"})
    client.post("/tasks", json={"title": "User 1 Task 2"}, headers={"Authorization": f"Bearer {token1}"})

    # User 2 creates task
    client.post("/tasks", json={"title": "User 2 Task"}, headers={"Authorization": f"Bearer {token2}"})

    # User 1 should only see their tasks
    response1 = client.get("/tasks", headers={"Authorization": f"Bearer {token1}"})
    data1 = response1.json()
    assert len(data1) == 2
    assert all("User 1" in task["title"] for task in data1)

    # User 2 should only see their task
    response2 = client.get("/tasks", headers={"Authorization": f"Bearer {token2}"})
    data2 = response2.json()
    assert len(data2) == 1
    assert "User 2" in data2[0]["title"]


@pytest.mark.integration()
def test_get_task_by_id(client: TestClient):
    """
    Test GET /tasks/{id} returns specific task.

    MUST fail until task router is implemented in T029.
    """
    token = get_auth_token(client)

    # Create task
    create_response = client.post(
        "/tasks",
        json={"title": "Specific Task"},
        headers={"Authorization": f"Bearer {token}"}
    )
    task_id = create_response.json()["id"]

    # Get task by ID
    response = client.get(f"/tasks/{task_id}", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["title"] == "Specific Task"


@pytest.mark.integration()
def test_get_task_by_id_not_found(client: TestClient):
    """
    Test GET /tasks/{id} with non-existent ID returns 404.

    MUST fail until task router is implemented in T029.
    """
    token = get_auth_token(client)
    fake_id = "123e4567-e89b-12d3-a456-426614174000"

    response = client.get(f"/tasks/{fake_id}", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 404


@pytest.mark.integration()
def test_get_task_by_id_wrong_user(client: TestClient):
    """
    Test GET /tasks/{id} returns 404 for other user's task (data isolation).

    MUST fail until task router is implemented in T029.
    """
    token1 = get_auth_token(client, "user1@example.com")
    token2 = get_auth_token(client, "user2@example.com")

    # User 1 creates task
    create_response = client.post(
        "/tasks",
        json={"title": "User 1 Task"},
        headers={"Authorization": f"Bearer {token1}"}
    )
    task_id = create_response.json()["id"]

    # User 2 tries to access User 1's task
    response = client.get(f"/tasks/{task_id}", headers={"Authorization": f"Bearer {token2}"})

    assert response.status_code == 404


@pytest.mark.integration()
def test_update_task(client: TestClient):
    """
    Test PATCH /tasks/{id} updates a task.

    MUST fail until task router is implemented in T029.
    """
    token = get_auth_token(client)

    # Create task
    create_response = client.post(
        "/tasks",
        json={"title": "Original Title", "description": "Original Description"},
        headers={"Authorization": f"Bearer {token}"}
    )
    task_id = create_response.json()["id"]

    # Update task
    response = client.patch(
        f"/tasks/{task_id}",
        json={"title": "Updated Title", "description": "Updated Description"},
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["description"] == "Updated Description"


@pytest.mark.integration()
def test_update_task_partial(client: TestClient):
    """
    Test PATCH /tasks/{id} with partial update.

    MUST fail until task router is implemented in T029.
    """
    token = get_auth_token(client)

    # Create task
    create_response = client.post(
        "/tasks",
        json={"title": "Title", "description": "Description"},
        headers={"Authorization": f"Bearer {token}"}
    )
    task_id = create_response.json()["id"]

    # Update only title
    response = client.patch(
        f"/tasks/{task_id}",
        json={"title": "New Title"},
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "New Title"
    assert data["description"] == "Description"  # Unchanged


@pytest.mark.integration()
def test_update_task_not_found(client: TestClient):
    """
    Test PATCH /tasks/{id} with non-existent ID returns 404.

    MUST fail until task router is implemented in T029.
    """
    token = get_auth_token(client)
    fake_id = "123e4567-e89b-12d3-a456-426614174000"

    response = client.patch(
        f"/tasks/{fake_id}",
        json={"title": "New Title"},
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 404


@pytest.mark.integration()
def test_update_task_wrong_user(client: TestClient):
    """
    Test PATCH /tasks/{id} returns 404 for other user's task.

    MUST fail until task router is implemented in T029.
    """
    token1 = get_auth_token(client, "user1@example.com")
    token2 = get_auth_token(client, "user2@example.com")

    # User 1 creates task
    create_response = client.post(
        "/tasks",
        json={"title": "User 1 Task"},
        headers={"Authorization": f"Bearer {token1}"}
    )
    task_id = create_response.json()["id"]

    # User 2 tries to update User 1's task
    response = client.patch(
        f"/tasks/{task_id}",
        json={"title": "Hacked Title"},
        headers={"Authorization": f"Bearer {token2}"}
    )

    assert response.status_code == 404


@pytest.mark.integration()
def test_complete_task(client: TestClient):
    """
    Test POST /tasks/{id}/complete marks task as completed.

    MUST fail until task router is implemented in T029.
    """
    token = get_auth_token(client)

    # Create task
    create_response = client.post(
        "/tasks",
        json={"title": "Task to complete"},
        headers={"Authorization": f"Bearer {token}"}
    )
    task_id = create_response.json()["id"]

    # Complete task
    response = client.post(
        f"/tasks/{task_id}/complete",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "completed"
    assert data["completed_at"] is not None


@pytest.mark.integration()
def test_complete_task_not_found(client: TestClient):
    """
    Test POST /tasks/{id}/complete with non-existent ID returns 404.

    MUST fail until task router is implemented in T029.
    """
    token = get_auth_token(client)
    fake_id = "123e4567-e89b-12d3-a456-426614174000"

    response = client.post(
        f"/tasks/{fake_id}/complete",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 404


@pytest.mark.integration()
def test_complete_task_wrong_user(client: TestClient):
    """
    Test POST /tasks/{id}/complete returns 404 for other user's task.

    MUST fail until task router is implemented in T029.
    """
    token1 = get_auth_token(client, "user1@example.com")
    token2 = get_auth_token(client, "user2@example.com")

    # User 1 creates task
    create_response = client.post(
        "/tasks",
        json={"title": "User 1 Task"},
        headers={"Authorization": f"Bearer {token1}"}
    )
    task_id = create_response.json()["id"]

    # User 2 tries to complete User 1's task
    response = client.post(
        f"/tasks/{task_id}/complete",
        headers={"Authorization": f"Bearer {token2}"}
    )

    assert response.status_code == 404


@pytest.mark.integration()
def test_delete_task(client: TestClient):
    """
    Test DELETE /tasks/{id} deletes a task.

    MUST fail until task router is implemented in T029.
    """
    token = get_auth_token(client)

    # Create task
    create_response = client.post(
        "/tasks",
        json={"title": "Task to delete"},
        headers={"Authorization": f"Bearer {token}"}
    )
    task_id = create_response.json()["id"]

    # Delete task
    response = client.delete(
        f"/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 204

    # Verify task is gone
    get_response = client.get(f"/tasks/{task_id}", headers={"Authorization": f"Bearer {token}"})
    assert get_response.status_code == 404


@pytest.mark.integration()
def test_delete_task_not_found(client: TestClient):
    """
    Test DELETE /tasks/{id} with non-existent ID returns 404.

    MUST fail until task router is implemented in T029.
    """
    token = get_auth_token(client)
    fake_id = "123e4567-e89b-12d3-a456-426614174000"

    response = client.delete(
        f"/tasks/{fake_id}",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 404


@pytest.mark.integration()
def test_delete_task_wrong_user(client: TestClient):
    """
    Test DELETE /tasks/{id} returns 404 for other user's task.

    MUST fail until task router is implemented in T029.
    """
    token1 = get_auth_token(client, "user1@example.com")
    token2 = get_auth_token(client, "user2@example.com")

    # User 1 creates task
    create_response = client.post(
        "/tasks",
        json={"title": "User 1 Task"},
        headers={"Authorization": f"Bearer {token1}"}
    )
    task_id = create_response.json()["id"]

    # User 2 tries to delete User 1's task
    response = client.delete(
        f"/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token2}"}
    )

    assert response.status_code == 404
