# Tasks: Phase 2 Todo Web Application

**Input**: Design documents from `@specs/phase2-todo-web-app/plan.md`
**Prerequisites**: plan.md ✅, authentication spec ✅, task-crud spec ✅, database schema ✅, API spec ✅

**Tests**: TDD is MANDATORY per constitution. All test tasks must be completed BEFORE implementation tasks.

**Organization**: Tasks are grouped by implementation phases from the plan, with clear dependencies and test-first workflow.

## Format: `[ID] [P?] [Phase] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Phase]**: Which phase/user story this task belongs to
- Include exact file paths in descriptions
- **Size**: S (< 1 hour), M (1-2 hours), L (2-4 hours), XL (4+ hours)

## Path Conventions

Web application structure:
- Backend: `backend/src/`, `backend/tests/`
- Frontend: `frontend/src/`, `frontend/tests/`
- Root: `docker-compose.yml`, `.env.example`, `README.md`

---

## Phase 0: Project Setup & Infrastructure (Size: S)

**Purpose**: Initialize project structure, configure tooling, set up development environment

**⚠️ CRITICAL**: Must complete before any other phase

### Setup Tasks

- [ ] **T001** [P] [Setup] Create root project structure (backend/, frontend/, .gitignore, README.md)
  - **Size**: S (15 min)
  - **Files**: `./backend/`, `./frontend/`, `./.gitignore`, `./README.md`
  - **Acceptance**: Directories exist, .gitignore includes .env, README has project overview

- [ ] **T002** [P] [Setup] Initialize backend Python project with requirements.txt
  - **Size**: S (20 min)
  - **Files**: `backend/requirements.txt`, `backend/requirements-dev.txt`, `backend/pyproject.toml`
  - **Acceptance**: FastAPI, SQLModel, Pydantic, pytest, ruff installed and importable

- [ ] **T003** [P] [Setup] Initialize frontend Next.js project with TypeScript
  - **Size**: S (20 min)
  - **Files**: `frontend/package.json`, `frontend/tsconfig.json`, `frontend/next.config.js`
  - **Acceptance**: Next.js 16+ runs on localhost:3000, TypeScript strict mode enabled

- [ ] **T004** [Setup] Configure Docker Compose for local development stack
  - **Size**: M (45 min)
  - **Files**: `docker-compose.yml`, `backend/Dockerfile`, `frontend/Dockerfile`
  - **Acceptance**: `docker-compose up` starts PostgreSQL, backend (8000), frontend (3000)

- [ ] **T005** [P] [Setup] Set up environment variable templates
  - **Size**: S (15 min)
  - **Files**: `backend/.env.example`, `frontend/.env.local.example`, `.env.example`
  - **Acceptance**: All example files have placeholders, actual .env files in .gitignore

- [ ] **T006** [P] [Setup] Configure backend linting and formatting (ruff, black, mypy)
  - **Size**: S (20 min)
  - **Files**: `backend/pyproject.toml`, `backend/.ruff.toml`
  - **Acceptance**: `ruff check .` and `mypy .` run successfully with strict mode

- [ ] **T007** [P] [Setup] Configure frontend linting and formatting (eslint, prettier)
  - **Size**: S (20 min)
  - **Files**: `frontend/.eslintrc.json`, `frontend/.prettierrc`, `frontend/tsconfig.json`
  - **Acceptance**: `npm run lint` passes, TypeScript strict mode enforced

- [ ] **T008** [P] [Setup] Initialize backend testing framework (pytest, pytest-asyncio, httpx)
  - **Size**: S (20 min)
  - **Files**: `backend/tests/conftest.py`, `backend/pytest.ini`
  - **Acceptance**: `pytest` runs (0 tests), fixtures available, coverage configured

- [ ] **T009** [P] [Setup] Initialize frontend testing frameworks (vitest, react-testing-library, playwright)
  - **Size**: M (45 min)
  - **Files**: `frontend/vitest.config.ts`, `frontend/playwright.config.ts`, `frontend/tests/setup.ts`
  - **Acceptance**: `npm run test` and `npm run test:e2e` execute successfully

- [ ] **T010** [Setup] Create Neon PostgreSQL database instance
  - **Size**: S (15 min)
  - **Files**: Update `backend/.env.example` with DATABASE_URL format
  - **Acceptance**: Neon project created, connection string obtained, can connect from backend

**Checkpoint**: ✅ Development environment ready - `docker-compose up` works, tests run, linters pass

---

## Phase 1: Database Layer (Size: M)

**Purpose**: Implement database schema, models, migrations

**Dependencies**: Phase 0 complete

### Database Tests (TDD - Write First) ⚠️

- [ ] **T011** [P] [Database] Write User model unit tests in backend/tests/unit/test_user_model.py
  - **Size**: M (30 min)
  - **Test Cases**:
    - `test_user_model_creation()` - Create user with valid data
    - `test_user_email_unique_constraint()` - Duplicate email raises error
    - `test_user_email_format_validation()` - Invalid email format rejected
    - `test_user_password_hash_not_empty()` - Password hash required
  - **Acceptance**: Tests fail (models don't exist yet), 4+ test cases

- [ ] **T012** [P] [Database] Write Task model unit tests in backend/tests/unit/test_task_model.py
  - **Size**: M (30 min)
  - **Test Cases**:
    - `test_task_model_creation()` - Create task with valid data
    - `test_task_foreign_key_cascade()` - Deleting user deletes tasks
    - `test_task_title_validation()` - Empty title rejected, > 100 chars rejected
    - `test_task_status_enum()` - Only 'pending' or 'completed' allowed
    - `test_task_completed_at_constraint()` - completed_at set when status=completed
  - **Acceptance**: Tests fail (models don't exist yet), 5+ test cases

### Database Implementation

- [ ] **T013** [Database] Set up database configuration and connection in backend/src/core/database.py
  - **Size**: M (45 min)
  - **Files**: `backend/src/core/database.py`, `backend/src/core/config.py`
  - **Acceptance**: Database engine created, session management, connection pooling configured
  - **Depends on**: T002

- [ ] **T014** [P] [Database] Create User SQLModel in backend/src/models/user.py
  - **Size**: M (45 min)
  - **Files**: `backend/src/models/user.py`
  - **Fields**: id (UUID), email (str, unique), password_hash (str), name (str), timestamps
  - **Acceptance**: Model matches schema spec, tests from T011 pass
  - **Depends on**: T011 (tests written first), T013

- [ ] **T015** [P] [Database] Create Task SQLModel in backend/src/models/task.py
  - **Size**: M (45 min)
  - **Files**: `backend/src/models/task.py`
  - **Fields**: id (UUID), user_id (FK), title, description, status (enum), timestamps, completed_at
  - **Acceptance**: Model matches schema spec, tests from T012 pass
  - **Depends on**: T012 (tests written first), T013, T014

- [ ] **T016** [P] [Database] Create Pydantic request/response schemas in backend/src/schemas/
  - **Size**: M (1 hour)
  - **Files**:
    - `backend/src/schemas/user.py` (UserCreate, UserResponse, LoginRequest)
    - `backend/src/schemas/task.py` (TaskCreate, TaskUpdate, TaskComplete, TaskResponse)
    - `backend/src/schemas/common.py` (ErrorResponse, SuccessResponse)
  - **Acceptance**: All schemas have validation, match API spec
  - **Depends on**: T014, T015

- [ ] **T017** [Database] Set up Alembic for migrations in backend/alembic/
  - **Size**: M (45 min)
  - **Files**: `backend/alembic/env.py`, `backend/alembic/alembic.ini`
  - **Acceptance**: `alembic init` complete, alembic.ini configured with DATABASE_URL
  - **Depends on**: T013

- [ ] **T018** [Database] Create initial migration (001_initial_schema.py)
  - **Size**: M (1 hour)
  - **Files**: `backend/alembic/versions/001_initial_schema.py`
  - **Acceptance**: Migration creates users and tasks tables with all constraints, indexes, triggers
  - **Depends on**: T014, T015, T017

- [ ] **T019** [Database] Run migration and verify database schema
  - **Size**: S (15 min)
  - **Command**: `alembic upgrade head`
  - **Acceptance**: Tables exist in Neon database, constraints enforced, indexes created
  - **Depends on**: T018

**Checkpoint**: ✅ Database layer complete - models work, migrations applied, all tests pass

---

## Phase 2: Authentication Backend (Size: L)

**Purpose**: Implement user registration, login, JWT authentication

**Dependencies**: Phase 1 complete

### Authentication Tests (TDD - Write First) ⚠️

- [ ] **T020** [P] [Auth] Write password hashing tests in backend/tests/unit/test_security.py
  - **Size**: S (20 min)
  - **Test Cases**:
    - `test_hash_password()` - Password is hashed with bcrypt
    - `test_verify_password_correct()` - Correct password verifies
    - `test_verify_password_incorrect()` - Incorrect password fails
    - `test_password_hash_not_reversible()` - Can't get plain text from hash
  - **Acceptance**: 4 tests written and failing

- [ ] **T021** [P] [Auth] Write JWT token tests in backend/tests/unit/test_security.py
  - **Size**: S (20 min)
  - **Test Cases**:
    - `test_create_access_token()` - Token created with user_id and email
    - `test_decode_valid_token()` - Valid token decodes correctly
    - `test_decode_expired_token()` - Expired token raises error
    - `test_decode_invalid_signature()` - Tampered token raises error
  - **Acceptance**: 4 tests written and failing

- [ ] **T022** [P] [Auth] Write AuthService tests in backend/tests/unit/test_auth_service.py
  - **Size**: M (45 min)
  - **Test Cases**:
    - `test_register_user_success()` - User registered with hashed password
    - `test_register_duplicate_email()` - Duplicate email raises error
    - `test_login_success()` - Correct credentials return token
    - `test_login_invalid_email()` - Non-existent email raises error
    - `test_login_invalid_password()` - Wrong password raises error
  - **Acceptance**: 5+ tests written and failing

- [ ] **T023** [P] [Auth] Write auth endpoint integration tests in backend/tests/integration/test_auth_endpoints.py
  - **Size**: M (1 hour)
  - **Test Cases**:
    - `test_register_endpoint_success()` - POST /auth/register returns 201 with token
    - `test_register_endpoint_duplicate_email()` - Returns 409 conflict
    - `test_register_endpoint_invalid_email()` - Returns 400 validation error
    - `test_login_endpoint_success()` - POST /auth/login returns 200 with token
    - `test_login_endpoint_invalid_credentials()` - Returns 401 unauthorized
    - `test_get_current_user_valid_token()` - GET /auth/me returns user data
    - `test_get_current_user_invalid_token()` - Returns 401 unauthorized
    - `test_rate_limiting_on_login()` - 6th login attempt returns 429
  - **Acceptance**: 8+ integration tests written and failing

### Authentication Implementation

- [ ] **T024** [Auth] Implement password hashing utilities in backend/src/core/security.py
  - **Size**: S (30 min)
  - **Files**: `backend/src/core/security.py`
  - **Functions**: `hash_password(password: str)`, `verify_password(plain, hashed)`
  - **Acceptance**: Tests from T020 pass, bcrypt with 12 rounds
  - **Depends on**: T020 (tests written first)

- [ ] **T025** [Auth] Implement JWT token utilities in backend/src/core/security.py
  - **Size**: M (45 min)
  - **Files**: `backend/src/core/security.py` (extend)
  - **Functions**: `create_access_token(user_id, email)`, `decode_token(token)`
  - **Acceptance**: Tests from T021 pass, 24-hour expiry, HS256 algorithm
  - **Depends on**: T021 (tests written first)

- [ ] **T026** [Auth] Implement AuthService in backend/src/services/auth_service.py
  - **Size**: L (1.5 hours)
  - **Files**: `backend/src/services/auth_service.py`
  - **Methods**: `register_user(db, user_data)`, `login_user(db, email, password)`
  - **Acceptance**: Tests from T022 pass, password hashed, token returned
  - **Depends on**: T022 (tests written first), T024, T025

- [ ] **T027** [Auth] Implement JWT authentication middleware in backend/src/middleware/auth.py
  - **Size**: M (1 hour)
  - **Files**: `backend/src/middleware/auth.py`
  - **Function**: `get_current_user(credentials: HTTPAuthorizationCredentials, db: Session)`
  - **Acceptance**: Validates JWT, returns User model, raises 401 on invalid token
  - **Depends on**: T025

- [ ] **T028** [Auth] Implement POST /api/v1/auth/register endpoint in backend/src/api/v1/auth.py
  - **Size**: M (45 min)
  - **Files**: `backend/src/api/v1/auth.py`
  - **Endpoint**: POST /api/v1/auth/register (email, password, name)
  - **Acceptance**: Returns 201 with user + token, validates input
  - **Depends on**: T026

- [ ] **T029** [Auth] Implement POST /api/v1/auth/login endpoint in backend/src/api/v1/auth.py
  - **Size**: M (45 min)
  - **Files**: `backend/src/api/v1/auth.py` (extend)
  - **Endpoint**: POST /api/v1/auth/login (email, password)
  - **Acceptance**: Returns 200 with user + token + expires_at
  - **Depends on**: T026

- [ ] **T030** [Auth] Implement GET /api/v1/auth/me endpoint in backend/src/api/v1/auth.py
  - **Size**: S (30 min)
  - **Files**: `backend/src/api/v1/auth.py` (extend)
  - **Endpoint**: GET /api/v1/auth/me (requires JWT)
  - **Acceptance**: Returns current user data, 401 if not authenticated
  - **Depends on**: T027

- [ ] **T031** [Auth] Add rate limiting to auth endpoints in backend/src/middleware/rate_limit.py
  - **Size**: M (45 min)
  - **Files**: `backend/src/middleware/rate_limit.py`
  - **Limits**: 5/min for login, 3/min for register
  - **Acceptance**: Test from T023 passes (6th attempt returns 429)
  - **Depends on**: T028, T029

- [ ] **T032** [Auth] Wire up auth endpoints in backend/src/main.py
  - **Size**: S (20 min)
  - **Files**: `backend/src/main.py`
  - **Acceptance**: FastAPI app includes auth router, docs at /docs show auth endpoints
  - **Depends on**: T028, T029, T030

- [ ] **T033** [Auth] Run all auth tests and verify 80% coverage
  - **Size**: S (15 min)
  - **Command**: `pytest backend/tests/unit/test_security.py backend/tests/unit/test_auth_service.py backend/tests/integration/test_auth_endpoints.py --cov`
  - **Acceptance**: All tests pass, coverage >= 80%
  - **Depends on**: T024, T025, T026, T028, T029, T030, T031

**Checkpoint**: ✅ Authentication backend complete - users can register, login, protected routes work, tests pass

---

## Phase 3: Task CRUD Backend (Size: L)

**Purpose**: Implement task create, read, update, delete, complete endpoints

**Dependencies**: Phase 2 complete (auth required for task endpoints)

### Task CRUD Tests (TDD - Write First) ⚠️

- [ ] **T034** [P] [TaskCRUD] Write TaskService unit tests in backend/tests/unit/test_task_service.py
  - **Size**: M (1 hour)
  - **Test Cases**:
    - `test_create_task()` - Task created with user_id from auth
    - `test_get_user_tasks_all()` - Returns all user's tasks
    - `test_get_user_tasks_filtered()` - Filters by status (pending/completed)
    - `test_get_task_by_id_own_task()` - Returns task if user owns it
    - `test_get_task_by_id_other_user()` - Raises 404 if task belongs to another user
    - `test_update_task()` - Updates title/description
    - `test_toggle_complete_to_completed()` - Sets status + completed_at
    - `test_toggle_complete_to_pending()` - Sets status, clears completed_at
    - `test_delete_task()` - Removes task from database
  - **Acceptance**: 9+ tests written and failing

- [ ] **T035** [P] [TaskCRUD] Write task endpoint integration tests in backend/tests/integration/test_task_endpoints.py
  - **Size**: L (1.5 hours)
  - **Test Cases**:
    - `test_create_task_authenticated()` - POST /tasks returns 201
    - `test_create_task_unauthenticated()` - Returns 401
    - `test_create_task_invalid_title()` - Returns 400 for empty title
    - `test_list_tasks_authenticated()` - GET /tasks returns user's tasks
    - `test_list_tasks_filtered_pending()` - GET /tasks?status=pending works
    - `test_get_task_by_id_own_task()` - GET /tasks/{id} returns task
    - `test_get_task_by_id_other_user()` - Returns 404 for other user's task
    - `test_update_task_own_task()` - PATCH /tasks/{id} updates task
    - `test_update_task_other_user()` - Returns 404
    - `test_complete_task()` - PATCH /tasks/{id}/complete sets completed
    - `test_uncomplete_task()` - PATCH /tasks/{id}/complete with false sets pending
    - `test_delete_task_own_task()` - DELETE /tasks/{id} removes task
    - `test_delete_task_other_user()` - Returns 404
    - `test_user_isolation()` - User A can't see User B's tasks
  - **Acceptance**: 14+ integration tests written and failing

### Task CRUD Implementation

- [ ] **T036** [TaskCRUD] Implement TaskService in backend/src/services/task_service.py
  - **Size**: L (2 hours)
  - **Files**: `backend/src/services/task_service.py`
  - **Methods**: `create_task`, `get_user_tasks`, `get_task_by_id`, `update_task`, `toggle_complete`, `delete_task`
  - **Acceptance**: Tests from T034 pass, user isolation enforced
  - **Depends on**: T034 (tests written first), T015 (Task model)

- [ ] **T037** [TaskCRUD] Implement POST /api/v1/tasks endpoint in backend/src/api/v1/tasks.py
  - **Size**: M (45 min)
  - **Files**: `backend/src/api/v1/tasks.py`
  - **Endpoint**: POST /api/v1/tasks (title, description) - requires auth
  - **Acceptance**: Returns 201 with created task, validates input
  - **Depends on**: T036, T027 (auth middleware)

- [ ] **T038** [TaskCRUD] Implement GET /api/v1/tasks endpoint in backend/src/api/v1/tasks.py
  - **Size**: M (1 hour)
  - **Files**: `backend/src/api/v1/tasks.py` (extend)
  - **Endpoint**: GET /api/v1/tasks?status={all|pending|completed} - requires auth
  - **Acceptance**: Returns user's tasks, filters by status, includes counts
  - **Depends on**: T036, T027

- [ ] **T039** [TaskCRUD] Implement GET /api/v1/tasks/{id} endpoint in backend/src/api/v1/tasks.py
  - **Size**: S (30 min)
  - **Files**: `backend/src/api/v1/tasks.py` (extend)
  - **Endpoint**: GET /api/v1/tasks/{task_id} - requires auth
  - **Acceptance**: Returns task if owned by user, 404 otherwise
  - **Depends on**: T036, T027

- [ ] **T040** [TaskCRUD] Implement PATCH /api/v1/tasks/{id} endpoint in backend/src/api/v1/tasks.py
  - **Size**: M (45 min)
  - **Files**: `backend/src/api/v1/tasks.py` (extend)
  - **Endpoint**: PATCH /api/v1/tasks/{task_id} (title?, description?) - requires auth
  - **Acceptance**: Updates task, validates ownership, returns updated task
  - **Depends on**: T036, T027

- [ ] **T041** [TaskCRUD] Implement PATCH /api/v1/tasks/{id}/complete endpoint in backend/src/api/v1/tasks.py
  - **Size**: M (45 min)
  - **Files**: `backend/src/api/v1/tasks.py` (extend)
  - **Endpoint**: PATCH /api/v1/tasks/{task_id}/complete (completed: bool) - requires auth
  - **Acceptance**: Toggles status, sets/clears completed_at
  - **Depends on**: T036, T027

- [ ] **T042** [TaskCRUD] Implement DELETE /api/v1/tasks/{id} endpoint in backend/src/api/v1/tasks.py
  - **Size**: S (30 min)
  - **Files**: `backend/src/api/v1/tasks.py` (extend)
  - **Endpoint**: DELETE /api/v1/tasks/{task_id} - requires auth
  - **Acceptance**: Deletes task, validates ownership, returns 200 or 204
  - **Depends on**: T036, T027

- [ ] **T043** [TaskCRUD] Wire up task endpoints in backend/src/main.py
  - **Size**: S (15 min)
  - **Files**: `backend/src/main.py` (extend)
  - **Acceptance**: Task router included, /docs shows all 6 task endpoints
  - **Depends on**: T037-T042

- [ ] **T044** [TaskCRUD] Run all task tests and verify 80% coverage
  - **Size**: S (20 min)
  - **Command**: `pytest backend/tests/unit/test_task_service.py backend/tests/integration/test_task_endpoints.py --cov`
  - **Acceptance**: All tests pass, coverage >= 80%
  - **Depends on**: T036-T042

**Checkpoint**: ✅ Task CRUD backend complete - all 6 endpoints work, user isolation enforced, tests pass

---

## Phase 4: Frontend Authentication (Size: L)

**Purpose**: Implement login, registration, auth context, protected routes

**Dependencies**: Phase 2 complete (auth backend required)

### Frontend Auth Tests (TDD - Write First) ⚠️

- [ ] **T045** [P] [FrontendAuth] Write API client unit tests in frontend/tests/unit/api-client.test.ts
  - **Size**: M (45 min)
  - **Test Cases**:
    - `test_fetch_wrapper_adds_jwt_token()` - Request includes Authorization header
    - `test_fetch_wrapper_handles_401()` - Redirects to login on unauthorized
    - `test_fetch_wrapper_handles_network_error()` - Shows error message
  - **Acceptance**: 3+ tests written and failing

- [ ] **T046** [P] [FrontendAuth] Write LoginForm component tests in frontend/tests/components/LoginForm.test.tsx
  - **Size**: M (45 min)
  - **Test Cases**:
    - `test_renders_login_form()` - Form has email, password, submit button
    - `test_validates_email_format()` - Shows error for invalid email
    - `test_validates_password_length()` - Shows error for short password
    - `test_submits_valid_credentials()` - Calls login API on submit
    - `test_displays_error_on_invalid_credentials()` - Shows 401 error message
  - **Acceptance**: 5+ component tests written and failing

- [ ] **T047** [P] [FrontendAuth] Write RegisterForm component tests in frontend/tests/components/RegisterForm.test.tsx
  - **Size**: M (45 min)
  - **Test Cases**:
    - `test_renders_register_form()` - Form has email, password, name, submit
    - `test_validates_all_fields()` - Validates email, password, name
    - `test_submits_valid_data()` - Calls register API
    - `test_displays_error_on_duplicate_email()` - Shows 409 error
  - **Acceptance**: 4+ component tests written and failing

- [ ] **T048** [P] [FrontendAuth] Write auth E2E tests in frontend/tests/e2e/auth-flow.spec.ts
  - **Size**: M (1 hour)
  - **Test Cases**:
    - `test_complete_registration_flow()` - Register → redirected to dashboard
    - `test_complete_login_flow()` - Login → redirected to dashboard
    - `test_protected_route_redirects()` - Unauthenticated user redirected to login
    - `test_authenticated_user_accesses_dashboard()` - User can access dashboard
    - `test_logout_clears_session()` - Logout → redirected to login
  - **Acceptance**: 5 E2E tests written and failing

### Frontend Auth Implementation

- [ ] **T049** [FrontendAuth] Create API client utilities in frontend/src/lib/api/client.ts
  - **Size**: M (1 hour)
  - **Files**: `frontend/src/lib/api/client.ts`
  - **Functions**: `apiClient(url, options)` - fetch wrapper with JWT and error handling
  - **Acceptance**: Tests from T045 pass, JWT added to headers, 401 handled
  - **Depends on**: T045 (tests written first)

- [ ] **T050** [FrontendAuth] Create auth API methods in frontend/src/lib/api/auth.ts
  - **Size**: M (45 min)
  - **Files**: `frontend/src/lib/api/auth.ts`
  - **Functions**: `register(email, password, name)`, `login(email, password)`, `getCurrentUser()`
  - **Acceptance**: Calls backend auth endpoints, returns typed responses
  - **Depends on**: T049

- [ ] **T051** [FrontendAuth] Create TypeScript types in frontend/src/types/
  - **Size**: S (30 min)
  - **Files**: `frontend/src/types/user.ts`, `frontend/src/types/task.ts`, `frontend/src/types/api.ts`
  - **Acceptance**: Types match backend schemas, exported for use
  - **Depends on**: None (can run in parallel)

- [ ] **T052** [FrontendAuth] Create AuthContext and useAuth hook in frontend/src/lib/auth/
  - **Size**: L (1.5 hours)
  - **Files**: `frontend/src/lib/auth/AuthContext.tsx`, `frontend/src/lib/auth/useAuth.ts`
  - **State**: user, token, isAuthenticated, isLoading
  - **Methods**: login, register, logout
  - **Acceptance**: Context provides auth state, token persisted to localStorage
  - **Depends on**: T050, T051

- [ ] **T053** [FrontendAuth] Create client-side validation schemas in frontend/src/lib/utils/validation.ts
  - **Size**: M (45 min)
  - **Files**: `frontend/src/lib/utils/validation.ts`
  - **Schemas**: Zod schemas for login, register, task create/update
  - **Acceptance**: Matches backend Pydantic validation rules
  - **Depends on**: None

- [ ] **T054** [FrontendAuth] Create LoginForm component in frontend/src/components/auth/LoginForm.tsx
  - **Size**: L (1.5 hours)
  - **Files**: `frontend/src/components/auth/LoginForm.tsx`
  - **Features**: Email/password inputs, validation, error display, submit
  - **Acceptance**: Tests from T046 pass, uses useAuth, Tailwind styled
  - **Depends on**: T046 (tests written first), T052, T053

- [ ] **T055** [FrontendAuth] Create RegisterForm component in frontend/src/components/auth/RegisterForm.tsx
  - **Size**: L (1.5 hours)
  - **Files**: `frontend/src/components/auth/RegisterForm.tsx`
  - **Features**: Email/password/name inputs, validation, error display, submit
  - **Acceptance**: Tests from T047 pass, uses useAuth, Tailwind styled
  - **Depends on**: T047 (tests written first), T052, T053

- [ ] **T056** [FrontendAuth] Create ProtectedRoute component in frontend/src/components/auth/ProtectedRoute.tsx
  - **Size**: M (45 min)
  - **Files**: `frontend/src/components/auth/ProtectedRoute.tsx`
  - **Features**: Checks auth, redirects to login if not authenticated, shows loading
  - **Acceptance**: Redirects work, loading state shown
  - **Depends on**: T052

- [ ] **T057** [FrontendAuth] Create login page in frontend/src/app/(auth)/login/page.tsx
  - **Size**: S (30 min)
  - **Files**: `frontend/src/app/(auth)/login/page.tsx`
  - **Features**: Uses LoginForm, link to register
  - **Acceptance**: Page renders, form works
  - **Depends on**: T054

- [ ] **T058** [FrontendAuth] Create register page in frontend/src/app/(auth)/register/page.tsx
  - **Size**: S (30 min)
  - **Files**: `frontend/src/app/(auth)/register/page.tsx`
  - **Features**: Uses RegisterForm, link to login
  - **Acceptance**: Page renders, form works
  - **Depends on**: T055

- [ ] **T059** [FrontendAuth] Configure Better Auth in frontend/src/lib/auth/better-auth.ts
  - **Size**: M (1 hour)
  - **Files**: `frontend/src/lib/auth/better-auth.ts`, `frontend/src/app/api/auth/[...all]/route.ts`
  - **Acceptance**: Better Auth configured for App Router, API routes work
  - **Depends on**: T052

- [ ] **T060** [FrontendAuth] Run frontend auth tests and verify 70% coverage
  - **Size**: S (20 min)
  - **Command**: `npm run test -- tests/unit/api-client.test.ts tests/components/LoginForm.test.tsx tests/components/RegisterForm.test.tsx --coverage`
  - **Acceptance**: All tests pass, coverage >= 70%
  - **Depends on**: T049, T054, T055

- [ ] **T061** [FrontendAuth] Run auth E2E tests with Playwright
  - **Size**: S (20 min)
  - **Command**: `npm run test:e2e -- tests/e2e/auth-flow.spec.ts`
  - **Acceptance**: All E2E tests pass, full auth flow works
  - **Depends on**: T048 (tests written first), T054, T055, T056, T057, T058

**Checkpoint**: ✅ Frontend auth complete - users can register, login, access protected routes, tests pass

---

## Phase 5: Frontend Task Management (Size: XL)

**Purpose**: Implement task list, creation, editing, completion, deletion with optimistic updates

**Dependencies**: Phase 3 (task backend) and Phase 4 (frontend auth) complete

### Frontend Task Tests (TDD - Write First) ⚠️

- [ ] **T062** [P] [FrontendTasks] Write task API client tests in frontend/tests/unit/task-api.test.ts
  - **Size**: M (45 min)
  - **Test Cases**:
    - `test_create_task()` - POST /tasks with JWT
    - `test_get_tasks()` - GET /tasks with filtering
    - `test_update_task()` - PATCH /tasks/{id}
    - `test_toggle_complete()` - PATCH /tasks/{id}/complete
    - `test_delete_task()` - DELETE /tasks/{id}
  - **Acceptance**: 5+ tests written and failing

- [ ] **T063** [P] [FrontendTasks] Write TaskList component tests in frontend/tests/components/TaskList.test.tsx
  - **Size**: M (1 hour)
  - **Test Cases**:
    - `test_renders_empty_state()` - Shows message when no tasks
    - `test_renders_task_list()` - Shows all tasks
    - `test_filters_tasks_by_status()` - Filtering works
    - `test_optimistic_update_on_create()` - Task appears immediately
    - `test_rollback_on_api_error()` - Reverts on failure
  - **Acceptance**: 5+ component tests written and failing

- [ ] **T064** [P] [FrontendTasks] Write TaskForm component tests in frontend/tests/components/TaskForm.test.tsx
  - **Size**: M (45 min)
  - **Test Cases**:
    - `test_renders_create_form()` - Form has title, description, submit
    - `test_validates_title_required()` - Shows error for empty title
    - `test_validates_title_max_length()` - Shows error for > 100 chars
    - `test_submits_valid_task()` - Calls create API
  - **Acceptance**: 4+ component tests written and failing

- [ ] **T065** [P] [FrontendTasks] Write TaskItem component tests in frontend/tests/components/TaskItem.test.tsx
  - **Size**: M (45 min)
  - **Test Cases**:
    - `test_renders_task_details()` - Shows title, description, status
    - `test_toggle_completion_checkbox()` - Checkbox updates status
    - `test_delete_confirmation()` - Shows modal before delete
    - `test_inline_edit_mode()` - Click to edit works
  - **Acceptance**: 4+ component tests written and failing

- [ ] **T066** [P] [FrontendTasks] Write task CRUD E2E tests in frontend/tests/e2e/task-crud.spec.ts
  - **Size**: L (1.5 hours)
  - **Test Cases**:
    - `test_create_task_flow()` - Create task → appears in list
    - `test_edit_task_flow()` - Edit task → changes saved
    - `test_complete_task_flow()` - Check task → marked complete
    - `test_delete_task_flow()` - Delete task → removed from list
    - `test_filter_tasks_flow()` - Filter by pending/completed works
    - `test_user_isolation()` - User A doesn't see User B's tasks
  - **Acceptance**: 6 E2E tests written and failing

### Frontend Task Implementation

- [ ] **T067** [FrontendTasks] Create task API methods in frontend/src/lib/api/tasks.ts
  - **Size**: L (1.5 hours)
  - **Files**: `frontend/src/lib/api/tasks.ts`
  - **Functions**: `createTask`, `getTasks`, `updateTask`, `toggleComplete`, `deleteTask`
  - **Acceptance**: Tests from T062 pass, all API calls work with JWT
  - **Depends on**: T062 (tests written first), T049 (API client)

- [ ] **T068** [FrontendTasks] Create UI components in frontend/src/components/ui/
  - **Size**: M (1 hour)
  - **Files**: `Button.tsx`, `Input.tsx`, `Card.tsx`, `Modal.tsx`, `Loading.tsx`
  - **Features**: Reusable Tailwind-styled components, accessible (ARIA labels)
  - **Acceptance**: Components render, responsive, accessible
  - **Depends on**: None (can run in parallel)

- [ ] **T069** [FrontendTasks] Create EmptyState component in frontend/src/components/tasks/EmptyState.tsx
  - **Size**: S (20 min)
  - **Files**: `frontend/src/components/tasks/EmptyState.tsx`
  - **Features**: "No tasks yet" message with icon
  - **Acceptance**: Shows when tasks array is empty
  - **Depends on**: T068

- [ ] **T070** [FrontendTasks] Create TaskForm component in frontend/src/components/tasks/TaskForm.tsx
  - **Size**: L (2 hours)
  - **Files**: `frontend/src/components/tasks/TaskForm.tsx`
  - **Features**: Title/description inputs, validation, submit, loading state
  - **Acceptance**: Tests from T064 pass, creates tasks, optimistic update
  - **Depends on**: T064 (tests written first), T067, T068, T053 (validation)

- [ ] **T071** [FrontendTasks] Create TaskItem component in frontend/src/components/tasks/TaskItem.tsx
  - **Size**: L (2 hours)
  - **Files**: `frontend/src/components/tasks/TaskItem.tsx`
  - **Features**: Display task, checkbox for complete, edit/delete buttons, inline editing
  - **Acceptance**: Tests from T065 pass, all interactions work
  - **Depends on**: T065 (tests written first), T067, T068

- [ ] **T072** [FrontendTasks] Create TaskFilters component in frontend/src/components/tasks/TaskFilters.tsx
  - **Size**: S (30 min)
  - **Files**: `frontend/src/components/tasks/TaskFilters.tsx`
  - **Features**: All/Pending/Completed buttons, active state
  - **Acceptance**: Filters task list on click
  - **Depends on**: T068

- [ ] **T073** [FrontendTasks] Create TaskList component in frontend/src/components/tasks/TaskList.tsx
  - **Size**: XL (2.5 hours)
  - **Files**: `frontend/src/components/tasks/TaskList.tsx`
  - **Features**: Fetch tasks, filter, optimistic updates, error handling, loading states
  - **Acceptance**: Tests from T063 pass, all CRUD operations work
  - **Depends on**: T063 (tests written first), T067, T069, T070, T071, T072

- [ ] **T074** [FrontendTasks] Create dashboard page in frontend/src/app/(dashboard)/page.tsx
  - **Size**: M (45 min)
  - **Files**: `frontend/src/app/(dashboard)/page.tsx`, `frontend/src/app/(dashboard)/layout.tsx`
  - **Features**: Protected layout, Header with logout, TaskList component
  - **Acceptance**: Dashboard loads, tasks displayed, all CRUD works
  - **Depends on**: T073, T056 (ProtectedRoute)

- [ ] **T075** [FrontendTasks] Run frontend task tests and verify 70% coverage
  - **Size**: S (20 min)
  - **Command**: `npm run test -- tests/unit/task-api.test.ts tests/components/Task*.test.tsx --coverage`
  - **Acceptance**: All tests pass, coverage >= 70%
  - **Depends on**: T067, T070, T071, T073

- [ ] **T076** [FrontendTasks] Run task CRUD E2E tests with Playwright
  - **Size**: S (20 min)
  - **Command**: `npm run test:e2e -- tests/e2e/task-crud.spec.ts`
  - **Acceptance**: All E2E tests pass, full task lifecycle works
  - **Depends on**: T066 (tests written first), T073, T074

**Checkpoint**: ✅ Frontend task management complete - full CRUD works with optimistic updates, tests pass

---

## Phase 6: UI Polish & Responsive Design (Size: M)

**Purpose**: Implement responsive design, accessibility, animations, optimizations

**Dependencies**: Phase 5 complete (all features implemented)

### UI Polish Tasks

- [ ] **T077** [P] [UIPolish] Configure Tailwind CSS with mobile-first breakpoints
  - **Size**: S (30 min)
  - **Files**: `frontend/tailwind.config.ts`, `frontend/src/app/globals.css`
  - **Breakpoints**: mobile (default), tablet (768px), desktop (1024px)
  - **Acceptance**: Tailwind configured, custom colors/fonts if needed

- [ ] **T078** [P] [UIPolish] Make all components responsive (mobile, tablet, desktop)
  - **Size**: M (1.5 hours)
  - **Files**: Update all components in `frontend/src/components/`
  - **Features**: Responsive grid/flex, touch-friendly (44x44px), stack on mobile
  - **Acceptance**: Test on 375px, 768px, 1024px viewports - all work

- [ ] **T079** [P] [UIPolish] Add ARIA labels and keyboard navigation
  - **Size**: M (1 hour)
  - **Files**: Update all interactive components
  - **Features**: aria-label, role, tabIndex, Enter/Escape key handlers
  - **Acceptance**: Screen reader compatible, keyboard navigation works

- [ ] **T080** [P] [UIPolish] Create Header component with navigation and logout
  - **Size**: M (45 min)
  - **Files**: `frontend/src/components/layout/Header.tsx`
  - **Features**: Logo/title, user name, logout button, responsive menu
  - **Acceptance**: Header on all pages, logout works

- [ ] **T081** [P] [UIPolish] Add loading animations and transitions
  - **Size**: M (45 min)
  - **Files**: Update `Loading.tsx`, add Tailwind transitions
  - **Features**: Smooth transitions (200ms), loading spinners, skeleton screens
  - **Acceptance**: Animations smooth at 60fps

- [ ] **T082** [P] [UIPolish] Add toast notifications for success/error messages
  - **Size**: M (1 hour)
  - **Files**: `frontend/src/components/ui/Toast.tsx`, `frontend/src/lib/utils/toast.ts`
  - **Features**: Success/error/info toasts, auto-dismiss (3s), queue
  - **Acceptance**: Toasts show on CRUD operations, accessible

- [ ] **T083** [UIPolish] Optimize bundle size and code splitting
  - **Size**: M (1 hour)
  - **Files**: `frontend/next.config.js`, dynamic imports for modals
  - **Features**: Route-based splitting, dynamic imports, tree shaking
  - **Acceptance**: Initial bundle < 200KB gzipped

- [ ] **T084** [UIPolish] Add favicon and meta tags
  - **Size**: S (20 min)
  - **Files**: `frontend/public/favicon.ico`, `frontend/src/app/layout.tsx`
  - **Features**: Favicon, title, description, OG tags
  - **Acceptance**: Meta tags present, favicon shows

- [ ] **T085** [UIPolish] Test on multiple browsers (Chrome, Firefox, Safari, Edge)
  - **Size**: M (45 min)
  - **Acceptance**: All features work on last 2 versions of each browser

**Checkpoint**: ✅ UI polish complete - responsive, accessible, optimized, cross-browser compatible

---

## Phase 7: Testing & Quality Assurance (Size: L)

**Purpose**: Achieve coverage targets, fix issues, security scans, performance testing

**Dependencies**: Phase 6 complete (all features + UI polish)

### Testing & QA Tasks

- [ ] **T086** [P] [QA] Run full backend test suite and measure coverage
  - **Size**: S (30 min)
  - **Command**: `pytest backend/tests/ --cov=backend/src --cov-report=html --cov-report=term`
  - **Acceptance**: All tests pass, identify coverage gaps
  - **Depends on**: All backend tests written

- [ ] **T087** [P] [QA] Run full frontend test suite and measure coverage
  - **Size**: S (30 min)
  - **Command**: `npm run test -- --coverage`
  - **Acceptance**: All tests pass, identify coverage gaps
  - **Depends on**: All frontend tests written

- [ ] **T088** [P] [QA] Add missing backend tests to reach 80% coverage
  - **Size**: L (2 hours)
  - **Files**: `backend/tests/unit/`, `backend/tests/integration/`
  - **Acceptance**: Coverage >= 80%, focus on edge cases
  - **Depends on**: T086

- [ ] **T089** [P] [QA] Add missing frontend tests to reach 70% coverage
  - **Size**: M (1.5 hours)
  - **Files**: `frontend/tests/unit/`, `frontend/tests/components/`
  - **Acceptance**: Coverage >= 70%, focus on edge cases
  - **Depends on**: T087

- [ ] **T090** [P] [QA] Run backend linters and fix all warnings
  - **Size**: M (1 hour)
  - **Command**: `ruff check backend/src backend/tests`, `mypy backend/src`
  - **Acceptance**: Zero warnings from ruff, zero type errors from mypy
  - **Depends on**: All backend code written

- [ ] **T091** [P] [QA] Run frontend linters and fix all warnings
  - **Size**: M (1 hour)
  - **Command**: `npm run lint`, `tsc --noEmit`
  - **Acceptance**: Zero ESLint warnings, zero TypeScript errors
  - **Depends on**: All frontend code written

- [ ] **T092** [P] [QA] Run security scans on backend dependencies
  - **Size**: S (30 min)
  - **Command**: `bandit -r backend/src`, `safety check`
  - **Acceptance**: Zero high/critical vulnerabilities
  - **Depends on**: All backend code written

- [ ] **T093** [P] [QA] Run security scans on frontend dependencies
  - **Size**: S (30 min)
  - **Command**: `npm audit`, check for known vulnerabilities
  - **Acceptance**: Zero high/critical vulnerabilities
  - **Depends on**: All frontend code written

- [ ] **T094** [QA] Perform manual QA testing of all user flows
  - **Size**: L (2 hours)
  - **Flows**: Register → Login → Create task → Edit → Complete → Delete → Filter → Logout
  - **Acceptance**: All flows work, no bugs found, document any issues
  - **Depends on**: All features implemented

- [ ] **T095** [QA] Test user isolation thoroughly
  - **Size**: M (45 min)
  - **Steps**: Create 2 users, verify each only sees their own tasks
  - **Acceptance**: Complete data isolation, no leakage
  - **Depends on**: T094

- [ ] **T096** [P] [QA] Performance testing - backend API load testing
  - **Size**: M (1 hour)
  - **Tools**: locust or ab (Apache Bench)
  - **Test**: 100 concurrent users, CRUD operations
  - **Acceptance**: p95 < 200ms for CRUD, < 500ms for auth, no errors
  - **Depends on**: All backend features complete

- [ ] **T097** [P] [QA] Performance testing - frontend performance metrics
  - **Size**: M (45 min)
  - **Tools**: Lighthouse, Chrome DevTools
  - **Test**: Measure FCP, TTI, bundle size
  - **Acceptance**: FCP < 1.5s, TTI < 3s, bundle < 200KB gzipped
  - **Depends on**: All frontend features complete

- [ ] **T098** [QA] Fix all bugs found during QA
  - **Size**: L (variable - 2-4 hours estimated)
  - **Acceptance**: All critical/high bugs fixed, medium bugs documented
  - **Depends on**: T094, T095

**Checkpoint**: ✅ Testing complete - 80% backend coverage, 70% frontend coverage, all tests pass, security scans clean

---

## Phase 8: Deployment & Documentation (Size: M)

**Purpose**: Deploy to production, create comprehensive documentation

**Dependencies**: Phase 7 complete (all tests pass, security scans clean)

### Deployment Tasks

- [ ] **T099** [P] [Deploy] Set up Vercel project for frontend deployment
  - **Size**: S (30 min)
  - **Steps**: Connect GitHub repo, configure build settings
  - **Acceptance**: Vercel project created, auto-deploy on push to main

- [ ] **T100** [P] [Deploy] Set up Railway/Render project for backend deployment
  - **Size**: S (30 min)
  - **Steps**: Connect GitHub repo, configure Python runtime
  - **Acceptance**: Railway project created, auto-deploy on push to main

- [ ] **T101** [Deploy] Configure production environment variables in Vercel
  - **Size**: S (20 min)
  - **Vars**: NEXT_PUBLIC_API_URL, other frontend env vars
  - **Acceptance**: Environment variables set, frontend can reach backend

- [ ] **T102** [Deploy] Configure production environment variables in Railway
  - **Size**: S (20 min)
  - **Vars**: DATABASE_URL (Neon), SECRET_KEY, CORS_ORIGINS
  - **Acceptance**: Environment variables set, backend connects to Neon

- [ ] **T103** [Deploy] Run Alembic migrations on production Neon database
  - **Size**: S (20 min)
  - **Command**: `alembic upgrade head` (on Railway)
  - **Acceptance**: Production database schema matches dev, migrations applied

- [ ] **T104** [Deploy] Deploy frontend to Vercel production
  - **Size**: S (15 min)
  - **Acceptance**: Frontend accessible at Vercel URL, loads correctly

- [ ] **T105** [Deploy] Deploy backend to Railway production
  - **Size**: S (15 min)
  - **Acceptance**: Backend accessible at Railway URL, /docs works, health check passes

- [ ] **T106** [Deploy] Test production deployment end-to-end
  - **Size**: M (45 min)
  - **Test**: Register → Login → CRUD operations on production
  - **Acceptance**: All features work in production, no errors

- [ ] **T107** [P] [Deploy] Configure CORS for production
  - **Size**: S (15 min)
  - **Files**: `backend/src/main.py` (update CORS_ORIGINS)
  - **Acceptance**: Frontend can make API calls to backend, no CORS errors

- [ ] **T108** [P] [Deploy] Enable HTTPS and security headers
  - **Size**: S (20 min)
  - **Features**: HSTS headers, CSP, enforce HTTPS
  - **Acceptance**: Security headers present, HTTPS enforced

### Documentation Tasks

- [ ] **T109** [P] [Docs] Write comprehensive README.md
  - **Size**: M (1 hour)
  - **Files**: `./README.md`
  - **Sections**: Overview, features, tech stack, setup instructions, deployment, testing
  - **Acceptance**: Clear setup steps, architecture diagram, links to docs

- [ ] **T110** [P] [Docs] Write backend README.md
  - **Size**: S (30 min)
  - **Files**: `backend/README.md`
  - **Sections**: Setup, running locally, testing, migrations, API docs link
  - **Acceptance**: Developer can set up backend from README

- [ ] **T111** [P] [Docs] Write frontend README.md
  - **Size**: S (30 min)
  - **Files**: `frontend/README.md`
  - **Sections**: Setup, running locally, testing, building, components
  - **Acceptance**: Developer can set up frontend from README

- [ ] **T112** [P] [Docs] Document API endpoints (Swagger/OpenAPI)
  - **Size**: S (20 min)
  - **Files**: Enhance FastAPI endpoint docstrings
  - **Acceptance**: /docs shows complete API documentation with examples

- [ ] **T113** [P] [Docs] Create deployment runbook
  - **Size**: S (30 min)
  - **Files**: `docs/DEPLOYMENT.md`
  - **Sections**: Environment setup, deployment steps, rollback procedure, troubleshooting
  - **Acceptance**: Step-by-step deployment guide

- [ ] **T114** [P] [Docs] Document environment variables
  - **Size**: S (20 min)
  - **Files**: Update .env.example files with descriptions
  - **Acceptance**: All env vars documented with purpose and format

**Checkpoint**: ✅ Deployment complete - app live in production, comprehensive documentation

---

## Dependencies & Execution Order

### Phase Dependencies

```
Phase 0: Setup (T001-T010)
    ↓
Phase 1: Database (T011-T019)
    ↓
Phase 2: Auth Backend (T020-T033) ──┐
    ↓                                │
Phase 3: Task Backend (T034-T044)   │
    ↓                                ↓
    └──────> Phase 4: Frontend Auth (T045-T061)
                  ↓
             Phase 5: Frontend Tasks (T062-T076)
                  ↓
             Phase 6: UI Polish (T077-T085)
                  ↓
             Phase 7: Testing & QA (T086-T098)
                  ↓
             Phase 8: Deployment (T099-T114)
```

### Critical Path

Setup → Database → Auth Backend → Frontend Auth → Frontend Tasks → UI Polish → Testing → Deployment

### Parallel Opportunities

**Within Phases**:
- Phase 0: T002, T003, T005, T006, T007, T008, T009 can run in parallel
- Phase 1: T011, T012 (tests), T014, T015, T016 (models/schemas) can run in parallel after T013
- Phase 2: T020, T021, T022, T023 (tests) can run in parallel
- Phase 4: T045, T046, T047, T048 (tests) can run in parallel
- Phase 5: T062, T063, T064, T065, T066 (tests) can run in parallel
- Phase 6: T077-T084 can mostly run in parallel
- Phase 7: T086-T093, T096-T097 can run in parallel
- Phase 8: T099-T100, T109-T114 can run in parallel

**Between Phases**:
- Phase 3 (Task Backend) can start as soon as Phase 2 (Auth Backend) completes
- After Phase 3 completes, both Phase 4 and Phase 5 frontend work can proceed (though Phase 5 depends on Phase 4 for auth)

### TDD Workflow

**CRITICAL**: For every implementation task, the corresponding test task MUST be completed first and tests MUST fail before implementation begins.

Example sequence:
1. T011 (Write User model tests) → Tests FAIL
2. T014 (Implement User model) → Tests PASS
3. T012 (Write Task model tests) → Tests FAIL
4. T015 (Implement Task model) → Tests PASS

---

## Implementation Strategy

### MVP First (Fastest Path to Working Product)

1. **Phase 0**: Setup (required foundation)
2. **Phase 1**: Database (required for auth and tasks)
3. **Phase 2**: Auth Backend (users can register/login)
4. **Phase 4**: Frontend Auth (users can register/login via UI)
5. **Phase 3**: Task Backend (API ready for task CRUD)
6. **Phase 5**: Frontend Tasks (full task management UI)
7. **STOP and VALIDATE**: Test complete user journey
8. **Phase 6**: UI Polish (make it production-ready)
9. **Phase 7**: Testing & QA (ensure quality)
10. **Phase 8**: Deployment (go live)

### Incremental Delivery

- **Milestone 1** (Phases 0-2): Backend auth working → Test via /docs
- **Milestone 2** (Phase 4): Frontend auth working → Can register/login in browser
- **Milestone 3** (Phases 3, 5): Full CRUD → Complete todo app functional
- **Milestone 4** (Phase 6): Polished UI → Production-ready design
- **Milestone 5** (Phase 7): Tested → Quality assured, security validated
- **Milestone 6** (Phase 8): Deployed → Live in production

---

## Notes

- **[P]** = Parallel - tasks marked [P] within a phase can run simultaneously
- **Size**: S (< 1h), M (1-2h), L (2-4h), XL (4+ h)
- **TDD Mandatory**: Write tests first, ensure they fail, then implement
- **Commit Frequently**: After each completed task or logical group
- **Coverage Targets**: 80% backend, 70% frontend (enforced)
- **Stop at Checkpoints**: Validate functionality before proceeding
- **Constitution Compliance**: All tasks follow spec-driven, TDD, Claude-generated code principles

---

## Total Task Count: 114 tasks

**Estimated Total Time**: ~60-80 hours (with Claude Code generation, significantly faster than manual coding)

**By Phase**:
- Phase 0: 10 tasks (~4 hours)
- Phase 1: 9 tasks (~8 hours)
- Phase 2: 14 tasks (~12 hours)
- Phase 3: 11 tasks (~10 hours)
- Phase 4: 17 tasks (~12 hours)
- Phase 5: 15 tasks (~14 hours)
- Phase 6: 9 tasks (~6 hours)
- Phase 7: 13 tasks (~10 hours)
- Phase 8: 16 tasks (~6 hours)

**Constitution Compliance**: ✅ All tasks follow 100% Claude Code generation, TDD workflow, spec-driven development
