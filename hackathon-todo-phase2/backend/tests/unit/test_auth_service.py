"""
Unit tests for AuthService (TDD - tests written FIRST).

These tests MUST fail initially until the AuthService is implemented in T021.
"""
from datetime import datetime, timedelta
from uuid import UUID

import pytest
from jose import jwt
from sqlmodel import Session

from src.core.config import settings

# Will be implemented in T021
# from src.services.auth_service import AuthService


@pytest.mark.unit()
def test_hash_password():
    """
    Test that password hashing works correctly.

    MUST fail until AuthService is implemented in T021.
    """
    from src.services.auth_service import AuthService

    password = "securepassword123"
    hashed = AuthService.hash_password(password)

    # Hash should be different from original password
    assert hashed != password
    # Hash should start with bcrypt identifier
    assert hashed.startswith("$2b$")
    # Hash should be at least 60 characters (bcrypt standard)
    assert len(hashed) >= 60


@pytest.mark.unit()
def test_verify_password_correct():
    """
    Test that password verification works with correct password.

    MUST fail until AuthService is implemented in T021.
    """
    from src.services.auth_service import AuthService

    password = "securepassword123"
    hashed = AuthService.hash_password(password)

    # Correct password should verify
    assert AuthService.verify_password(password, hashed) is True


@pytest.mark.unit()
def test_verify_password_incorrect():
    """
    Test that password verification fails with incorrect password.

    MUST fail until AuthService is implemented in T021.
    """
    from src.services.auth_service import AuthService

    password = "securepassword123"
    hashed = AuthService.hash_password(password)

    # Incorrect password should not verify
    assert AuthService.verify_password("wrongpassword", hashed) is False


@pytest.mark.unit()
def test_create_access_token():
    """
    Test JWT token creation with user data.

    MUST fail until AuthService is implemented in T021.
    """
    from src.services.auth_service import AuthService

    user_id = "123e4567-e89b-12d3-a456-426614174000"
    email = "test@example.com"

    token = AuthService.create_access_token(user_id=user_id, email=email)

    # Token should be a non-empty string
    assert isinstance(token, str)
    assert len(token) > 0

    # Decode token to verify payload
    payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
    assert payload["sub"] == user_id
    assert payload["email"] == email
    assert "exp" in payload

    # Expiration should be in the future
    exp_timestamp = payload["exp"]
    exp_datetime = datetime.utcfromtimestamp(exp_timestamp)
    assert exp_datetime > datetime.utcnow()


@pytest.mark.unit()
def test_create_access_token_expiration():
    """
    Test that JWT token expires after configured time.

    MUST fail until AuthService is implemented in T021.
    """
    from src.services.auth_service import AuthService

    user_id = "123e4567-e89b-12d3-a456-426614174000"
    email = "test@example.com"

    token = AuthService.create_access_token(user_id=user_id, email=email)
    payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])

    exp_timestamp = payload["exp"]
    exp_datetime = datetime.utcfromtimestamp(exp_timestamp)
    now = datetime.utcnow()

    # Expiration should be approximately ACCESS_TOKEN_EXPIRE_HOURS from now
    expected_exp = now + timedelta(hours=settings.ACCESS_TOKEN_EXPIRE_HOURS)
    time_diff = abs((exp_datetime - expected_exp).total_seconds())

    # Allow 5 seconds tolerance for test execution time
    assert time_diff < 5


@pytest.mark.unit()
def test_verify_token_valid():
    """
    Test that valid JWT token verification works.

    MUST fail until AuthService is implemented in T021.
    """
    from src.services.auth_service import AuthService

    user_id = "123e4567-e89b-12d3-a456-426614174000"
    email = "test@example.com"

    token = AuthService.create_access_token(user_id=user_id, email=email)
    payload = AuthService.verify_token(token)

    assert payload is not None
    assert payload["sub"] == user_id
    assert payload["email"] == email


@pytest.mark.unit()
def test_verify_token_invalid():
    """
    Test that invalid JWT token returns None.

    MUST fail until AuthService is implemented in T021.
    """
    from src.services.auth_service import AuthService

    invalid_token = "invalid.jwt.token"
    payload = AuthService.verify_token(invalid_token)

    assert payload is None


@pytest.mark.unit()
def test_verify_token_expired():
    """
    Test that expired JWT token returns None.

    MUST fail until AuthService is implemented in T021.
    """
    from src.services.auth_service import AuthService

    user_id = "123e4567-e89b-12d3-a456-426614174000"
    email = "test@example.com"

    # Create token with negative expiration (already expired)
    exp = datetime.utcnow() - timedelta(hours=1)
    token_data = {
        "sub": user_id,
        "email": email,
        "exp": exp
    }
    expired_token = jwt.encode(token_data, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

    payload = AuthService.verify_token(expired_token)
    assert payload is None


@pytest.mark.unit()
async def test_register_user_success(session: Session):
    """
    Test successful user registration with password hashing.

    MUST fail until AuthService is implemented in T021.
    """
    from src.services.auth_service import AuthService

    email = "newuser@example.com"
    password = "securepassword123"
    name = "New User"

    user = await AuthService.register_user(
        session=session,
        email=email,
        password=password,
        name=name
    )

    # User should be created
    assert user is not None
    assert isinstance(user.id, UUID)
    assert user.email == email.lower()  # Email stored in lowercase
    assert user.name == name

    # Password should be hashed, not plain text
    assert user.password_hash != password
    assert user.password_hash.startswith("$2b$")

    # Should be able to verify with original password
    assert AuthService.verify_password(password, user.password_hash) is True


@pytest.mark.unit()
async def test_register_user_duplicate_email(session: Session):
    """
    Test that registering with duplicate email raises error.

    MUST fail until AuthService is implemented in T021.
    """
    from sqlalchemy.exc import IntegrityError

    from src.services.auth_service import AuthService

    email = "duplicate@example.com"
    password = "password123"
    name = "User One"

    # Create first user
    await AuthService.register_user(session, email, password, name)

    # Attempt to create second user with same email should fail
    with pytest.raises(IntegrityError):
        await AuthService.register_user(session, email, password, "User Two")


@pytest.mark.unit()
async def test_authenticate_user_success(session: Session):
    """
    Test successful user authentication with correct password.

    MUST fail until AuthService is implemented in T021.
    """
    from src.services.auth_service import AuthService

    email = "auth@example.com"
    password = "correctpassword"
    name = "Auth User"

    # Register user first
    registered_user = await AuthService.register_user(session, email, password, name)

    # Authenticate with correct password
    user = await AuthService.authenticate_user(session, email, password)

    assert user is not None
    assert user.id == registered_user.id
    assert user.email == email.lower()


@pytest.mark.unit()
async def test_authenticate_user_wrong_password(session: Session):
    """
    Test that authentication fails with wrong password.

    MUST fail until AuthService is implemented in T021.
    """
    from src.services.auth_service import AuthService

    email = "auth@example.com"
    password = "correctpassword"
    name = "Auth User"

    # Register user
    await AuthService.register_user(session, email, password, name)

    # Authenticate with wrong password
    user = await AuthService.authenticate_user(session, email, "wrongpassword")

    assert user is None


@pytest.mark.unit()
async def test_authenticate_user_nonexistent(session: Session):
    """
    Test that authentication fails for non-existent user.

    MUST fail until AuthService is implemented in T021.
    """
    from src.services.auth_service import AuthService

    user = await AuthService.authenticate_user(
        session,
        "nonexistent@example.com",
        "anypassword"
    )

    assert user is None


@pytest.mark.unit()
async def test_get_user_by_email(session: Session):
    """
    Test retrieving user by email.

    MUST fail until AuthService is implemented in T021.
    """
    from src.services.auth_service import AuthService

    email = "find@example.com"
    password = "password123"
    name = "Find Me"

    # Register user
    registered_user = await AuthService.register_user(session, email, password, name)

    # Find by email
    found_user = await AuthService.get_user_by_email(session, email)

    assert found_user is not None
    assert found_user.id == registered_user.id
    assert found_user.email == email.lower()


@pytest.mark.unit()
async def test_get_user_by_email_not_found(session: Session):
    """
    Test that getting non-existent user by email returns None.

    MUST fail until AuthService is implemented in T021.
    """
    from src.services.auth_service import AuthService

    user = await AuthService.get_user_by_email(session, "notfound@example.com")
    assert user is None


@pytest.mark.unit()
async def test_get_user_by_id(session: Session):
    """
    Test retrieving user by ID.

    MUST fail until AuthService is implemented in T021.
    """
    from src.services.auth_service import AuthService

    email = "findbyid@example.com"
    password = "password123"
    name = "Find By ID"

    # Register user
    registered_user = await AuthService.register_user(session, email, password, name)

    # Find by ID
    found_user = await AuthService.get_user_by_id(session, str(registered_user.id))

    assert found_user is not None
    assert found_user.id == registered_user.id
    assert found_user.email == email.lower()


@pytest.mark.unit()
async def test_get_user_by_id_not_found(session: Session):
    """
    Test that getting non-existent user by ID returns None.

    MUST fail until AuthService is implemented in T021.
    """
    from src.services.auth_service import AuthService

    fake_id = "123e4567-e89b-12d3-a456-426614174000"
    user = await AuthService.get_user_by_id(session, fake_id)
    assert user is None
