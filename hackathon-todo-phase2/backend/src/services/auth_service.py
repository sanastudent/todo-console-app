"""
Authentication service for user registration, login, and JWT token management.

Handles password hashing with bcrypt and JWT token generation/verification.
"""
from datetime import datetime, timedelta
from typing import Optional
from uuid import UUID

from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlmodel import Session, select

from src.core.config import settings
from src.models.user import User

# Password hashing context (bcrypt)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class AuthService:
    """Service for authentication operations."""

    @staticmethod
    def hash_password(password: str) -> str:
        """
        Hash a plain text password using bcrypt.

        Args:
            password: Plain text password

        Returns:
            str: Bcrypt hashed password

        Example:
            >>> hashed = AuthService.hash_password("mypassword")
            >>> hashed.startswith("$2b$")
            True
        """
        return pwd_context.hash(password)

    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        """
        Verify a plain text password against a hashed password.

        Args:
            plain_password: Plain text password to verify
            hashed_password: Bcrypt hashed password

        Returns:
            bool: True if password matches, False otherwise

        Example:
            >>> hashed = AuthService.hash_password("mypassword")
            >>> AuthService.verify_password("mypassword", hashed)
            True
            >>> AuthService.verify_password("wrongpassword", hashed)
            False
        """
        return pwd_context.verify(plain_password, hashed_password)

    @staticmethod
    def create_access_token(user_id: str, email: str) -> str:
        """
        Create a JWT access token for a user.

        Args:
            user_id: User's UUID as string
            email: User's email address

        Returns:
            str: JWT access token

        Example:
            >>> token = AuthService.create_access_token("user-id", "user@example.com")
            >>> len(token) > 0
            True
        """
        expire = datetime.utcnow() + timedelta(hours=settings.ACCESS_TOKEN_EXPIRE_HOURS)
        to_encode = {
            "sub": user_id,
            "email": email,
            "exp": expire
        }
        encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
        return encoded_jwt

    @staticmethod
    def verify_token(token: str) -> Optional[dict]:
        """
        Verify and decode a JWT access token.

        Args:
            token: JWT access token

        Returns:
            dict | None: Decoded token payload if valid, None if invalid or expired

        Example:
            >>> token = AuthService.create_access_token("user-id", "user@example.com")
            >>> payload = AuthService.verify_token(token)
            >>> payload["sub"]
            'user-id'
        """
        try:
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
            return payload
        except JWTError:
            return None

    @staticmethod
    async def register_user(
        session: Session,
        email: str,
        password: str,
        name: str
    ) -> User:
        """
        Register a new user with hashed password.

        Args:
            session: Database session
            email: User's email address
            password: Plain text password (will be hashed)
            name: User's display name

        Returns:
            User: Created user object

        Raises:
            IntegrityError: If email already exists

        Example:
            >>> user = await AuthService.register_user(session, "user@example.com", "pass123", "John")
            >>> user.email
            'user@example.com'
        """
        # Hash password
        password_hash = AuthService.hash_password(password)

        # Create user (email will be lowercased by model validator)
        user = User(
            email=email,
            password_hash=password_hash,
            name=name
        )

        session.add(user)
        session.commit()
        session.refresh(user)

        return user

    @staticmethod
    async def authenticate_user(
        session: Session,
        email: str,
        password: str
    ) -> Optional[User]:
        """
        Authenticate a user with email and password.

        Args:
            session: Database session
            email: User's email address
            password: Plain text password

        Returns:
            User | None: User object if credentials are valid, None otherwise

        Example:
            >>> user = await AuthService.authenticate_user(session, "user@example.com", "correct_password")
            >>> user is not None
            True
        """
        # Get user by email (case-insensitive)
        user = await AuthService.get_user_by_email(session, email)

        if not user:
            return None

        # Verify password
        if not AuthService.verify_password(password, user.password_hash):
            return None

        return user

    @staticmethod
    async def get_user_by_email(session: Session, email: str) -> Optional[User]:
        """
        Retrieve a user by email address.

        Args:
            session: Database session
            email: User's email address (case-insensitive)

        Returns:
            User | None: User object if found, None otherwise

        Example:
            >>> user = await AuthService.get_user_by_email(session, "user@example.com")
            >>> user.email
            'user@example.com'
        """
        statement = select(User).where(User.email == email.lower())
        result = session.exec(statement)
        user = result.first()
        return user

    @staticmethod
    async def get_user_by_id(session: Session, user_id: str) -> Optional[User]:
        """
        Retrieve a user by ID.

        Args:
            session: Database session
            user_id: User's UUID as string

        Returns:
            User | None: User object if found, None otherwise

        Example:
            >>> user = await AuthService.get_user_by_id(session, "123e4567-e89b-12d3-a456-426614174000")
            >>> user is not None
            True
        """
        try:
            user_uuid = UUID(user_id)
            statement = select(User).where(User.id == user_uuid)
            result = session.exec(statement)
            user = result.first()
            return user
        except ValueError:
            # Invalid UUID format
            return None
