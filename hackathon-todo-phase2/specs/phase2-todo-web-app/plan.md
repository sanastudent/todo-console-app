# Implementation Plan: Phase 2 Todo Web Application

**Branch**: `feature/phase2-web-app` | **Date**: 2025-12-28 | **Spec**: `@specs/overview.md`
**Input**: Complete full-stack web application with authentication and task management

## Summary

Implement a full-stack todo web application transitioning from Phase 1 console app to a modern web platform with user authentication, RESTful API, database persistence, and responsive UI. This is a complete rebuild using Next.js frontend, FastAPI backend, and Neon PostgreSQL database, following 100% Claude Code spec-driven development methodology.

**Primary Requirements:**
- User authentication with JWT tokens (register, login, protected routes)
- Task CRUD operations (create, read, update, delete, complete/uncomplete)
- Database persistence with Neon PostgreSQL
- Responsive web interface (mobile, tablet, desktop)
- RESTful API with 6 endpoints
- Complete data isolation between users

**Technical Approach:**
- Frontend: Next.js 16+ App Router with TypeScript and Tailwind CSS
- Backend: FastAPI with SQLModel ORM and Pydantic validation
- Database: Neon Serverless PostgreSQL with Alembic migrations
- Authentication: JWT tokens with bcrypt password hashing
- Testing: Vitest (frontend), pytest (backend), Playwright (E2E)
- Development: Docker Compose for local orchestration

## Technical Context

**Language/Version**:
- Frontend: TypeScript 5.0+ (strict mode)
- Backend: Python 3.13+
- Node.js: 20+ LTS

**Primary Dependencies**:
- Frontend: Next.js 16+, React 19+, Tailwind CSS 4.0+, Better Auth
- Backend: FastAPI 0.100+, SQLModel, Pydantic v2, python-jose, bcrypt, asyncpg
- Database: Neon PostgreSQL 16+, Alembic
- Testing: Vitest, React Testing Library, Playwright, pytest, pytest-asyncio, httpx

**Storage**:
- Primary: Neon Serverless PostgreSQL (cloud-hosted)
- Session: JWT tokens (client-side localStorage/cookies)
- Development: Local PostgreSQL via Docker Compose

**Testing**:
- Frontend: Vitest (unit) + React Testing Library (component) + Playwright (E2E)
- Backend: pytest (unit) + pytest-asyncio (async) + httpx (API integration)
- Coverage: 80% backend, 70% frontend (enforced)

**Target Platform**:
- Browser: Modern browsers (Chrome, Firefox, Safari, Edge - last 2 versions)
- Mobile: Responsive web (iOS Safari, Android Chrome)
- Server: Linux (production), Windows/macOS/Linux (development)

**Project Type**: Full-stack web application (frontend + backend + database)

**Performance Goals**:
- API response time: p95 < 200ms for CRUD, < 500ms for auth
- Frontend FCP: < 1.5s, TTI: < 3s
- Database queries: < 100ms for indexed lookups
- Concurrent users: 100+ without degradation
- Bundle size: < 200KB gzipped initial load

**Constraints**:
- Zero manual coding (100% Claude Code generated)
- TDD mandatory (tests before implementation)
- Type safety: TypeScript strict, mypy strict
- Security: JWT auth, bcrypt hashing, input validation, SQL injection prevention
- Accessibility: WCAG 2.1 AA compliance
- No third-party state management libraries (React hooks + Context only)

**Scale/Scope**:
- Users: Hundreds to thousands (Phase 2 target)
- Tasks per user: 100s (no pagination initially)
- API endpoints: 6 total (2 auth + 4 task CRUD)
- Database tables: 2 (users, tasks)
- Frontend components: ~15-20
- Backend modules: ~10-12
- Estimated LOC: 3,000-5,000 total

## Constitution Check

*GATE: Must pass before implementation. Constitution v1.0.0 compliance.*

### ✅ Passing Checks

- **Claude-First Development**: All code will be generated via Claude Code (no manual coding)
- **Spec-Driven Architecture**: Complete specifications exist in `specs/` directory
- **Test-Driven Development**: TDD workflow mandatory (Red-Green-Refactor)
- **Full-Stack Type Safety**: TypeScript strict + Python type hints enforced
- **Security-First Design**: JWT auth, bcrypt, input validation, XSS/SQL injection prevention
- **Database as Single Source of Truth**: Neon PostgreSQL with SQLModel ORM
- **API Contract Compliance**: 6 endpoints specified in `specs/api/rest-endpoints.md`
- **Responsive Design Standards**: Mobile-first Tailwind CSS, WCAG 2.1 AA

### ⚠️ Items Requiring Justification

None - all aspects comply with constitution requirements.

### 📋 Out of Scope (Constitution-Compliant)

The following are explicitly excluded per Constitution Phase 2 scope:
- AI Chatbot features (Phase 3)
- Kubernetes deployment (Phase 4)
- Real-time collaboration/WebSockets
- Task sharing between users
- OAuth providers
- Pagination (may add if needed)

## Project Structure

### Documentation (Phase 2)

```text
hackathon-todo-phase2/
├── specs/
│   ├── overview.md                          # Project overview and architecture
│   ├── phase2-todo-web-app/
│   │   ├── plan.md                          # This file (architectural plan)
│   │   ├── tasks.md                         # Task breakdown (created by /sp.tasks)
│   │   └── adrs/                            # Architectural Decision Records
│   │       ├── 001-monorepo-structure.md
│   │       ├── 002-authentication-approach.md
│   │       ├── 003-database-choice.md
│   │       └── 004-frontend-framework.md
│   ├── features/
│   │   ├── authentication.md                # Auth feature spec (complete)
│   │   ├── task-crud.md                     # Task CRUD spec (complete)
│   │   └── task-crud-detailed.md            # Detailed CRUD spec
│   ├── api/
│   │   └── rest-endpoints.md                # Complete API specification
│   └── database/
│       └── schema.md                        # Database schema specification
├── .specify/
│   ├── memory/
│   │   └── constitution.md                  # Project constitution v1.0.0
│   └── templates/                           # Spec-Kit Plus templates
└── history/
    ├── prompts/                             # Prompt History Records (PHRs)
    └── adr/                                 # Archived ADRs
```

### Source Code (Repository Root)

```text
hackathon-todo-phase2/
├── backend/                                 # FastAPI backend
│   ├── src/
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   ├── dependencies.py              # Dependency injection (DB, auth)
│   │   │   └── v1/
│   │   │       ├── __init__.py
│   │   │       ├── auth.py                  # Auth endpoints (register, login, me)
│   │   │       └── tasks.py                 # Task CRUD endpoints
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   ├── config.py                    # Settings, env vars
│   │   │   ├── security.py                  # JWT, password hashing
│   │   │   └── database.py                  # Database connection, engine
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── user.py                      # User SQLModel
│   │   │   └── task.py                      # Task SQLModel
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   ├── user.py                      # User Pydantic schemas (request/response)
│   │   │   ├── task.py                      # Task Pydantic schemas
│   │   │   └── common.py                    # Shared schemas (errors, pagination)
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── auth_service.py              # Auth business logic
│   │   │   └── task_service.py              # Task business logic
│   │   ├── middleware/
│   │   │   ├── __init__.py
│   │   │   ├── auth.py                      # JWT validation middleware
│   │   │   └── rate_limit.py                # Rate limiting
│   │   └── main.py                          # FastAPI app entry point
│   ├── tests/
│   │   ├── conftest.py                      # Pytest fixtures
│   │   ├── unit/
│   │   │   ├── test_auth_service.py
│   │   │   ├── test_task_service.py
│   │   │   └── test_security.py
│   │   ├── integration/
│   │   │   ├── test_auth_endpoints.py
│   │   │   ├── test_task_endpoints.py
│   │   │   └── test_database.py
│   │   └── factories/
│   │       ├── user_factory.py              # User test data factory
│   │       └── task_factory.py              # Task test data factory
│   ├── alembic/
│   │   ├── versions/
│   │   │   └── 001_initial_schema.py
│   │   ├── env.py
│   │   └── alembic.ini
│   ├── requirements.txt                     # Python dependencies
│   ├── requirements-dev.txt                 # Dev dependencies (pytest, etc.)
│   ├── pyproject.toml                       # Python project config (ruff, mypy)
│   ├── .env.example                         # Example environment variables
│   └── README.md                            # Backend setup instructions
│
├── frontend/                                # Next.js frontend
│   ├── src/
│   │   ├── app/
│   │   │   ├── (auth)/
│   │   │   │   ├── login/
│   │   │   │   │   └── page.tsx             # Login page
│   │   │   │   └── register/
│   │   │   │       └── page.tsx             # Registration page
│   │   │   ├── (dashboard)/
│   │   │   │   ├── layout.tsx               # Protected layout
│   │   │   │   └── page.tsx                 # Dashboard (task list)
│   │   │   ├── api/                         # Better Auth API routes
│   │   │   │   └── auth/
│   │   │   │       └── [...all]/route.ts
│   │   │   ├── layout.tsx                   # Root layout
│   │   │   ├── page.tsx                     # Landing page
│   │   │   └── globals.css                  # Tailwind imports
│   │   ├── components/
│   │   │   ├── auth/
│   │   │   │   ├── LoginForm.tsx            # Login form component
│   │   │   │   ├── RegisterForm.tsx         # Registration form
│   │   │   │   └── ProtectedRoute.tsx       # Route guard component
│   │   │   ├── tasks/
│   │   │   │   ├── TaskList.tsx             # Task list container
│   │   │   │   ├── TaskItem.tsx             # Individual task component
│   │   │   │   ├── TaskForm.tsx             # Create/edit task form
│   │   │   │   ├── TaskFilters.tsx          # Filter by status
│   │   │   │   └── EmptyState.tsx           # No tasks message
│   │   │   ├── ui/
│   │   │   │   ├── Button.tsx               # Button component
│   │   │   │   ├── Input.tsx                # Input component
│   │   │   │   ├── Card.tsx                 # Card component
│   │   │   │   ├── Modal.tsx                # Modal dialog
│   │   │   │   └── Loading.tsx              # Loading spinner
│   │   │   └── layout/
│   │   │       ├── Header.tsx               # App header with nav
│   │   │       └── Footer.tsx               # App footer
│   │   ├── lib/
│   │   │   ├── auth/
│   │   │   │   ├── AuthContext.tsx          # Auth context provider
│   │   │   │   ├── useAuth.ts               # Auth hook
│   │   │   │   └── better-auth.ts           # Better Auth config
│   │   │   ├── api/
│   │   │   │   ├── client.ts                # API client (fetch wrapper)
│   │   │   │   ├── tasks.ts                 # Task API methods
│   │   │   │   └── auth.ts                  # Auth API methods
│   │   │   └── utils/
│   │   │       ├── validation.ts            # Zod schemas for validation
│   │   │       └── formatters.ts            # Date, time formatters
│   │   └── types/
│   │       ├── user.ts                      # User type definitions
│   │       ├── task.ts                      # Task type definitions
│   │       └── api.ts                       # API response types
│   ├── tests/
│   │   ├── unit/
│   │   │   ├── api-client.test.ts
│   │   │   └── validation.test.ts
│   │   ├── components/
│   │   │   ├── TaskList.test.tsx
│   │   │   ├── TaskForm.test.tsx
│   │   │   └── LoginForm.test.tsx
│   │   └── e2e/
│   │       ├── auth-flow.spec.ts            # Playwright E2E auth
│   │       ├── task-crud.spec.ts            # Playwright E2E CRUD
│   │       └── user-isolation.spec.ts       # Data isolation test
│   ├── public/                              # Static assets
│   ├── package.json                         # NPM dependencies
│   ├── tsconfig.json                        # TypeScript config (strict)
│   ├── tailwind.config.ts                   # Tailwind CSS config
│   ├── next.config.js                       # Next.js config
│   ├── vitest.config.ts                     # Vitest config
│   ├── playwright.config.ts                 # Playwright config
│   ├── .env.local.example                   # Example environment variables
│   └── README.md                            # Frontend setup instructions
│
├── docker-compose.yml                       # Local development stack
├── .gitignore                               # Git ignore (includes .env)
├── .env.example                             # Example environment variables
└── README.md                                # Root project README
```

**Structure Decision**:

Selected **Option 2: Web Application (Frontend + Backend)** due to:
1. Clear separation of concerns between frontend and backend
2. Independent deployment potential (frontend to Vercel, backend to Railway)
3. Different technology stacks (TypeScript vs Python)
4. Different testing frameworks and tools
5. Allows independent scaling and development

The monorepo structure keeps both applications in sync while maintaining clear boundaries. Docker Compose orchestrates the full stack for local development.

## Architecture Design

### System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         Browser (Client)                        │
│  ┌────────────────────────────────────────────────────────┐    │
│  │           Next.js Frontend (TypeScript)                 │    │
│  │  - React Components (TaskList, TaskForm, etc.)          │    │
│  │  - Better Auth Integration                              │    │
│  │  - API Client (fetch wrapper)                           │    │
│  │  - State Management (Context API)                       │    │
│  └────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ HTTPS
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                   Vercel (Frontend Hosting)                     │
│  - Static Assets (CDN)                                          │
│  - Server-Side Rendering (SSR)                                  │
│  - API Routes (Better Auth)                                     │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ REST API (JSON)
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│              Railway/Render (Backend Hosting)                   │
│  ┌────────────────────────────────────────────────────────┐    │
│  │           FastAPI Backend (Python 3.13+)                │    │
│  │  ┌──────────────────────────────────────────────────┐  │    │
│  │  │            API Layer (v1)                        │  │    │
│  │  │  - Auth Endpoints (register, login, me)         │  │    │
│  │  │  - Task Endpoints (CRUD + complete)             │  │    │
│  │  │  - Middleware (JWT validation, rate limiting)   │  │    │
│  │  └──────────────────────────────────────────────────┘  │    │
│  │  ┌──────────────────────────────────────────────────┐  │    │
│  │  │          Business Logic Layer                    │  │    │
│  │  │  - AuthService (registration, login logic)      │  │    │
│  │  │  - TaskService (CRUD business logic)            │  │    │
│  │  │  - Security (JWT, bcrypt)                       │  │    │
│  │  └──────────────────────────────────────────────────┘  │    │
│  │  ┌──────────────────────────────────────────────────┐  │    │
│  │  │           Data Access Layer                      │  │    │
│  │  │  - SQLModel ORM                                  │  │    │
│  │  │  - User Model                                    │  │    │
│  │  │  - Task Model                                    │  │    │
│  │  └──────────────────────────────────────────────────┘  │    │
│  └────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ SQL (asyncpg)
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                 Neon Serverless PostgreSQL                      │
│  ┌────────────────────────────────────────────────────────┐    │
│  │  Tables:                                                │    │
│  │  - users (id, email, password_hash, name, timestamps)  │    │
│  │  - tasks (id, user_id, title, description, status,     │    │
│  │            timestamps, completed_at)                    │    │
│  │                                                         │    │
│  │  Indexes:                                               │    │
│  │  - users.email (unique)                                 │    │
│  │  - tasks.user_id + status (composite)                   │    │
│  │  - tasks.created_at (desc)                              │    │
│  │                                                         │    │
│  │  Constraints:                                           │    │
│  │  - Foreign key: tasks.user_id -> users.id (CASCADE)    │    │
│  │  - Check: title length, email format, etc.             │    │
│  └────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────┘
```

### Authentication Flow

```
User Registration:
1. User submits email, password, name via RegisterForm
2. Frontend validates (client-side: email format, password length)
3. POST /api/v1/auth/register to backend
4. Backend validates (server-side: uniqueness, format)
5. Backend hashes password with bcrypt (12 rounds)
6. Backend creates user record in database
7. Backend generates JWT token (24h expiry)
8. Backend returns { user, token }
9. Frontend stores token in localStorage/cookie
10. Frontend redirects to dashboard

User Login:
1. User submits email, password via LoginForm
2. Frontend validates (client-side: non-empty)
3. POST /api/v1/auth/login to backend
4. Backend queries user by email
5. Backend verifies password with bcrypt.verify()
6. Backend generates JWT token (24h expiry)
7. Backend returns { user, token, expires_at }
8. Frontend stores token
9. Frontend redirects to dashboard

Protected Route Access:
1. User navigates to /dashboard
2. ProtectedRoute component checks for token
3. If no token: redirect to /login
4. If token exists: validate with GET /api/v1/auth/me
5. If valid: render dashboard
6. If invalid/expired: clear token, redirect to /login
```

### API Request Flow (Example: Create Task)

```
1. User fills TaskForm with title + description
2. User clicks "Create Task"
3. Frontend validates (Zod schema: title 1-100 chars)
4. Frontend adds optimistic UI update (shows task immediately)
5. Frontend: POST /api/v1/tasks with Authorization: Bearer {token}
6. Backend middleware extracts JWT token
7. Backend middleware validates JWT signature & expiry
8. Backend middleware extracts user_id from token payload
9. Backend validates request body (Pydantic: TaskCreate schema)
10. Backend calls TaskService.create_task(db, task_data, user_id)
11. TaskService creates Task model instance with user_id
12. TaskService saves to database
13. Database enforces constraints (title not empty, FK valid)
14. Backend returns 201 Created with task data
15. Frontend updates UI with confirmed task (replaces optimistic)
16. On error: Frontend rolls back optimistic update, shows error
```

### Data Flow & State Management

```
Frontend State (React Context):
┌─────────────────────────────────────────┐
│          AuthContext                    │
│  - user: User | null                    │
│  - token: string | null                 │
│  - isAuthenticated: boolean             │
│  - login(email, password)               │
│  - register(email, password, name)      │
│  - logout()                             │
└─────────────────────────────────────────┘

Component State (useState):
┌─────────────────────────────────────────┐
│          TaskList Component             │
│  - tasks: Task[]                        │
│  - filter: 'all' | 'pending' | 'completed' │
│  - isLoading: boolean                   │
│  - error: string | null                 │
└─────────────────────────────────────────┘

Database State (Source of Truth):
┌─────────────────────────────────────────┐
│        Neon PostgreSQL                  │
│  - users table (persistent)             │
│  - tasks table (persistent)             │
│  - Foreign key relationships            │
│  - Constraints & indexes                │
└─────────────────────────────────────────┘
```

## Implementation Phases

### Phase 0: Project Setup & Infrastructure ✅ (Size: S)

**Goal**: Initialize project structure, configure tooling, set up development environment

**Tasks**:
1. Initialize Git repository with .gitignore
2. Create monorepo structure (backend/ and frontend/ directories)
3. Set up backend Python environment (venv, requirements.txt)
4. Set up frontend Next.js project (create-next-app)
5. Configure Docker Compose for local development
6. Set up Neon PostgreSQL database (cloud instance)
7. Configure environment variables (.env.example files)
8. Initialize testing frameworks (pytest, vitest, playwright)
9. Configure linters and formatters (ruff, eslint, prettier)
10. Create root README with setup instructions

**Deliverables**:
- ✅ Monorepo structure with backend/ and frontend/
- ✅ Docker Compose configuration
- Development database connection
- Testing framework configurations
- Linting and formatting tools configured

**Dependencies**: None (foundation phase)

**Acceptance Criteria**:
- `docker-compose up` starts all services
- Backend runs on http://localhost:8000
- Frontend runs on http://localhost:3000
- Database accessible from backend
- Linters pass on empty codebase
- Tests can be executed (even if none exist yet)

---

### Phase 1: Database Layer (Size: M)

**Goal**: Implement database schema, models, and migrations

**Tasks**:
1. Create SQLModel User model (id, email, password_hash, name, timestamps)
2. Create SQLModel Task model (id, user_id, title, description, status, timestamps)
3. Define Pydantic schemas (UserCreate, UserResponse, TaskCreate, TaskUpdate, TaskResponse)
4. Set up Alembic for migrations
5. Create initial migration (001_initial_schema.py)
6. Implement database connection and session management
7. Create database configuration (Settings with DATABASE_URL)
8. Add database indexes (user.email, task.user_id, task.created_at)
9. Add database constraints (FK, CHECK constraints)
10. Write model unit tests

**Deliverables**:
- User and Task SQLModel definitions
- Pydantic request/response schemas
- Alembic migration scripts
- Database connection configuration
- Model unit tests (80% coverage)

**Dependencies**: Phase 0 (project setup)

**Acceptance Criteria**:
- `alembic upgrade head` creates tables successfully
- User and Task models can be queried via SQLModel
- All constraints are enforced at database level
- Foreign key relationship works (cascade delete)
- Tests pass for model validation

**Test Cases**:
```python
# tests/unit/test_models.py
def test_user_model_creation()
def test_task_model_creation()
def test_user_email_unique_constraint()
def test_task_foreign_key_cascade()
def test_task_title_validation()
```

---

### Phase 2: Authentication Backend (Size: L)

**Goal**: Implement user registration, login, JWT authentication

**Tasks**:
1. Implement password hashing utilities (bcrypt, 12 rounds)
2. Implement JWT token generation and validation
3. Create AuthService (register_user, login_user, verify_token)
4. Implement auth middleware (get_current_user dependency)
5. Create POST /api/v1/auth/register endpoint
6. Create POST /api/v1/auth/login endpoint
7. Create GET /api/v1/auth/me endpoint
8. Add rate limiting to auth endpoints (slowapi)
9. Write auth service unit tests
10. Write auth endpoint integration tests

**Deliverables**:
- Security utilities (hashing, JWT)
- AuthService with business logic
- Auth middleware for protected routes
- 3 auth endpoints (register, login, me)
- Rate limiting configuration
- Comprehensive auth tests

**Dependencies**: Phase 1 (database models)

**Acceptance Criteria**:
- User can register with email/password
- User receives JWT token on successful registration
- User can login with correct credentials
- User receives 401 on invalid credentials
- JWT token is validated on protected endpoints
- Passwords are never stored in plain text
- Rate limiting prevents brute force attacks
- All tests pass (80%+ coverage)

**Test Cases**:
```python
# tests/integration/test_auth_endpoints.py
def test_register_success()
def test_register_duplicate_email()
def test_login_success()
def test_login_invalid_credentials()
def test_get_current_user_with_valid_token()
def test_get_current_user_with_invalid_token()
def test_rate_limiting_on_login()
```

---

### Phase 3: Task CRUD Backend (Size: L)

**Goal**: Implement task create, read, update, delete endpoints

**Tasks**:
1. Create TaskService (create_task, get_user_tasks, update_task, toggle_complete, delete_task)
2. Implement POST /api/v1/tasks (create task)
3. Implement GET /api/v1/tasks (list tasks with filtering)
4. Implement GET /api/v1/tasks/{id} (get single task)
5. Implement PATCH /api/v1/tasks/{id} (update task)
6. Implement PATCH /api/v1/tasks/{id}/complete (toggle completion)
7. Implement DELETE /api/v1/tasks/{id} (delete task)
8. Add user isolation (filter by user_id from JWT)
9. Write task service unit tests
10. Write task endpoint integration tests
11. Add OpenAPI/Swagger documentation

**Deliverables**:
- TaskService with all CRUD logic
- 6 task endpoints (create, list, get, update, complete, delete)
- User data isolation enforcement
- Auto-generated API documentation
- Comprehensive task tests

**Dependencies**: Phase 2 (authentication backend)

**Acceptance Criteria**:
- Authenticated user can create tasks
- User can only see their own tasks
- User can update task title/description
- User can mark tasks as complete/pending
- User can delete tasks
- Attempting to access another user's task returns 404
- All validation is enforced (title length, etc.)
- All tests pass (80%+ coverage)
- Swagger docs accessible at /docs

**Test Cases**:
```python
# tests/integration/test_task_endpoints.py
def test_create_task_authenticated()
def test_create_task_unauthenticated()
def test_list_tasks_filtered_by_user()
def test_update_task_own_task()
def test_update_task_another_user_task()
def test_complete_task()
def test_delete_task()
def test_user_isolation()
```

---

### Phase 4: Frontend Authentication (Size: L)

**Goal**: Implement login, registration, and auth context

**Tasks**:
1. Create AuthContext with user state and auth methods
2. Create useAuth hook
3. Implement API client utilities (fetch wrapper with JWT)
4. Create LoginForm component with validation
5. Create RegisterForm component with validation
6. Create login page (/login)
7. Create register page (/register)
8. Create ProtectedRoute component
9. Implement token storage (localStorage + cookie)
10. Add client-side validation (Zod schemas)
11. Write auth component tests
12. Write auth E2E tests (Playwright)

**Deliverables**:
- AuthContext and useAuth hook
- API client with JWT handling
- Login and Register forms
- Auth pages (login, register)
- Protected route guard
- Client-side validation
- Component and E2E tests

**Dependencies**: Phase 2 (auth backend), Phase 3 (for protected dashboard)

**Acceptance Criteria**:
- User can register via form
- User can login via form
- Token is stored after successful auth
- Protected routes redirect to login if unauthenticated
- Token is included in API requests
- Form validation provides helpful errors
- E2E test covers full auth flow
- Tests pass (70%+ coverage)

**Test Cases**:
```typescript
// tests/components/LoginForm.test.tsx
test('renders login form')
test('validates email format')
test('validates password length')
test('submits valid credentials')
test('displays error on invalid credentials')

// tests/e2e/auth-flow.spec.ts
test('complete registration and login flow')
test('protected route redirects unauthenticated user')
test('authenticated user accesses dashboard')
```

---

### Phase 5: Frontend Task Management (Size: XL)

**Goal**: Implement task list, creation, editing, completion, deletion

**Tasks**:
1. Create TaskList component (displays all tasks)
2. Create TaskItem component (individual task display)
3. Create TaskForm component (create/edit tasks)
4. Create TaskFilters component (filter by status)
5. Create EmptyState component
6. Implement task API client methods (CRUD)
7. Implement optimistic UI updates
8. Implement error handling and rollback
9. Create dashboard page (/dashboard)
10. Add task creation UI
11. Add inline editing UI
12. Add delete confirmation modal
13. Add loading states and spinners
14. Write task component tests
15. Write task CRUD E2E tests

**Deliverables**:
- Complete task UI components
- Task API client integration
- Dashboard page with all CRUD operations
- Optimistic updates with rollback
- Loading and error states
- Component and E2E tests

**Dependencies**: Phase 3 (task CRUD backend), Phase 4 (frontend auth)

**Acceptance Criteria**:
- User can create tasks via form
- Tasks appear in list immediately (optimistic)
- User can edit tasks inline
- User can mark tasks complete (checkbox)
- User can delete tasks with confirmation
- User can filter tasks by status
- Loading states shown during API calls
- Errors are displayed to user
- E2E test covers complete task lifecycle
- Tests pass (70%+ coverage)

**Test Cases**:
```typescript
// tests/components/TaskList.test.tsx
test('renders empty state when no tasks')
test('renders task list with tasks')
test('filters tasks by status')
test('optimistic update on create')
test('rollback on API error')

// tests/e2e/task-crud.spec.ts
test('create task flow')
test('edit task flow')
test('complete task flow')
test('delete task flow')
test('filter tasks by status')
```

---

### Phase 6: UI Polish & Responsive Design (Size: M)

**Goal**: Implement responsive design, accessibility, and UI polish

**Tasks**:
1. Implement Tailwind CSS mobile-first design
2. Add responsive breakpoints (mobile, tablet, desktop)
3. Create Header component with navigation
4. Create Footer component
5. Implement touch-friendly UI (44x44px tap targets)
6. Add ARIA labels for accessibility (WCAG 2.1 AA)
7. Add keyboard navigation support
8. Implement loading animations and transitions
9. Add success/error toast notifications
10. Optimize bundle size (code splitting)
11. Add favicon and meta tags
12. Test on multiple devices/browsers

**Deliverables**:
- Fully responsive design (mobile, tablet, desktop)
- WCAG 2.1 AA accessible UI
- Polished animations and transitions
- Optimized bundle size
- Cross-browser compatibility

**Dependencies**: Phase 5 (task management UI)

**Acceptance Criteria**:
- UI works on mobile (375px), tablet (768px), desktop (1024px+)
- All interactive elements are keyboard accessible
- ARIA labels present for screen readers
- Loading animations smooth (60fps)
- Bundle size < 200KB gzipped
- Works on Chrome, Firefox, Safari, Edge (last 2 versions)

---

### Phase 7: Testing & Quality Assurance (Size: L)

**Goal**: Achieve test coverage targets and fix all issues

**Tasks**:
1. Run full test suite (unit, integration, E2E)
2. Measure code coverage (backend: 80%, frontend: 70%)
3. Add missing tests to reach coverage targets
4. Run linters (ruff, eslint) and fix all warnings
5. Run type checkers (mypy, tsc) in strict mode
6. Fix all type errors
7. Run security scans (bandit, npm audit)
8. Fix security vulnerabilities
9. Perform manual QA testing
10. Fix bugs found during QA
11. Test user isolation thoroughly
12. Performance testing (load testing API)

**Deliverables**:
- 80%+ backend test coverage
- 70%+ frontend test coverage
- Zero linting warnings
- Zero type errors
- Zero high/critical security vulnerabilities
- All manual QA issues resolved

**Dependencies**: Phase 6 (UI complete)

**Acceptance Criteria**:
- `pytest --cov` shows 80%+ coverage
- `vitest --coverage` shows 70%+ coverage
- `ruff check` returns zero warnings
- `mypy .` returns zero errors
- `tsc --noEmit` returns zero errors
- `npm audit` shows zero high/critical vulnerabilities
- All E2E tests pass consistently
- Performance tests meet targets (p95 < 200ms API)

---

### Phase 8: Deployment & Documentation (Size: M)

**Goal**: Deploy to production and complete documentation

**Tasks**:
1. Set up Vercel project for frontend
2. Configure Vercel environment variables
3. Deploy frontend to Vercel
4. Set up Railway/Render project for backend
5. Configure Railway environment variables
6. Deploy backend to Railway
7. Connect Neon database to production backend
8. Run Alembic migrations on production database
9. Test production deployment end-to-end
10. Write comprehensive README (setup, architecture, deployment)
11. Generate API documentation (Swagger/OpenAPI)
12. Create user guide documentation
13. Document environment variables
14. Create deployment runbook

**Deliverables**:
- Frontend deployed to Vercel
- Backend deployed to Railway
- Production database on Neon
- Complete README documentation
- API documentation (Swagger)
- User guide
- Deployment runbook

**Dependencies**: Phase 7 (testing complete)

**Acceptance Criteria**:
- Application accessible at production URLs
- All features work in production
- Database migrations applied successfully
- Environment variables configured correctly
- README has clear setup instructions
- API docs accessible at /docs
- No secrets committed to repository

---

## Phase Dependencies Graph

```
Phase 0: Setup
    ↓
Phase 1: Database
    ↓
Phase 2: Auth Backend ──┐
    ↓                   │
Phase 3: Task Backend   │
    ↓                   ↓
    └──> Phase 4: Frontend Auth
              ↓
         Phase 5: Frontend Tasks
              ↓
         Phase 6: UI Polish
              ↓
         Phase 7: Testing & QA
              ↓
         Phase 8: Deployment
```

**Critical Path**: 0 → 1 → 2 → 4 → 5 → 6 → 7 → 8 (backend auth can run parallel with task backend up to a point)

**Estimated Timeline** (Claude Code generation):
- Phase 0: 1 hour
- Phase 1: 2 hours
- Phase 2: 3 hours
- Phase 3: 3 hours
- Phase 4: 3 hours
- Phase 5: 4 hours
- Phase 6: 2 hours
- Phase 7: 3 hours
- Phase 8: 2 hours
- **Total: ~23 hours of Claude Code development time**

## Technology Decisions & Rationale

### 1. Next.js 16+ with App Router

**Decision**: Use Next.js App Router instead of Pages Router

**Rationale**:
- Modern React Server Components architecture
- File-based routing with layouts
- Built-in API routes for Better Auth
- Better performance with automatic code splitting
- Server-side rendering for improved SEO
- Simplified data fetching patterns

**Alternatives Considered**:
- Create React App (CRA): Deprecated, no SSR
- Vite + React: No SSR, more configuration needed
- Next.js Pages Router: Older pattern, less optimized

**Trade-offs**:
- Learning curve for App Router (newer pattern)
- More opinionated structure
- Worth it for performance and DX improvements

---

### 2. FastAPI with SQLModel

**Decision**: Use FastAPI + SQLModel instead of Django/Flask

**Rationale**:
- Async/await support for better performance
- Automatic OpenAPI/Swagger documentation
- Pydantic v2 validation built-in
- SQLModel combines SQLAlchemy ORM + Pydantic schemas
- Type hints for IDE support and mypy validation
- Fast development with minimal boilerplate

**Alternatives Considered**:
- Django REST Framework: More batteries-included but slower, ORM separate from validation
- Flask: More manual setup, no automatic docs
- Express.js: Would require Node.js backend, less type safety

**Trade-offs**:
- Smaller ecosystem than Django
- Less built-in admin interface
- Worth it for performance and modern async patterns

---

### 3. Neon Serverless PostgreSQL

**Decision**: Use Neon instead of traditional PostgreSQL

**Rationale**:
- Serverless auto-scaling (no manual capacity planning)
- Built-in connection pooling
- Instant branching for dev/test databases
- Pay-per-use pricing (cost-effective for Phase 2)
- Easy integration with Railway/Vercel
- Full PostgreSQL compatibility (not a limited subset)

**Alternatives Considered**:
- AWS RDS: More expensive, manual scaling, overkill for Phase 2
- Supabase: Includes auth (but we're using Better Auth), more opinionated
- Self-hosted PostgreSQL: Requires DevOps overhead

**Trade-offs**:
- Vendor lock-in to Neon
- Less control over infrastructure
- Worth it for ease of use and auto-scaling

---

### 4. Better Auth instead of NextAuth

**Decision**: Use Better Auth for authentication

**Rationale**:
- Designed for App Router (modern Next.js)
- Simpler API and configuration
- Better TypeScript support
- Lightweight (smaller bundle)
- Full control over JWT token handling
- Works well with external APIs (our FastAPI backend)

**Alternatives Considered**:
- NextAuth.js: More mature but complex configuration, primarily for Pages Router
- Auth0: Third-party service, additional cost, overkill for Phase 2
- Clerk: Another third-party, less control

**Trade-offs**:
- Smaller community than NextAuth
- Fewer built-in providers (but we only need email/password)
- Worth it for simplicity and App Router compatibility

---

### 5. React Context API instead of Redux/Zustand

**Decision**: Use React Context + hooks for state management

**Rationale**:
- Simple authentication state (user, token)
- No complex global state needed
- Reduces bundle size (no external library)
- Built-in to React (no dependencies)
- Sufficient for Phase 2 scope

**Alternatives Considered**:
- Redux Toolkit: Overkill for simple auth state
- Zustand: Simpler than Redux but still unnecessary
- Jotai/Recoil: Modern but adds complexity

**Trade-offs**:
- Re-renders can be less optimized
- Manual optimization needed (useMemo, useCallback)
- Worth it for simplicity and zero dependencies

---

### 6. Vitest instead of Jest

**Decision**: Use Vitest for frontend unit tests

**Rationale**:
- Native ESM support (faster)
- Compatible with Vite-based Next.js
- Faster test execution
- Jest-compatible API (easy migration)
- Better TypeScript integration

**Alternatives Considered**:
- Jest: Slower, more configuration for ESM
- Testing Library alone: Needs test runner

**Trade-offs**:
- Smaller community than Jest
- Fewer plugins/extensions
- Worth it for speed and modern tooling

---

### 7. Playwright for E2E Tests

**Decision**: Use Playwright instead of Cypress

**Rationale**:
- Multi-browser support (Chrome, Firefox, Safari, Edge)
- Faster execution
- Better TypeScript support
- Auto-wait for elements (reduces flakiness)
- Headless and headed modes

**Alternatives Considered**:
- Cypress: Mature but slower, Chrome-only by default
- Selenium: Older, more verbose API

**Trade-offs**:
- Less GUI test runner than Cypress
- Smaller community
- Worth it for speed and multi-browser support

---

## Security Considerations

### Authentication Security

1. **Password Storage**:
   - Never store plain-text passwords
   - Use bcrypt with 12+ rounds (CPU-intensive to prevent brute force)
   - Verify with bcrypt.verify() during login

2. **JWT Tokens**:
   - Sign with HS256 algorithm and strong secret (256-bit)
   - Set 24-hour expiration (expires_at claim)
   - Include user_id and email in payload
   - Validate signature on every protected request

3. **Rate Limiting**:
   - Login endpoint: 5 attempts per minute per IP
   - Registration endpoint: 3 attempts per minute per IP
   - Prevents brute force and enumeration attacks

4. **HTTPS Enforcement**:
   - Production requires HTTPS
   - Set HSTS headers (Strict-Transport-Security)
   - Prevent token interception via TLS

### Input Validation

1. **Backend Validation** (Pydantic):
   - Email format (RFC 5322 regex)
   - Password length (min 8 characters)
   - Title length (1-100 characters)
   - Description length (max 500 characters)
   - Reject requests with invalid data (400 Bad Request)

2. **Frontend Validation** (Zod):
   - Duplicate backend validation on client
   - Provide immediate user feedback
   - Reduce unnecessary API calls
   - Never trust client-side validation alone

### SQL Injection Prevention

1. **ORM Parameterization**:
   - Use SQLModel ORM exclusively (no raw SQL)
   - All queries are parameterized automatically
   - Never concatenate user input into SQL strings

2. **Database Constraints**:
   - Foreign key constraints
   - CHECK constraints (title not empty, email format)
   - Unique constraints (email uniqueness)

### XSS Prevention

1. **React Escaping**:
   - React automatically escapes all text content
   - Never use dangerouslySetInnerHTML unless absolutely necessary
   - Sanitize any HTML if needed (DOMPurify)

2. **Content Security Policy**:
   - Set CSP headers in production
   - Restrict script sources
   - Prevent inline script execution

### Data Isolation

1. **User ID from JWT**:
   - Extract user_id from validated JWT token
   - Never accept user_id from request body
   - Filter all queries by user_id

2. **Authorization Checks**:
   - Every task operation checks ownership (task.user_id == current_user.id)
   - Return 404 (not 403) when accessing another user's task (don't leak existence)

### Environment Variables

1. **Secret Management**:
   - Store all secrets in .env files
   - Add .env to .gitignore (never commit)
   - Provide .env.example with placeholder values
   - Use different secrets for dev/staging/production

2. **Required Secrets**:
   - DATABASE_URL (Neon connection string)
   - SECRET_KEY (JWT signing key, 256-bit)
   - NEXT_PUBLIC_API_URL (backend URL)

## Performance Optimization

### Backend Optimizations

1. **Database Indexing**:
   - users.email (unique index for fast lookup)
   - tasks.user_id (FK index for filtering)
   - tasks.created_at (index for sorting)
   - Composite index: (user_id, status) for filtered queries

2. **Connection Pooling**:
   - SQLAlchemy pool_size: 20 (production), 5 (dev)
   - max_overflow: 10 additional connections
   - pool_timeout: 30 seconds
   - pool_pre_ping: True (validate connections)

3. **Async Operations**:
   - Use async/await throughout FastAPI
   - asyncpg driver for non-blocking database queries
   - Concurrent request handling

4. **Caching**:
   - Not implemented in Phase 2 (future: Redis for sessions)

### Frontend Optimizations

1. **Code Splitting**:
   - Automatic route-based splitting (Next.js)
   - Dynamic imports for heavy components
   - Lazy load modals and dialogs

2. **Bundle Size**:
   - Target: < 200KB gzipped initial load
   - Tree-shaking unused code
   - Minimize dependencies

3. **Optimistic Updates**:
   - Update UI immediately (don't wait for API)
   - Rollback on error
   - Perceived performance improvement

4. **Image Optimization**:
   - Next.js Image component (automatic optimization)
   - WebP format with fallback
   - Lazy loading below fold

### Database Query Optimization

1. **Avoid N+1 Queries**:
   - Use eager loading for relationships (if needed in future)
   - Batch queries when possible

2. **Pagination** (Future):
   - Not in Phase 2 scope
   - Add if users have 100+ tasks

## Testing Strategy

### Backend Testing

**Unit Tests** (pytest):
- Models: validation, constraints, relationships
- Services: business logic, edge cases
- Security: password hashing, JWT generation/validation
- Coverage target: 80%

**Integration Tests** (pytest + httpx):
- API endpoints: request/response, status codes
- Authentication flow: register, login, token validation
- CRUD operations: create, read, update, delete
- User isolation: verify data leakage prevention
- Coverage target: 80%

**Test Fixtures**:
- User factory (factory-boy)
- Task factory (factory-boy)
- Test database (SQLite in-memory or test Neon branch)
- Authenticated client (httpx with JWT)

### Frontend Testing

**Unit Tests** (Vitest):
- API client: fetch wrapper, error handling
- Validation: Zod schemas
- Utilities: formatters, helpers
- Coverage target: 70%

**Component Tests** (React Testing Library):
- Forms: LoginForm, RegisterForm, TaskForm
- Lists: TaskList, TaskItem
- UI: Button, Input, Modal
- Coverage target: 70%

**E2E Tests** (Playwright):
- Auth flow: register → login → dashboard
- Task CRUD: create → edit → complete → delete
- User isolation: verify users can't see each other's tasks
- Responsive design: test on mobile, tablet, desktop
- Coverage: critical user paths

### Test Data

**User Test Data**:
```python
# factories/user_factory.py
class UserFactory(Factory):
    class Meta:
        model = User

    email = Faker('email')
    password_hash = bcrypt.hashpw(b'password123', bcrypt.gensalt()).decode()
    name = Faker('name')
```

**Task Test Data**:
```python
# factories/task_factory.py
class TaskFactory(Factory):
    class Meta:
        model = Task

    user_id = LazyAttribute(lambda o: UserFactory().id)
    title = Faker('sentence', nb_words=4)
    description = Faker('text', max_nb_chars=200)
    status = 'pending'
```

## Complexity Tracking

> **Constitution Compliance**: No violations detected. All decisions align with constitution principles.

No complexity violations to justify.

## Risk Analysis & Mitigation

### Risk 1: Database Connection Limits (Neon Free Tier)

**Impact**: Medium
**Probability**: Medium

**Description**: Neon free tier may have connection limits that could be exceeded during load testing or high traffic.

**Mitigation**:
- Use connection pooling (pool_size=20, max_overflow=10)
- Monitor connection usage
- Upgrade to paid tier if needed
- Implement connection timeout (30s)

**Fallback**: Switch to Supabase or Railway PostgreSQL if Neon limits are reached

---

### Risk 2: JWT Token Security (Client-Side Storage)

**Impact**: High (security)
**Probability**: Low

**Description**: Storing JWT in localStorage is vulnerable to XSS attacks. If attacker injects script, they can steal tokens.

**Mitigation**:
- Use httpOnly cookies in production (prevents JavaScript access)
- Implement Content Security Policy headers
- Never use dangerouslySetInnerHTML
- Short token expiry (24 hours)
- Implement refresh token rotation (future)

**Fallback**: Move to session-based auth if JWT proves problematic

---

### Risk 3: Type Coverage Enforcement

**Impact**: Medium
**Probability**: Low

**Description**: TypeScript `any` types or missing Python type hints could slip through if not enforced.

**Mitigation**:
- Enable strict mode in tsconfig.json
- Enable strict mode in mypy configuration
- Add pre-commit hooks for type checking
- Include type checking in CI/CD (if implemented)

**Fallback**: Manual review during code generation phase

---

### Risk 4: Test Coverage Gaps

**Impact**: Medium
**Probability**: Medium

**Description**: Achieving 80% backend and 70% frontend coverage may be challenging for all edge cases.

**Mitigation**:
- Use coverage reports to identify gaps
- Prioritize critical path testing (auth, CRUD)
- Add missing tests iteratively
- Review coverage before each phase completion

**Fallback**: Document known gaps and address in Phase 3

---

### Risk 5: Performance Degradation with 100+ Tasks

**Impact**: Low
**Probability**: Medium

**Description**: Loading all tasks without pagination may cause slow rendering for users with many tasks.

**Mitigation**:
- Initially load without pagination (simpler MVP)
- Monitor performance with test data (100+ tasks)
- Add pagination if needed (POST-MVP)
- Use virtualized lists if rendering is slow

**Fallback**: Implement pagination in Phase 2.5 if performance issues arise

---

## Next Steps

1. **User Review**: Review and approve this plan
2. **Task Breakdown**: Run `/sp.tasks` to create detailed task list
3. **ADR Creation**: Document key architectural decisions via `/sp.adr`
4. **Implementation**: Begin Phase 0 (Project Setup)
5. **TDD Workflow**: Follow Red-Green-Refactor cycle for each phase
6. **Progress Tracking**: Update todos after each phase completion

---

## References

- **Specifications**:
  - Overview: `@specs/overview.md`
  - Authentication: `@specs/features/authentication.md`
  - Task CRUD: `@specs/features/task-crud.md` and `@specs/features/task-crud-detailed.md`
  - API Endpoints: `@specs/api/rest-endpoints.md`
  - Database Schema: `@specs/database/schema.md`

- **Constitution**: `@.specify/memory/constitution.md` (v1.0.0)

- **Templates**:
  - Plan Template: `@.specify/templates/plan-template.md`
  - Task Template: `@.specify/templates/tasks-template.md`
  - ADR Template: `@.specify/templates/adr-template.md`

- **Technology Documentation**:
  - Next.js: https://nextjs.org/docs
  - FastAPI: https://fastapi.tiangolo.com
  - SQLModel: https://sqlmodel.tiangolo.com
  - Neon: https://neon.tech/docs
  - Better Auth: https://better-auth.com/docs
  - Playwright: https://playwright.dev/docs
