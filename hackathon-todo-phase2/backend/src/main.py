"""
FastAPI application entry point.

Main application with CORS configuration and router mounting.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.api.routers import auth, tasks
from src.core.config import settings

app = FastAPI(
    title="Todo Web Application API",
    description="""
## Todo App REST API

A production-ready RESTful API for todo task management with JWT authentication.

### Features

* **User Authentication**: Secure JWT-based registration and login
* **Task Management**: Full CRUD operations for todo tasks
* **Data Isolation**: Complete separation of user data
* **Input Validation**: Pydantic schemas validate all requests
* **API Documentation**: Interactive Swagger UI and ReDoc
* **Test Coverage**: 87.21% backend test coverage

### Authentication

Protected endpoints require a JWT token in the Authorization header:

```
Authorization: Bearer <your_jwt_token>
```

Get a token by registering or logging in via the `/auth/register` or `/auth/login` endpoints.

### Rate Limiting

* Authentication endpoints: 5 requests/minute
* Task endpoints: No limit (authenticated users only)

### Error Responses

The API uses standard HTTP status codes:

* `200 OK` - Request succeeded
* `201 Created` - Resource created successfully
* `400 Bad Request` - Invalid request data
* `401 Unauthorized` - Missing or invalid authentication
* `404 Not Found` - Resource not found
* `409 Conflict` - Resource already exists (e.g., duplicate email)
* `422 Unprocessable Entity` - Validation error
* `500 Internal Server Error` - Server error

### Contact & Support

* **GitHub**: [Repository Link]
* **Documentation**: See /docs for interactive API documentation
* **Health Check**: GET /health
""",
    version="1.0.0",
    terms_of_service="https://github.com/your-repo/terms",
    contact={
        "name": "API Support",
        "url": "https://github.com/your-repo",
        "email": "support@example.com"
    },
    license_info={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT"
    },
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_tags=[
        {
            "name": "Authentication",
            "description": "User registration, login, and authentication management. "
                         "All authenticated endpoints require a JWT token obtained from login."
        },
        {
            "name": "Tasks",
            "description": "Task CRUD operations. All task endpoints require authentication. "
                         "Users can only access and manage their own tasks (data isolation enforced)."
        }
    ]
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Mount routers
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(tasks.router, prefix="/tasks", tags=["Tasks"])


@app.get("/", tags=["Root"])
async def root():
    """
    Root endpoint - API information.

    Returns basic API information and links to documentation.

    Returns:
        dict: API metadata including version, documentation links, and available endpoints
    """
    return {
        "message": "Todo Web Application API",
        "version": "1.0.0",
        "status": "healthy",
        "documentation": {
            "swagger_ui": "/docs",
            "redoc": "/redoc",
            "openapi_json": "/openapi.json"
        },
        "endpoints": {
            "authentication": "/auth",
            "tasks": "/tasks",
            "health": "/health"
        },
        "features": [
            "JWT Authentication",
            "Task CRUD Operations",
            "User Data Isolation",
            "Input Validation",
            "87% Test Coverage"
        ]
    }


@app.get("/health", tags=["Root"])
async def health():
    """
    Health check endpoint.

    Use this endpoint to verify the API is running and accessible.
    Useful for monitoring, load balancers, and deployment health checks.

    Returns:
        dict: Status information
    """
    return {
        "status": "healthy",
        "service": "todo-api",
        "version": "1.0.0"
    }
