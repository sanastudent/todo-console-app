# REST API Specification

## Overview

This document specifies all REST API endpoints for the Todo Web Application. All task endpoints require JWT authentication. The API follows RESTful conventions and returns JSON responses.

## Base URL

```
Development: http://localhost:8000/api/v1
Production: https://api.yourdomain.com/api/v1
```

## Authentication

All protected endpoints require a JWT token in the Authorization header:

```
Authorization: Bearer <jwt_token>
```

### JWT Token Structure
```json
{
  "sub": "user_id",
  "email": "user@example.com",
  "exp": 1735574400,
  "iat": 1735488000
}
```

## Common Response Formats

### Success Response
```json
{
  "data": { ... },
  "message": "Success message"
}
```

### Error Response
```json
{
  "error": "Error message",
  "code": "ERROR_CODE",
  "details": { ... }
}
```

## HTTP Status Codes

- `200 OK` - Successful GET, PATCH requests
- `201 Created` - Successful POST request
- `204 No Content` - Successful DELETE request
- `400 Bad Request` - Validation error
- `401 Unauthorized` - Missing or invalid authentication
- `403 Forbidden` - User lacks permission (not used in Phase 2)
- `404 Not Found` - Resource not found
- `422 Unprocessable Entity` - Semantic validation error
- `429 Too Many Requests` - Rate limit exceeded
- `500 Internal Server Error` - Server error

---

## Authentication Endpoints

### Register User

Create a new user account.

**Endpoint:** `POST /auth/register`

**Authentication:** Not required

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "SecurePassword123!",
  "name": "John Doe"
}
```

**Validation:**
- `email`: Valid email format, unique, max 255 chars
- `password`: Minimum 8 characters, must contain letter and number
- `name`: Required, 1-100 characters

**Success Response (201 Created):**
```json
{
  "data": {
    "user": {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "email": "user@example.com",
      "name": "John Doe",
      "created_at": "2025-12-28T10:00:00Z"
    },
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
  },
  "message": "User registered successfully"
}
```

**Error Responses:**

**400 Bad Request** - Invalid input
```json
{
  "error": "Invalid email format",
  "code": "VALIDATION_ERROR"
}
```

**409 Conflict** - Email already exists
```json
{
  "error": "Email already registered",
  "code": "EMAIL_EXISTS"
}
```

---

### Login User

Authenticate and receive JWT token.

**Endpoint:** `POST /auth/login`

**Authentication:** Not required

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "SecurePassword123!"
}
```

**Success Response (200 OK):**
```json
{
  "data": {
    "user": {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "email": "user@example.com",
      "name": "John Doe"
    },
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "expires_at": "2025-12-29T10:00:00Z"
  },
  "message": "Login successful"
}
```

**Error Responses:**

**401 Unauthorized** - Invalid credentials
```json
{
  "error": "Invalid email or password",
  "code": "INVALID_CREDENTIALS"
}
```

---

### Get Current User

Retrieve currently authenticated user information.

**Endpoint:** `GET /auth/me`

**Authentication:** Required

**Success Response (200 OK):**
```json
{
  "data": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "email": "user@example.com",
    "name": "John Doe",
    "created_at": "2025-12-28T10:00:00Z",
    "task_count": 15
  }
}
```

**Error Responses:**

**401 Unauthorized** - Invalid or expired token
```json
{
  "error": "Authentication required",
  "code": "UNAUTHORIZED"
}
```

---

## Task Endpoints

### Create Task

Create a new task for the authenticated user.

**Endpoint:** `POST /tasks`

**Authentication:** Required

**Request Body:**
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread, and vegetables"
}
```

**Validation:**
- `title`: Required, 1-100 characters, trimmed
- `description`: Optional, max 500 characters, trimmed, defaults to ""

**Success Response (201 Created):**
```json
{
  "data": {
    "id": "650e8400-e29b-41d4-a716-446655440000",
    "user_id": "550e8400-e29b-41d4-a716-446655440000",
    "title": "Buy groceries",
    "description": "Milk, eggs, bread, and vegetables",
    "status": "pending",
    "created_at": "2025-12-28T14:30:00Z",
    "updated_at": "2025-12-28T14:30:00Z",
    "completed_at": null
  },
  "message": "Task created successfully"
}
```

**Error Responses:**

**400 Bad Request** - Validation error
```json
{
  "error": "Title must be between 1 and 100 characters",
  "code": "VALIDATION_ERROR",
  "details": {
    "field": "title",
    "constraint": "length"
  }
}
```

**401 Unauthorized** - Not authenticated
```json
{
  "error": "Authentication required",
  "code": "UNAUTHORIZED"
}
```

**Example curl:**
```bash
curl -X POST http://localhost:8000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -d '{
    "title": "Buy groceries",
    "description": "Milk, eggs, bread, and vegetables"
  }'
```

---

### List Tasks

Retrieve all tasks for the authenticated user with optional filtering and sorting.

**Endpoint:** `GET /tasks`

**Authentication:** Required

**Query Parameters:**
- `status` (optional): Filter by status
  - Values: `all` (default), `pending`, `completed`
- `sort` (optional): Sort order
  - Values: `created-desc` (default), `created-asc`
- `limit` (optional): Number of tasks per page (default: 100, max: 1000)
- `offset` (optional): Pagination offset (default: 0)

**Success Response (200 OK):**
```json
{
  "data": {
    "tasks": [
      {
        "id": "650e8400-e29b-41d4-a716-446655440000",
        "user_id": "550e8400-e29b-41d4-a716-446655440000",
        "title": "Buy groceries",
        "description": "Milk, eggs, bread, and vegetables",
        "status": "pending",
        "created_at": "2025-12-28T14:30:00Z",
        "updated_at": "2025-12-28T14:30:00Z",
        "completed_at": null
      },
      {
        "id": "750e8400-e29b-41d4-a716-446655440000",
        "user_id": "550e8400-e29b-41d4-a716-446655440000",
        "title": "Complete project",
        "description": "Finish todo app Phase 2",
        "status": "completed",
        "created_at": "2025-12-27T10:00:00Z",
        "updated_at": "2025-12-28T09:00:00Z",
        "completed_at": "2025-12-28T09:00:00Z"
      }
    ],
    "total": 15,
    "pending": 8,
    "completed": 7,
    "limit": 100,
    "offset": 0
  }
}
```

**Empty State (200 OK):**
```json
{
  "data": {
    "tasks": [],
    "total": 0,
    "pending": 0,
    "completed": 0,
    "limit": 100,
    "offset": 0
  }
}
```

**Error Responses:**

**400 Bad Request** - Invalid query parameter
```json
{
  "error": "Invalid status value. Must be: all, pending, or completed",
  "code": "VALIDATION_ERROR"
}
```

**Example curl:**
```bash
# Get all pending tasks
curl -X GET "http://localhost:8000/api/v1/tasks?status=pending&sort=created-desc" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

---

### Get Task by ID

Retrieve a specific task by ID.

**Endpoint:** `GET /tasks/{task_id}`

**Authentication:** Required

**Path Parameters:**
- `task_id`: UUID of the task

**Success Response (200 OK):**
```json
{
  "data": {
    "id": "650e8400-e29b-41d4-a716-446655440000",
    "user_id": "550e8400-e29b-41d4-a716-446655440000",
    "title": "Buy groceries",
    "description": "Milk, eggs, bread, and vegetables",
    "status": "pending",
    "created_at": "2025-12-28T14:30:00Z",
    "updated_at": "2025-12-28T14:30:00Z",
    "completed_at": null
  }
}
```

**Error Responses:**

**404 Not Found** - Task doesn't exist or doesn't belong to user
```json
{
  "error": "Task not found",
  "code": "TASK_NOT_FOUND"
}
```

**Example curl:**
```bash
curl -X GET http://localhost:8000/api/v1/tasks/650e8400-e29b-41d4-a716-446655440000 \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

---

### Update Task

Update task title and/or description.

**Endpoint:** `PATCH /tasks/{task_id}`

**Authentication:** Required

**Path Parameters:**
- `task_id`: UUID of the task

**Request Body:**
```json
{
  "title": "Weekly grocery shopping",
  "description": "Updated shopping list with more items"
}
```

**Validation:**
- `title` (optional): 1-100 characters if provided
- `description` (optional): max 500 characters if provided
- At least one field must be provided

**Success Response (200 OK):**
```json
{
  "data": {
    "id": "650e8400-e29b-41d4-a716-446655440000",
    "user_id": "550e8400-e29b-41d4-a716-446655440000",
    "title": "Weekly grocery shopping",
    "description": "Updated shopping list with more items",
    "status": "pending",
    "created_at": "2025-12-28T14:30:00Z",
    "updated_at": "2025-12-28T15:45:00Z",
    "completed_at": null
  },
  "message": "Task updated successfully"
}
```

**Error Responses:**

**400 Bad Request** - No fields provided
```json
{
  "error": "No fields provided for update",
  "code": "VALIDATION_ERROR"
}
```

**400 Bad Request** - Validation error
```json
{
  "error": "Title must be between 1 and 100 characters",
  "code": "VALIDATION_ERROR"
}
```

**404 Not Found** - Task not found
```json
{
  "error": "Task not found",
  "code": "TASK_NOT_FOUND"
}
```

**Example curl:**
```bash
curl -X PATCH http://localhost:8000/api/v1/tasks/650e8400-e29b-41d4-a716-446655440000 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -d '{
    "title": "Weekly grocery shopping"
  }'
```

---

### Complete/Uncomplete Task

Toggle task completion status.

**Endpoint:** `PATCH /tasks/{task_id}/complete`

**Authentication:** Required

**Path Parameters:**
- `task_id`: UUID of the task

**Request Body:**
```json
{
  "completed": true
}
```

**Validation:**
- `completed`: Boolean, required
  - `true`: Mark as completed
  - `false`: Mark as pending

**Success Response (200 OK) - Completing:**
```json
{
  "data": {
    "id": "650e8400-e29b-41d4-a716-446655440000",
    "user_id": "550e8400-e29b-41d4-a716-446655440000",
    "title": "Buy groceries",
    "description": "Milk, eggs, bread, and vegetables",
    "status": "completed",
    "created_at": "2025-12-28T14:30:00Z",
    "updated_at": "2025-12-28T18:00:00Z",
    "completed_at": "2025-12-28T18:00:00Z"
  },
  "message": "Task marked as completed"
}
```

**Success Response (200 OK) - Uncompleting:**
```json
{
  "data": {
    "id": "650e8400-e29b-41d4-a716-446655440000",
    "user_id": "550e8400-e29b-41d4-a716-446655440000",
    "title": "Buy groceries",
    "description": "Milk, eggs, bread, and vegetables",
    "status": "pending",
    "created_at": "2025-12-28T14:30:00Z",
    "updated_at": "2025-12-28T18:05:00Z",
    "completed_at": null
  },
  "message": "Task marked as pending"
}
```

**Error Responses:**

**404 Not Found** - Task not found
```json
{
  "error": "Task not found",
  "code": "TASK_NOT_FOUND"
}
```

**Example curl:**
```bash
# Complete task
curl -X PATCH http://localhost:8000/api/v1/tasks/650e8400-e29b-41d4-a716-446655440000/complete \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -d '{"completed": true}'

# Uncomplete task
curl -X PATCH http://localhost:8000/api/v1/tasks/650e8400-e29b-41d4-a716-446655440000/complete \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -d '{"completed": false}'
```

---

### Delete Task

Permanently delete a task.

**Endpoint:** `DELETE /tasks/{task_id}`

**Authentication:** Required

**Path Parameters:**
- `task_id`: UUID of the task

**Success Response (200 OK):**
```json
{
  "data": {
    "id": "650e8400-e29b-41d4-a716-446655440000",
    "title": "Buy groceries"
  },
  "message": "Task deleted successfully"
}
```

**Alternative Success Response (204 No Content):**
No response body (preferred for REST)

**Error Responses:**

**404 Not Found** - Task not found
```json
{
  "error": "Task not found",
  "code": "TASK_NOT_FOUND"
}
```

**Example curl:**
```bash
curl -X DELETE http://localhost:8000/api/v1/tasks/650e8400-e29b-41d4-a716-446655440000 \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

---

## Rate Limiting

All endpoints are rate-limited to prevent abuse.

**Limits:**
- Authenticated users: 100 requests per minute
- Unauthenticated endpoints: 20 requests per minute

**Rate Limit Headers:**
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1735574460
```

**Rate Limit Exceeded (429 Too Many Requests):**
```json
{
  "error": "Rate limit exceeded. Please try again later.",
  "code": "RATE_LIMIT_EXCEEDED",
  "retry_after": 30
}
```

## CORS Configuration

**Allowed Origins:**
- Development: `http://localhost:3000`
- Production: `https://yourdomain.com`

**Allowed Methods:**
- GET, POST, PATCH, DELETE, OPTIONS

**Allowed Headers:**
- Content-Type, Authorization

**Exposed Headers:**
- X-RateLimit-Limit, X-RateLimit-Remaining, X-RateLimit-Reset

## Security Headers

All responses include security headers:

```
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
X-XSS-Protection: 1; mode=block
Strict-Transport-Security: max-age=31536000; includeSubDomains
```

## Error Codes Reference

| Code | Description | HTTP Status |
|------|-------------|-------------|
| VALIDATION_ERROR | Input validation failed | 400 |
| UNAUTHORIZED | Authentication required | 401 |
| INVALID_CREDENTIALS | Wrong email/password | 401 |
| TOKEN_EXPIRED | JWT token expired | 401 |
| EMAIL_EXISTS | Email already registered | 409 |
| TASK_NOT_FOUND | Task doesn't exist or no access | 404 |
| RATE_LIMIT_EXCEEDED | Too many requests | 429 |
| INTERNAL_ERROR | Server error | 500 |

## Implementation Notes

### Backend (FastAPI)

```python
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer
from sqlmodel import Session

app = FastAPI()
security = HTTPBearer()

@app.post("/api/v1/tasks")
async def create_task(
    task: TaskCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Implementation
    pass
```

### Frontend (Next.js)

```typescript
// API client
const createTask = async (data: TaskCreate) => {
  const response = await fetch('/api/v1/tasks', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`
    },
    body: JSON.stringify(data)
  });

  if (!response.ok) {
    throw new Error('Failed to create task');
  }

  return response.json();
};
```

## Testing

### Example Test Cases

```python
def test_create_task_success():
    response = client.post(
        "/api/v1/tasks",
        json={"title": "Test task"},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 201
    assert response.json()["data"]["title"] == "Test task"

def test_create_task_unauthorized():
    response = client.post(
        "/api/v1/tasks",
        json={"title": "Test task"}
    )
    assert response.status_code == 401
```

## References

- Feature Specification: `@specs/features/task-crud.md`
- Database Schema: `@specs/database/schema.md`
- UI Components: `@specs/ui/components.md`
