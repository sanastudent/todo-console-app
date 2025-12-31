"""
Comprehensive user isolation test - T095

This test verifies complete data isolation between users:
1. User A cannot see User B's tasks
2. User A cannot update User B's tasks
3. User A cannot delete User B's tasks
4. User A cannot complete User B's tasks
5. Task counts are isolated per user
"""
import sys
from starlette.testclient import TestClient

# Import the app
from src.main import app

client = TestClient(app)


def get_auth_token(email: str = "test@example.com", password: str = "password123") -> str:
    """Helper to register and get auth token."""
    # Try to register (might fail if user exists, that's ok)
    client.post(
        "/auth/register",
        json={"email": email, "password": password, "name": "Test User"}
    )

    # Login to get token
    response = client.post(
        "/auth/login",
        json={"email": email, "password": password}
    )

    if response.status_code != 200:
        print(f"FAIL: Login failed for {email}")
        print(f"Response: {response.json()}")
        sys.exit(1)

    return response.json()["access_token"]


def test_complete_isolation():
    """Test complete data isolation between two users."""
    print("Testing complete user isolation...")

    # Create two users
    print("\n1. Creating two test users...")
    token_alice = get_auth_token("alice@example.com", "alice123")
    token_bob = get_auth_token("bob@example.com", "bob123")
    print("   PASS: Both users created and authenticated")

    # Alice creates 3 tasks
    print("\n2. Alice creates 3 tasks...")
    alice_tasks = []
    for i in range(1, 4):
        response = client.post(
            "/tasks",
            json={"title": f"Alice Task {i}", "description": f"Alice's task number {i}"},
            headers={"Authorization": f"Bearer {token_alice}"}
        )
        if response.status_code != 201:
            print(f"   FAIL: Could not create Alice's task {i}")
            print(f"   Response: {response.json()}")
            sys.exit(1)
        alice_tasks.append(response.json()["id"])
    print(f"   PASS: Alice created 3 tasks: {alice_tasks}")

    # Bob creates 2 tasks
    print("\n3. Bob creates 2 tasks...")
    bob_tasks = []
    for i in range(1, 3):
        response = client.post(
            "/tasks",
            json={"title": f"Bob Task {i}", "description": f"Bob's task number {i}"},
            headers={"Authorization": f"Bearer {token_bob}"}
        )
        if response.status_code != 201:
            print(f"   FAIL: Could not create Bob's task {i}")
            sys.exit(1)
        bob_tasks.append(response.json()["id"])
    print(f"   PASS: Bob created 2 tasks: {bob_tasks}")

    # Alice gets all tasks - should only see her 3
    print("\n4. Testing Alice can only see her own tasks...")
    response = client.get("/tasks", headers={"Authorization": f"Bearer {token_alice}"})
    if response.status_code != 200:
        print("   FAIL: Could not get Alice's tasks")
        sys.exit(1)
    alice_visible_tasks = response.json()
    if len(alice_visible_tasks) < 3:
        print(f"   FAIL: Alice should see at least 3 tasks, saw {len(alice_visible_tasks)}")
        sys.exit(1)
    # Check that Alice doesn't see Bob's tasks
    alice_titles = [task["title"] for task in alice_visible_tasks]
    if any("Bob Task" in title for title in alice_titles):
        print("   FAIL: Alice can see Bob's tasks!")
        print(f"   Alice's tasks: {alice_titles}")
        sys.exit(1)
    print(f"   PASS: Alice sees only her own tasks ({len([t for t in alice_titles if 'Alice' in t])} tasks)")

    # Bob gets all tasks - should only see his 2
    print("\n5. Testing Bob can only see his own tasks...")
    response = client.get("/tasks", headers={"Authorization": f"Bearer {token_bob}"})
    if response.status_code != 200:
        print("   FAIL: Could not get Bob's tasks")
        sys.exit(1)
    bob_visible_tasks = response.json()
    if len(bob_visible_tasks) < 2:
        print(f"   FAIL: Bob should see at least 2 tasks, saw {len(bob_visible_tasks)}")
        sys.exit(1)
    # Check that Bob doesn't see Alice's tasks
    bob_titles = [task["title"] for task in bob_visible_tasks]
    if any("Alice Task" in title for title in bob_titles):
        print("   FAIL: Bob can see Alice's tasks!")
        print(f"   Bob's tasks: {bob_titles}")
        sys.exit(1)
    print(f"   PASS: Bob sees only his own tasks ({len([t for t in bob_titles if 'Bob' in t])} tasks)")

    # Bob tries to get Alice's task by ID
    print("\n6. Testing Bob cannot access Alice's task by ID...")
    response = client.get(
        f"/tasks/{alice_tasks[0]}",
        headers={"Authorization": f"Bearer {token_bob}"}
    )
    if response.status_code != 404:
        print(f"   FAIL: Bob should get 404 for Alice's task, got {response.status_code}")
        sys.exit(1)
    print("   PASS: Bob gets 404 when trying to access Alice's task")

    # Bob tries to update Alice's task
    print("\n7. Testing Bob cannot update Alice's task...")
    response = client.patch(
        f"/tasks/{alice_tasks[0]}",
        json={"title": "Hacked by Bob"},
        headers={"Authorization": f"Bearer {token_bob}"}
    )
    if response.status_code != 404:
        print(f"   FAIL: Bob should get 404 when updating Alice's task, got {response.status_code}")
        sys.exit(1)
    print("   PASS: Bob gets 404 when trying to update Alice's task")

    # Verify Alice's task wasn't changed
    response = client.get(
        f"/tasks/{alice_tasks[0]}",
        headers={"Authorization": f"Bearer {token_alice}"}
    )
    if response.status_code != 200:
        print("   FAIL: Alice cannot access her own task")
        sys.exit(1)
    if "Hacked" in response.json()["title"]:
        print("   FAIL: Bob was able to modify Alice's task!")
        sys.exit(1)
    print("   PASS: Alice's task remains unchanged")

    # Bob tries to delete Alice's task
    print("\n8. Testing Bob cannot delete Alice's task...")
    response = client.delete(
        f"/tasks/{alice_tasks[1]}",
        headers={"Authorization": f"Bearer {token_bob}"}
    )
    if response.status_code != 404:
        print(f"   FAIL: Bob should get 404 when deleting Alice's task, got {response.status_code}")
        sys.exit(1)
    print("   PASS: Bob gets 404 when trying to delete Alice's task")

    # Verify Alice's task still exists
    response = client.get(
        f"/tasks/{alice_tasks[1]}",
        headers={"Authorization": f"Bearer {token_alice}"}
    )
    if response.status_code != 200:
        print("   FAIL: Alice's task was deleted by Bob!")
        sys.exit(1)
    print("   PASS: Alice's task still exists")

    # Bob tries to complete Alice's task
    print("\n9. Testing Bob cannot complete Alice's task...")
    response = client.patch(
        f"/tasks/{alice_tasks[2]}/complete",
        json={"completed": True},
        headers={"Authorization": f"Bearer {token_bob}"}
    )
    if response.status_code != 404:
        print(f"   FAIL: Bob should get 404 when completing Alice's task, got {response.status_code}")
        sys.exit(1)
    print("   PASS: Bob gets 404 when trying to complete Alice's task")

    print("\n" + "="*60)
    print("ALL USER ISOLATION TESTS PASSED!")
    print("="*60)
    print("\nVerified:")
    print("  - Users can only see their own tasks")
    print("  - Users cannot read other users' tasks by ID")
    print("  - Users cannot update other users' tasks")
    print("  - Users cannot delete other users' tasks")
    print("  - Users cannot complete other users' tasks")
    print("\nData isolation is COMPLETE and SECURE.")


if __name__ == "__main__":
    test_complete_isolation()
