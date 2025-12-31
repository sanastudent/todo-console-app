"""
Reset password for a specific user.
Usage: python reset_user_password.py <email> <new_password>
"""
import sys
from sqlmodel import Session, select, create_engine
from src.models.user import User
from src.services.auth_service import AuthService
from src.core.config import settings

def reset_password(email: str, new_password: str):
    """Reset password for user with given email."""
    engine = create_engine(settings.DATABASE_URL)

    with Session(engine) as session:
        # Find user
        statement = select(User).where(User.email == email)
        user = session.exec(statement).first()

        if not user:
            print(f"ERROR: User with email '{email}' not found!")
            return False

        # Hash new password
        hashed_password = AuthService.hash_password(new_password)

        # Update password
        user.password_hash = hashed_password
        session.add(user)
        session.commit()

        print(f"SUCCESS: Password reset for user: {user.email}")
        print(f"User ID: {user.id}")
        print(f"Name: {user.name}")
        print(f"\nYou can now login with:")
        print(f"  Email: {email}")
        print(f"  Password: {new_password}")

        return True

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python reset_user_password.py <email> <new_password>")
        print("\nExample:")
        print('  python reset_user_password.py "Mrspraise786@gmail.com" "NewPassword123!"')
        sys.exit(1)

    email = sys.argv[1]
    new_password = sys.argv[2]

    print(f"\nResetting password for: {email}")
    print("-" * 50)

    success = reset_password(email, new_password)

    if not success:
        sys.exit(1)
