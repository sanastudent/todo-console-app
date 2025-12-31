from src.models.user import User
from src.models.task import Task
from pydantic import ValidationError

# Test 1: Invalid email
try:
    u = User(email='invalid', password_hash='hash', name='Test')
    print(f"FAIL Test 1: Invalid email should raise error, got: {u}")
except (ValidationError, ValueError) as e:
    print(f"PASS Test 1: Invalid email raised: {type(e).__name__}")

# Test 2: Empty password hash
try:
    u = User(email='test@example.com', password_hash='', name='Test')
    print(f"FAIL Test 2: Empty password should raise error, got: {u}")
except (ValidationError, ValueError) as e:
    print(f"PASS Test 2: Empty password raised: {type(e).__name__}")

# Test 3: Empty name
try:
    u = User(email='test@example.com', password_hash='hash', name='')
    print(f"FAIL Test 3: Empty name should raise error, got: {u}")
except (ValidationError, ValueError) as e:
    print(f"PASS Test 3: Empty name raised: {type(e).__name__}")

# Test 4: Whitespace name
try:
    u = User(email='test@example.com', password_hash='hash', name='   ')
    print(f"FAIL Test 4: Whitespace name should raise error, got: {u}")
except (ValidationError, ValueError) as e:
    print(f"PASS Test 4: Whitespace name raised: {type(e).__name__}")

# Test 5: Empty title
try:
    from uuid import uuid4
    user_id = uuid4()
    t = Task(user_id=user_id, title='')
    print(f"FAIL Test 5: Empty title should raise error, got: {t}")
except (ValidationError, ValueError) as e:
    print(f"PASS Test 5: Empty title raised: {type(e).__name__}")

# Test 6: Long title (> 100 chars)
try:
    from uuid import uuid4
    user_id = uuid4()
    t = Task(user_id=user_id, title='a' * 101)
    print(f"FAIL Test 6: Long title should raise error, got: {t}")
except (ValidationError, ValueError) as e:
    print(f"PASS Test 6: Long title raised: {type(e).__name__}")

# Test 7: Invalid status
try:
    from uuid import uuid4
    user_id = uuid4()
    t = Task(user_id=user_id, title='Task', status='invalid')
    print(f"FAIL Test 7: Invalid status should raise error, got: {t}")
except (ValidationError, ValueError) as e:
    print(f"PASS Test 7: Invalid status raised: {type(e).__name__}")

# Test 8: Long description (> 500 chars)
try:
    from uuid import uuid4
    user_id = uuid4()
    t = Task(user_id=user_id, title='Task', description='a' * 501)
    print(f"FAIL Test 8: Long description should raise error, got: {t}")
except (ValidationError, ValueError) as e:
    print(f"PASS Test 8: Long description raised: {type(e).__name__}")
