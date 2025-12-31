"""
Delete old user and recreate fresh with proper password hash.
"""
from sqlmodel import Session, select, create_engine, delete
from src.models.user import User
from src.services.auth_service import AuthService
from src.core.config import settings
from datetime import datetime
from uuid import uuid4

def recreate_user():
    """Delete and recreate user."""
    email = "mrspraise786@gmail.com"  # lowercase
    password = "Welcome123!"
    name = "Mrs Praise"

    engine = create_engine(settings.DATABASE_URL)

    with Session(engine) as session:
        # Delete existing user
        statement = delete(User).where(User.email == email)
        result = session.exec(statement)
        session.commit()
        print(f"Deleted {result.rowcount} existing user(s)")

        # Create fresh user using AuthService
        user = User(
            id=uuid4(),
            email=email,
            name=name,
            password_hash=AuthService.hash_password(password),
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        session.add(user)
        session.commit()
        session.refresh(user)

        print(f"\n{'='*60}")
        print(f"USER RECREATED SUCCESSFULLY")
        print(f"{'='*60}")
        print(f"Email: {email} (or {email.upper()})")
        print(f"Password: {password}")
        print(f"Name: {name}")
        print(f"User ID: {user.id}")
        print(f"{'='*60}")
        print(f"\nYou can now login at: http://localhost:3003/login")

if __name__ == "__main__":
    recreate_user()
