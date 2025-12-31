"""
Database configuration and session management.

Provides SQLModel engine, session creation, and dependency injection for FastAPI.
"""
from collections.abc import Generator

from sqlmodel import Session, SQLModel, create_engine

from .config import settings

# Create engine with connection pooling
engine = create_engine(
    settings.DATABASE_URL,
    echo=False,  # Set to True for SQL query logging in development
    pool_size=settings.DB_POOL_SIZE,
    max_overflow=settings.DB_MAX_OVERFLOW,
    pool_timeout=settings.DB_POOL_TIMEOUT,
    pool_pre_ping=True,  # Verify connections before using them
)


def create_db_and_tables() -> None:
    """
    Create all database tables.

    Should be called on application startup.
    In production, use Alembic migrations instead.
    """
    SQLModel.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]:
    """
    Create a database session for dependency injection.

    Usage in FastAPI endpoints:
        @app.get("/endpoint")
        def endpoint(session: Session = Depends(get_session)):
            # Use session here
            pass

    Yields:
        Session: SQLModel database session

    Example:
        with get_session() as session:
            user = session.exec(select(User).where(User.id == user_id)).first()
    """
    with Session(engine) as session:
        yield session
