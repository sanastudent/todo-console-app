"""
Authentication API endpoints.

Provides user registration, login, and current user retrieval.
"""
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session

from src.api.dependencies import get_current_user
from src.core.database import get_session
from src.models.user import User
from src.schemas.auth import TokenResponse
from src.schemas.user import UserCreate, UserLogin, UserResponse
from src.services.auth_service import AuthService

router = APIRouter()


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register(
    user_data: UserCreate,
    session: Annotated[Session, Depends(get_session)]
) -> TokenResponse:
    """
    Register a new user.

    Creates a new user account with hashed password and returns JWT token.

    Args:
        user_data: User registration data (email, name, password)
        session: Database session

    Returns:
        TokenResponse: JWT access token and user information

    Raises:
        HTTPException: 400 if email already exists

    Example:
        POST /auth/register
        {
            "email": "user@example.com",
            "name": "John Doe",
            "password": "securepassword123"
        }

        Response:
        {
            "access_token": "eyJhbGci...",
            "token_type": "bearer",
            "user": {
                "id": "...",
                "email": "user@example.com",
                "name": "John Doe",
                "created_at": "...",
                "updated_at": "..."
            }
        }
    """
    try:
        # Register user with hashed password
        user = await AuthService.register_user(
            session=session,
            email=user_data.email,
            password=user_data.password,
            name=user_data.name
        )

        # Create JWT token
        access_token = AuthService.create_access_token(
            user_id=str(user.id),
            email=user.email
        )

        # Return token and user info
        return TokenResponse(
            access_token=access_token,
            token_type="bearer",
            user=UserResponse.model_validate(user)
        )

    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )


@router.post("/login", response_model=TokenResponse)
async def login(
    credentials: UserLogin,
    session: Annotated[Session, Depends(get_session)]
) -> TokenResponse:
    """
    Login with email and password.

    Authenticates user and returns JWT token if credentials are valid.

    Args:
        credentials: User login credentials (email, password)
        session: Database session

    Returns:
        TokenResponse: JWT access token and user information

    Raises:
        HTTPException: 401 if credentials are invalid

    Example:
        POST /auth/login
        {
            "email": "user@example.com",
            "password": "securepassword123"
        }

        Response:
        {
            "access_token": "eyJhbGci...",
            "token_type": "bearer",
            "user": {
                "id": "...",
                "email": "user@example.com",
                "name": "John Doe",
                "created_at": "...",
                "updated_at": "..."
            }
        }
    """
    # Authenticate user
    user = await AuthService.authenticate_user(
        session=session,
        email=credentials.email,
        password=credentials.password
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create JWT token
    access_token = AuthService.create_access_token(
        user_id=str(user.id),
        email=user.email
    )

    # Return token and user info
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        user=UserResponse.model_validate(user)
    )


@router.get("/me", response_model=UserResponse)
async def get_current_user_info(
    current_user: Annotated[User, Depends(get_current_user)]
) -> UserResponse:
    """
    Get current authenticated user information.

    Requires valid JWT token in Authorization header.

    Args:
        current_user: Authenticated user from JWT token

    Returns:
        UserResponse: Current user information

    Raises:
        HTTPException: 401 if token is invalid

    Example:
        GET /auth/me
        Headers: Authorization: Bearer eyJhbGci...

        Response:
        {
            "id": "...",
            "email": "user@example.com",
            "name": "John Doe",
            "created_at": "...",
            "updated_at": "..."
        }
    """
    return UserResponse.model_validate(current_user)
