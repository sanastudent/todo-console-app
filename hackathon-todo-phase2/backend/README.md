# Todo Backend API

FastAPI-based REST API for the Todo Web Application with JWT authentication, PostgreSQL database, and comprehensive testing.

## Features

- **RESTful API**: FastAPI with automatic OpenAPI/Swagger documentation
- **Authentication**: JWT tokens with bcrypt password hashing
- **Database**: PostgreSQL with SQLModel ORM
- **Validation**: Pydantic v2 schemas
- **Testing**: 87.21% test coverage with pytest
- **Security**: Bandit scanned, 0 high/medium vulnerabilities
- **Production Ready**: Railway/Render compatible with health checks

## Tech Stack

- **Framework**: FastAPI 0.109+
- **Python**: 3.11+
- **Database**: PostgreSQL 14+ (SQLModel ORM)
- **Authentication**: JWT (python-jose) + bcrypt (passlib)
- **Validation**: Pydantic v2
- **Migrations**: Alembic
- **Testing**: pytest, pytest-asyncio, httpx
- **Linting**: ruff, mypy, black
- **Security**: bandit

## Quick Start

### Prerequisites

- Python 3.11 or higher
- PostgreSQL 14+ (or Docker)
- pip (Python package manager)

### Installation

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Configuration

```bash
# Copy environment template
cp .env.example .env

# Edit .env with your settings:
# - DATABASE_URL: PostgreSQL connection string
# - SECRET_KEY: Generate with: openssl rand -hex 32
# - CORS_ORIGINS: Allowed frontend URLs
```

See `.env.example` for detailed documentation of all environment variables.

### Database Setup

```bash
# Run migrations to create database schema
alembic upgrade head

# Create a new migration (after model changes)
alembic revision --autogenerate -m "Description of changes"
```

### Running the Server

```bash
# Development server with auto-reload
uvicorn src.main:app --reload --port 8000

# Production server
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

Access points:
- **API**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## Project Structure

```
backend/
├── src/
│   ├── api/
│   │   ├── dependencies.py      # JWT authentication dependency
│   │   └── routers/
│   │       ├── auth.py          # Authentication endpoints
│   │       └── tasks.py         # Task CRUD endpoints
│   ├── core/
│   │   ├── config.py            # Application configuration
│   │   ├── database.py          # Database connection
│   │   └── security.py          # JWT and password utilities
│   ├── models/
│   │   ├── user.py              # User SQLModel
│   │   └── task.py              # Task SQLModel
│   ├── schemas/
│   │   ├── auth.py              # Auth request/response schemas
│   │   ├── task.py              # Task request/response schemas
│   │   └── user.py              # User response schemas
│   ├── services/
│   │   ├── auth_service.py      # Authentication business logic
│   │   └── task_service.py      # Task business logic
│   └── main.py                  # FastAPI application entry point
├── tests/
│   ├── conftest.py              # pytest configuration and fixtures
│   ├── unit/                    # Unit tests
│   │   ├── test_user_model.py
│   │   ├── test_task_model.py
│   │   └── test_security.py
│   └── integration/             # Integration tests
│       ├── test_auth_endpoints.py
│       └── test_task_endpoints.py
├── alembic/                     # Database migrations
│   ├── versions/                # Migration scripts
│   └── env.py                   # Alembic configuration
├── .env.example                 # Environment variables template
├── requirements.txt             # Python dependencies
├── requirements-dev.txt         # Development dependencies
├── pytest.ini                   # pytest configuration
├── pyproject.toml              # Python project configuration
└── README.md                    # This file
```

## API Endpoints

### Authentication (`/auth`)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/auth/register` | Register new user | No |
| POST | `/auth/login` | Login and get JWT token | No |
| GET | `/auth/me` | Get current user info | Yes |

### Tasks (`/tasks`)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/tasks` | Create new task | Yes |
| GET | `/tasks` | List user's tasks | Yes |
| GET | `/tasks/{id}` | Get specific task | Yes |
| PATCH | `/tasks/{id}` | Update task | Yes |
| PATCH | `/tasks/{id}/complete` | Toggle task completion | Yes |
| DELETE | `/tasks/{id}` | Delete task | Yes |

### Query Parameters

**GET /tasks**:
- `status` (optional): Filter by status (`all`, `pending`, `completed`)

See http://localhost:8000/docs for full API documentation with request/response examples.

## Authentication Flow

1. **Register**: `POST /auth/register` with email, password, name
2. **Login**: `POST /auth/login` returns JWT token + user info
3. **Authenticate**: Include token in `Authorization: Bearer <token>` header
4. **Access Protected Routes**: Token validated, user ID extracted from JWT

### Example: Making Authenticated Request

```python
import requests

# Login
response = requests.post(
    "http://localhost:8000/auth/login",
    json={"email": "user@example.com", "password": "password123"}
)
token = response.json()["access_token"]

# Create task
requests.post(
    "http://localhost:8000/tasks",
    json={"title": "Buy groceries", "description": "Milk and eggs"},
    headers={"Authorization": f"Bearer {token}"}
)
```

## Testing

### Run All Tests

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=src --cov-report=html --cov-report=term

# Open HTML coverage report
open htmlcov/index.html  # On Mac
start htmlcov/index.html  # On Windows
```

### Run Specific Test Suites

```bash
# Unit tests only
pytest tests/unit/

# Integration tests only
pytest tests/integration/

# Specific test file
pytest tests/integration/test_auth_endpoints.py

# Specific test function
pytest tests/integration/test_auth_endpoints.py::test_register_success
```

### Test Coverage

Current coverage: **87.21%** (exceeds 80% target)

| Module | Coverage |
|--------|----------|
| api/dependencies.py | 90.91% |
| api/routers/auth.py | 100.00% |
| api/routers/tasks.py | 94.12% |
| core/config.py | 100.00% |
| services/auth_service.py | 96.72% |
| services/task_service.py | 91.55% |

## Code Quality

### Linting

```bash
# Run ruff linter
ruff check .

# Auto-fix issues
ruff check . --fix

# Type checking with mypy
mypy src
```

### Formatting

```bash
# Format code with black
black .

# Check formatting without changes
black . --check
```

### Security Scanning

```bash
# Run bandit security scan
bandit -r src

# Current status: 0 high/medium vulnerabilities
```

## Database Migrations

### Create Migration

```bash
# Auto-generate migration from model changes
alembic revision --autogenerate -m "Add new field to user model"

# Create empty migration
alembic revision -m "Custom migration"
```

### Apply Migrations

```bash
# Apply all pending migrations
alembic upgrade head

# Apply specific number of migrations
alembic upgrade +1

# Apply to specific revision
alembic upgrade <revision_id>
```

### Rollback Migrations

```bash
# Rollback one migration
alembic downgrade -1

# Rollback to specific revision
alembic downgrade <revision_id>

# Rollback all migrations
alembic downgrade base
```

### View Migration History

```bash
# Show current revision
alembic current

# Show migration history
alembic history

# Show pending migrations
alembic history --verbose
```

## Deployment

### Environment Variables (Production)

```bash
DATABASE_URL=postgresql+asyncpg://user:pass@host:5432/db  # Neon connection string
SECRET_KEY=<64-character-hex-string>  # openssl rand -hex 32
CORS_ORIGINS=https://your-frontend.vercel.app
ENVIRONMENT=production
BCRYPT_ROUNDS=12
DB_POOL_SIZE=20
DB_MAX_OVERFLOW=10
```

### Railway Deployment

```bash
# Railway automatically detects Python and runs:
uvicorn src.main:app --host 0.0.0.0 --port $PORT

# Or use the Procfile for custom command
```

Configuration files:
- `railway.json` - Railway-specific config
- `Procfile` - Process command
- `requirements.txt` - Dependencies

### Health Check

```bash
# Check application health
curl http://localhost:8000/health

# Response:
# {"status": "healthy"}
```

## Development Tips

### Database Connection Issues

```bash
# Check PostgreSQL is running
docker ps  # If using Docker

# Test connection
psql $DATABASE_URL

# Reset test database
pytest --create-db
```

### Debug Mode

```python
# In src/main.py, enable debug:
app = FastAPI(debug=True)

# Or run with debug logging:
uvicorn src.main:app --reload --log-level debug
```

### Interactive Python Shell

```python
# Start Python shell with imports
python

from src.models.user import User
from src.models.task import Task
from src.core.database import get_session

# Or use iPython for better experience
ipython
```

## Troubleshooting

### Common Issues

**Database connection errors**:
```bash
# Check DATABASE_URL is correct
echo $DATABASE_URL

# Verify PostgreSQL is running
pg_isready -h localhost -p 5432
```

**Import errors**:
```bash
# Ensure virtual environment is activated
which python  # Should point to venv

# Reinstall dependencies
pip install -r requirements.txt
```

**Migration conflicts**:
```bash
# Reset migrations (DANGER: loses data!)
alembic downgrade base
alembic upgrade head
```

**Test failures**:
```bash
# Run tests with verbose output
pytest -vv

# Run specific failing test
pytest tests/path/to/test.py::test_name -vv
```

## Contributing

1. Write tests first (TDD)
2. Implement feature to pass tests
3. Run linters and formatters
4. Ensure coverage >= 80%
5. Update documentation
6. Submit PR

## Security

- **Password Storage**: bcrypt with 12 rounds
- **JWT Tokens**: HS256, 24-hour expiration
- **Data Isolation**: User ID from JWT enforces ownership
- **Input Validation**: Pydantic schemas validate all inputs
- **SQL Injection**: SQLModel ORM prevents injection
- **Rate Limiting**: 5 req/min on authentication endpoints
- **Security Scans**: Bandit passes with 0 high/medium issues

## Performance

- **Database**: Connection pooling (20 connections)
- **Async**: Full async/await support with asyncpg
- **Response Time**: p95 < 500ms for auth, < 200ms for CRUD
- **Indexed Queries**: Foreign keys and email lookups indexed

## License

[Your License Here]

## Support

- **API Documentation**: http://localhost:8000/docs
- **Issues**: Create GitHub issue
- **Specifications**: See `specs/` directory in project root
