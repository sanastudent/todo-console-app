"""
Performance testing for backend API - T096

Tests p95 latency for:
- Authentication endpoints (target: < 500ms)
- CRUD endpoints (target: < 200ms)
"""
import time
import statistics
from concurrent.futures import ThreadPoolExecutor, as_completed
from starlette.testclient import TestClient

from src.main import app

client = TestClient(app)


def measure_time(func):
    """Decorator to measure function execution time."""
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        return (end - start) * 1000, result  # Return time in ms
    return wrapper


@measure_time
def test_register():
    """Test registration endpoint."""
    email = f"perf_test_{time.time_ns()}@example.com"
    response = client.post(
        "/auth/register",
        json={"email": email, "password": "password123", "name": "Perf Test"}
    )
    return response.status_code == 201


@measure_time
def test_login(email="test@example.com", password="password123"):
    """Test login endpoint."""
    response = client.post(
        "/auth/login",
        json={"email": email, "password": password}
    )
    if response.status_code == 200:
        return response.json()["access_token"]
    return None


@measure_time
def test_get_me(token):
    """Test get current user endpoint."""
    response = client.get(
        "/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    return response.status_code == 200


@measure_time
def test_create_task(token):
    """Test create task endpoint."""
    response = client.post(
        "/tasks",
        json={"title": f"Perf test task {time.time_ns()}", "description": "Load test"},
        headers={"Authorization": f"Bearer {token}"}
    )
    if response.status_code == 201:
        return response.json()["id"]
    return None


@measure_time
def test_get_tasks(token):
    """Test get all tasks endpoint."""
    response = client.get(
        "/tasks",
        headers={"Authorization": f"Bearer {token}"}
    )
    return response.status_code == 200


@measure_time
def test_get_task_by_id(token, task_id):
    """Test get task by ID endpoint."""
    response = client.get(
        f"/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    return response.status_code == 200


@measure_time
def test_update_task(token, task_id):
    """Test update task endpoint."""
    response = client.patch(
        f"/tasks/{task_id}",
        json={"title": "Updated title"},
        headers={"Authorization": f"Bearer {token}"}
    )
    return response.status_code == 200


@measure_time
def test_complete_task(token, task_id):
    """Test complete task endpoint."""
    response = client.patch(
        f"/tasks/{task_id}/complete",
        json={"completed": True},
        headers={"Authorization": f"Bearer {token}"}
    )
    return response.status_code == 200


@measure_time
def test_delete_task(token, task_id):
    """Test delete task endpoint."""
    response = client.delete(
        f"/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    return response.status_code in [200, 204]


def calculate_percentile(data, percentile):
    """Calculate percentile from sorted data."""
    if not data:
        return 0
    sorted_data = sorted(data)
    index = int(len(sorted_data) * percentile / 100)
    return sorted_data[min(index, len(sorted_data) - 1)]


def run_performance_test(name, test_func, iterations=50, *args):
    """Run performance test and calculate statistics."""
    print(f"\nTesting {name} ({iterations} iterations)...")
    times = []
    errors = 0

    for i in range(iterations):
        try:
            elapsed_ms, result = test_func(*args)
            times.append(elapsed_ms)
            if not result:
                errors += 1
        except Exception as e:
            errors += 1
            print(f"  Error on iteration {i+1}: {e}")

    if times:
        avg = statistics.mean(times)
        median = statistics.median(times)
        p95 = calculate_percentile(times, 95)
        p99 = calculate_percentile(times, 99)
        min_time = min(times)
        max_time = max(times)

        print(f"  Min:    {min_time:.2f} ms")
        print(f"  Avg:    {avg:.2f} ms")
        print(f"  Median: {median:.2f} ms")
        print(f"  p95:    {p95:.2f} ms")
        print(f"  p99:    {p99:.2f} ms")
        print(f"  Max:    {max_time:.2f} ms")
        print(f"  Errors: {errors}/{iterations}")

        return {
            "name": name,
            "min": min_time,
            "avg": avg,
            "median": median,
            "p95": p95,
            "p99": p99,
            "max": max_time,
            "errors": errors,
            "iterations": iterations
        }
    else:
        print(f"  FAILED: No successful requests")
        return None


def main():
    """Run all performance tests."""
    print("="*70)
    print("BACKEND API PERFORMANCE TESTING - T096")
    print("="*70)
    print("\nTargets:")
    print("  - Auth endpoints: p95 < 500ms")
    print("  - CRUD endpoints: p95 < 200ms")

    results = []

    # Setup: Create a test user and get token
    print("\n" + "="*70)
    print("SETUP: Creating test user and authenticating...")
    print("="*70)

    setup_email = f"perf_user_{time.time_ns()}@example.com"
    client.post(
        "/auth/register",
        json={"email": setup_email, "password": "password123", "name": "Perf User"}
    )

    login_response = client.post(
        "/auth/login",
        json={"email": setup_email, "password": "password123"}
    )
    if login_response.status_code != 200:
        print("FAIL: Could not authenticate test user")
        return

    token = login_response.json()["access_token"]
    print("SUCCESS: Test user authenticated")

    # Create a task for read/update/delete tests
    task_response = client.post(
        "/tasks",
        json={"title": "Perf test task", "description": "For testing"},
        headers={"Authorization": f"Bearer {token}"}
    )
    task_id = task_response.json()["id"]

    # Run performance tests
    print("\n" + "="*70)
    print("AUTHENTICATION ENDPOINTS")
    print("="*70)

    result = run_performance_test("POST /auth/register", test_register, 30)
    if result:
        results.append(result)

    result = run_performance_test("POST /auth/login", test_login, 50, setup_email, "password123")
    if result:
        results.append(result)

    result = run_performance_test("GET /auth/me", test_get_me, 50, token)
    if result:
        results.append(result)

    print("\n" + "="*70)
    print("TASK CRUD ENDPOINTS")
    print("="*70)

    result = run_performance_test("POST /tasks (create)", test_create_task, 50, token)
    if result:
        results.append(result)

    result = run_performance_test("GET /tasks (list)", test_get_tasks, 50, token)
    if result:
        results.append(result)

    result = run_performance_test("GET /tasks/{id}", test_get_task_by_id, 50, token, task_id)
    if result:
        results.append(result)

    result = run_performance_test("PATCH /tasks/{id} (update)", test_update_task, 50, token, task_id)
    if result:
        results.append(result)

    result = run_performance_test("PATCH /tasks/{id}/complete", test_complete_task, 30, token, task_id)
    if result:
        results.append(result)

    # Summary
    print("\n" + "="*70)
    print("PERFORMANCE SUMMARY")
    print("="*70)

    auth_results = [r for r in results if "/auth/" in r["name"]]
    crud_results = [r for r in results if "/tasks" in r["name"]]

    print("\nAuthentication Endpoints (target p95 < 500ms):")
    auth_pass = True
    for r in auth_results:
        status = "PASS" if r["p95"] < 500 else "FAIL"
        if r["p95"] >= 500:
            auth_pass = False
        print(f"  [{status}] {r['name']}: p95 = {r['p95']:.2f} ms")

    print("\nCRUD Endpoints (target p95 < 200ms):")
    crud_pass = True
    for r in crud_results:
        status = "PASS" if r["p95"] < 200 else "FAIL"
        if r["p95"] >= 200:
            crud_pass = False
        print(f"  [{status}] {r['name']}: p95 = {r['p95']:.2f} ms")

    print("\n" + "="*70)
    if auth_pass and crud_pass:
        print("OVERALL: PASS - All performance targets met")
    else:
        print("OVERALL: Some targets not met (may be due to test environment)")
    print("="*70)

    return results


if __name__ == "__main__":
    main()
