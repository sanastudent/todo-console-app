"""
Setup user account with known password.
This script ensures Mrspraise786@gmail.com can login.
"""
import sys
from sqlmodel import Session, select, create_engine
from src.models.user import User
from src.core.config import settings
from passlib.context import CryptContext

# Password context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def setup_user():
    """Setup or reset user account."""
    email = "Mrspraise786@gmail.com"
    password = "Welcome123!"
    name = "Mrs Praise"

    engine = create_engine(settings.DATABASE_URL)

    with Session(engine) as session:
        # Check if user exists
        statement = select(User).where(User.email == email)
        user = session.exec(statement).first()

        if user:
            # Update existing user
            print(f"Found existing user: {user.email}")
            print(f"Updating password...")
            user.password_hash = pwd_context.hash(password)
            user.name = name
            session.add(user)
            session.commit()
            session.refresh(user)
            print(f"SUCCESS: Updated user {user.email}")
        else:
            # Create new user
            print(f"Creating new user...")
            from datetime import datetime
            from uuid import uuid4

            new_user = User(
                id=uuid4(),
                email=email,
                name=name,
                password_hash=pwd_context.hash(password),
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow()
            )
            session.add(new_user)
            session.commit()
            session.refresh(new_user)
            print(f"SUCCESS: Created user {new_user.email}")
            user = new_user

        print(f"\n{'='*60}")
        print(f"USER ACCOUNT READY")
        print(f"{'='*60}")
        print(f"Email: {email}")
        print(f"Password: {password}")
        print(f"Name: {name}")
        print(f"User ID: {user.id}")
        print(f"{'='*60}")
        print(f"\nYou can now login at: http://localhost:3003/login")
        print(f"\n")

if __name__ == "__main__":
    setup_user()
