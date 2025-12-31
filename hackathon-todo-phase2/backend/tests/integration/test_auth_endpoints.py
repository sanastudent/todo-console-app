"""
Integration tests for authentication endpoints (TDD - tests written FIRST).

These tests MUST fail initially until the auth router is implemented in T023.
"""
import pytest
from fastapi.testclient import TestClient

# Will be uncommented after T023
# from src.main import app
# from src.core.database import get_session


@pytest.mark.integration()
def test_register_success(client: TestClient):
    """
    Test POST /auth/register with valid data creates a new user.

    MUST fail until auth router is implemented in T023.
    """
    response = client.post(
        "/auth/register",
        json={
            "email": "newuser@example.com",
            "name": "New User",
            "password": "securepassword123"
        }
    )

    assert response.status_code == 201
    data = response.json()

    # Should return access token
    assert "access_token" in data
    assert data["token_type"] == "bearer"
    assert len(data["access_token"]) > 0

    # Should return user info (without password)
    assert "user" in data
    user = data["user"]
    assert user["email"] == "newuser@example.com"
    assert user["name"] == "New User"
    assert "id" in user
    assert "created_at" in user
    assert "password" not in user
    assert "password_hash" not in user


@pytest.mark.integration()
def test_register_duplicate_email(client: TestClient):
    """
    Test POST /auth/register with duplicate email returns 400.

    MUST fail until auth router is implemented in T023.
    """
    # Register first user
    client.post(
        "/auth/register",
        json={
            "email": "duplicate@example.com",
            "name": "User One",
            "password": "password123"
        }
    )

    # Attempt to register with same email
    response = client.post(
        "/auth/register",
        json={
            "email": "duplicate@example.com",
            "name": "User Two",
            "password": "password456"
        }
    )

    assert response.status_code == 400
    data = response.json()
    assert "detail" in data
    assert "email" in data["detail"].lower() or "already" in data["detail"].lower()


@pytest.mark.integration()
def test_register_invalid_email(client: TestClient):
    """
    Test POST /auth/register with invalid email returns 422.

    MUST fail until auth router is implemented in T023.
    """
    response = client.post(
        "/auth/register",
        json={
            "email": "notanemail",
            "name": "Test User",
            "password": "password123"
        }
    )

    assert response.status_code == 422
    data = response.json()
    assert "detail" in data


@pytest.mark.integration()
def test_register_short_password(client: TestClient):
    """
    Test POST /auth/register with password < 8 chars returns 422.

    MUST fail until auth router is implemented in T023.
    """
    response = client.post(
        "/auth/register",
        json={
            "email": "test@example.com",
            "name": "Test User",
            "password": "short"  # Only 5 characters
        }
    )

    assert response.status_code == 422
    data = response.json()
    assert "detail" in data


@pytest.mark.integration()
def test_register_missing_fields(client: TestClient):
    """
    Test POST /auth/register with missing fields returns 422.

    MUST fail until auth router is implemented in T023.
    """
    response = client.post(
        "/auth/register",
        json={
            "email": "test@example.com"
            # Missing name and password
        }
    )

    assert response.status_code == 422


@pytest.mark.integration()
def test_login_success(client: TestClient):
    """
    Test POST /auth/login with correct credentials returns token.

    MUST fail until auth router is implemented in T023.
    """
    # Register user first
    client.post(
        "/auth/register",
        json={
            "email": "login@example.com",
            "name": "Login User",
            "password": "correctpassword"
        }
    )

    # Login with correct credentials
    response = client.post(
        "/auth/login",
        json={
            "email": "login@example.com",
            "password": "correctpassword"
        }
    )

    assert response.status_code == 200
    data = response.json()

    # Should return access token
    assert "access_token" in data
    assert data["token_type"] == "bearer"
    assert len(data["access_token"]) > 0

    # Should return user info
    assert "user" in data
    user = data["user"]
    assert user["email"] == "login@example.com"
    assert user["name"] == "Login User"


@pytest.mark.integration()
def test_login_wrong_password(client: TestClient):
    """
    Test POST /auth/login with wrong password returns 401.

    MUST fail until auth router is implemented in T023.
    """
    # Register user
    client.post(
        "/auth/register",
        json={
            "email": "login@example.com",
            "name": "Login User",
            "password": "correctpassword"
        }
    )

    # Login with wrong password
    response = client.post(
        "/auth/login",
        json={
            "email": "login@example.com",
            "password": "wrongpassword"
        }
    )

    assert response.status_code == 401
    data = response.json()
    assert "detail" in data


@pytest.mark.integration()
def test_login_nonexistent_user(client: TestClient):
    """
    Test POST /auth/login with non-existent user returns 401.

    MUST fail until auth router is implemented in T023.
    """
    response = client.post(
        "/auth/login",
        json={
            "email": "nonexistent@example.com",
            "password": "anypassword"
        }
    )

    assert response.status_code == 401
    data = response.json()
    assert "detail" in data


@pytest.mark.integration()
def test_login_case_insensitive_email(client: TestClient):
    """
    Test POST /auth/login with case variations of email.

    MUST fail until auth router is implemented in T023.
    """
    # Register with lowercase
    client.post(
        "/auth/register",
        json={
            "email": "case@example.com",
            "name": "Case User",
            "password": "password123"
        }
    )

    # Login with uppercase email should work
    response = client.post(
        "/auth/login",
        json={
            "email": "CASE@EXAMPLE.COM",
            "password": "password123"
        }
    )

    assert response.status_code == 200


@pytest.mark.integration()
def test_get_current_user_success(client: TestClient):
    """
    Test GET /auth/me with valid token returns user info.

    MUST fail until auth router is implemented in T023.
    """
    # Register and get token
    register_response = client.post(
        "/auth/register",
        json={
            "email": "me@example.com",
            "name": "Me User",
            "password": "password123"
        }
    )
    token = register_response.json()["access_token"]

    # Get current user with token
    response = client.get(
        "/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    data = response.json()

    assert data["email"] == "me@example.com"
    assert data["name"] == "Me User"
    assert "id" in data
    assert "created_at" in data
    assert "password" not in data
    assert "password_hash" not in data


@pytest.mark.integration()
def test_get_current_user_no_token(client: TestClient):
    """
    Test GET /auth/me without token returns 401.

    MUST fail until auth router is implemented in T023.
    """
    response = client.get("/auth/me")

    assert response.status_code == 401
    data = response.json()
    assert "detail" in data


@pytest.mark.integration()
def test_get_current_user_invalid_token(client: TestClient):
    """
    Test GET /auth/me with invalid token returns 401.

    MUST fail until auth router is implemented in T023.
    """
    response = client.get(
        "/auth/me",
        headers={"Authorization": "Bearer invalid.token.here"}
    )

    assert response.status_code == 401
    data = response.json()
    assert "detail" in data


@pytest.mark.integration()
def test_get_current_user_malformed_header(client: TestClient):
    """
    Test GET /auth/me with malformed Authorization header returns 401.

    MUST fail until auth router is implemented in T023.
    """
    # Missing "Bearer" prefix
    response = client.get(
        "/auth/me",
        headers={"Authorization": "just-a-token"}
    )

    assert response.status_code == 401
