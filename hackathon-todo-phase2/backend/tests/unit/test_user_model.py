"""
Unit tests for User model (TDD - tests written FIRST).

These tests MUST fail initially until the User model is implemented in T014.
"""
from uuid import UUID

import pytest
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session

from src.models.user import User


@pytest.mark.unit()
def test_user_model_creation(session: Session):
    """
    Test creating a User model with valid data.

    MUST fail until User model is implemented in T014.
    """
    user = User(
        email="test@example.com",
        password_hash="$2b$12$hashedpassword...",
        name="Test User"
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    assert user.id is not None
    assert isinstance(user.id, UUID)
    assert user.email == "test@example.com"
    assert user.password_hash == "$2b$12$hashedpassword..."
    assert user.name == "Test User"
    assert user.created_at is not None
    assert user.updated_at is not None


@pytest.mark.unit()
def test_user_email_unique_constraint(session: Session):
    """
    Test that duplicate email addresses raise an error.

    MUST fail until User model is implemented in T014.
    """
    # Create first user
    user1 = User(
        email="duplicate@example.com",
        password_hash="hash1",
        name="User One"
    )
    session.add(user1)
    session.commit()

    # Attempt to create second user with same email
    user2 = User(
        email="duplicate@example.com",
        password_hash="hash2",
        name="User Two"
    )
    session.add(user2)

    with pytest.raises(IntegrityError):
        session.commit()


@pytest.mark.unit()
def test_user_email_format_validation(session: Session):
    """
    Test that invalid email formats are rejected.

    MUST fail until User model is implemented in T014.
    """
    # Invalid email formats
    invalid_emails = [
        "notanemail",
        "@example.com",
        "user@",
        "user @example.com",
        "",
    ]

    for invalid_email in invalid_emails:
        with pytest.raises((ValidationError, ValueError)):
            User(
                email=invalid_email,
                password_hash="hash",
                name="Test User"
            )


@pytest.mark.unit()
def test_user_password_hash_not_empty(session: Session):
    """
    Test that password_hash cannot be empty.

    MUST fail until User model is implemented in T014.
    """
    # Empty password hash
    with pytest.raises((ValidationError, ValueError)):
        User(
            email="test@example.com",
            password_hash="",
            name="Test User"
        )

    # None password hash
    with pytest.raises((ValidationError, ValueError)):
        User(
            email="test@example.com",
            password_hash=None,  # type: ignore
            name="Test User"
        )


@pytest.mark.unit()
def test_user_name_required(session: Session):
    """
    Test that name field is required and cannot be empty.

    MUST fail until User model is implemented in T014.
    """
    # Empty name
    with pytest.raises((ValidationError, ValueError)):
        User(
            email="test@example.com",
            password_hash="hash",
            name=""
        )

    # Whitespace-only name
    with pytest.raises((ValidationError, ValueError)):
        User(
            email="test@example.com",
            password_hash="hash",
            name="   "
        )


@pytest.mark.unit()
def test_user_email_lowercase_storage(session: Session):
    """
    Test that email is stored in lowercase for case-insensitive matching.

    MUST fail until User model is implemented in T014.
    """
    user = User(
        email="Test.User@EXAMPLE.COM",
        password_hash="hash",
        name="Test User"
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    # Email should be stored in lowercase
    assert user.email == "test.user@example.com"


@pytest.mark.unit()
def test_user_timestamps_auto_set(session: Session):
    """
    Test that created_at and updated_at are automatically set.

    MUST fail until User model is implemented in T014.
    """
    from datetime import datetime

    user = User(
        email="test@example.com",
        password_hash="hash",
        name="Test User"
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    assert user.created_at is not None
    assert user.updated_at is not None
    assert isinstance(user.created_at, datetime)
    assert isinstance(user.updated_at, datetime)

    # created_at and updated_at should be close to now
    now = datetime.utcnow()
    assert (now - user.created_at).total_seconds() < 2
    assert (now - user.updated_at).total_seconds() < 2
