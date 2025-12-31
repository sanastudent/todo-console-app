# Todo Evolution - Phase 2 Web Application Constitution

## Core Principles

### I. Claude-First Development (NON-NEGOTIABLE)
Zero manual coding allowed. All implementation must be generated via Claude Code using spec-driven development methodology. This ensures:
- Consistent code quality across the entire application
- Complete traceability from specification to implementation
- Reproducible development process
- AI-native development workflow optimization

### II. Spec-Driven Architecture
Every feature begins with a complete specification before implementation:
- Requirements documented in `specs/<feature>/spec.md`
- Architecture decisions in `specs/<feature>/plan.md`
- Testable tasks breakdown in `specs/<feature>/tasks.md`
- All specs must be user-approved before code generation
- No implementation without corresponding specification

### III. Test-Driven Development (NON-NEGOTIABLE)
TDD is mandatory for all features and components:
- Tests written and approved BEFORE implementation
- Red-Green-Refactor cycle strictly enforced
- Test coverage requirements: minimum 80% for backend, 70% for frontend
- Integration tests required for API endpoints
- E2E tests required for critical user flows (authentication, CRUD operations)
- Tests must fail initially, then pass after implementation

### IV. Full-Stack Type Safety
Strong typing enforced across the entire stack:
- TypeScript for all frontend code (strict mode enabled)
- Python type hints for all backend code (mypy strict mode)
- SQLModel for type-safe database models
- Shared type definitions for API contracts
- No `any` types in TypeScript without explicit justification
- Pydantic models for all API request/response validation

### V. Security-First Design
Security is non-negotiable and built into every layer:
- JWT authentication with secure token handling
- Input validation on all API endpoints using Pydantic
- SQL injection prevention via SQLModel parameterization
- XSS prevention through React's built-in escaping and CSP headers
- CORS properly configured for production
- Environment variables for all secrets (never committed)
- Password hashing with bcrypt (minimum 12 rounds)
- Rate limiting on authentication endpoints
- HTTPS enforced in production

### VI. Database as Single Source of Truth
Neon PostgreSQL serves as the authoritative data store:
- All data persisted to database (no in-memory state)
- Migrations tracked and versioned using Alembic
- Database schema matches SQLModel definitions exactly
- No direct SQL queries; use SQLModel ORM exclusively
- Indexes required for frequently queried fields
- Foreign key constraints enforced at database level
- Soft deletes preferred over hard deletes for audit trail

### VII. API Contract Compliance
REST API must strictly follow the 6-endpoint specification:
1. `POST /api/auth/register` - User registration
2. `POST /api/auth/login` - User authentication
3. `GET /api/tasks` - List all tasks (authenticated)
4. `POST /api/tasks` - Create task (authenticated)
5. `PUT /api/tasks/{id}` - Update task (authenticated)
6. `DELETE /api/tasks/{id}` - Delete task (authenticated)

All endpoints must:
- Return consistent JSON response format
- Include proper HTTP status codes
- Validate request bodies
- Handle errors gracefully
- Include authentication where specified

### VIII. Responsive Design Standards
Frontend must work seamlessly across devices:
- Mobile-first approach using Tailwind CSS
- Breakpoints: mobile (default), tablet (768px), desktop (1024px)
- Touch-friendly UI elements (minimum 44x44px tap targets)
- Progressive enhancement (works without JavaScript for core content)
- Accessible to WCAG 2.1 AA standards
- Loading states for all async operations
- Optimistic UI updates where appropriate

## Technology Stack Requirements

### Frontend Stack
- **Framework**: Next.js 16+ with App Router (file-based routing)
- **Language**: TypeScript 5.0+ with strict mode
- **Styling**: Tailwind CSS 4.0+ (utility-first, no custom CSS without justification)
- **Authentication**: Better Auth with JWT token management
- **State Management**: React hooks + Context API (no Redux unless justified)
- **HTTP Client**: fetch API with custom wrapper for error handling
- **Testing**: Vitest + React Testing Library + Playwright E2E

### Backend Stack
- **Framework**: FastAPI 0.100+ (async/await throughout)
- **Language**: Python 3.13+ with type hints
- **ORM**: SQLModel (combines SQLAlchemy + Pydantic)
- **Validation**: Pydantic v2 for all request/response models
- **Authentication**: JWT with python-jose, bcrypt for password hashing
- **Database Driver**: asyncpg for async PostgreSQL operations
- **Testing**: pytest + pytest-asyncio + httpx for API tests

### Database & Infrastructure
- **Database**: Neon Serverless PostgreSQL (connection pooling enabled)
- **Migrations**: Alembic for schema versioning
- **Environment Management**: python-dotenv, separate .env files per environment
- **Development**: Docker Compose for local stack orchestration
- **Version Control**: Git with conventional commits

## Phase 2 Scope Boundaries

### In Scope - Must Implement
1. **User Authentication**
   - User registration with email/password
   - Login with JWT token generation
   - Token validation middleware
   - Logout (token invalidation client-side)

2. **Task CRUD Operations**
   - Create tasks with title, description, status
   - Read/list all tasks for authenticated user
   - Update task fields (title, description, status)
   - Delete tasks (soft delete with deleted_at timestamp)

3. **Database Persistence**
   - User table (id, email, password_hash, created_at)
   - Task table (id, user_id, title, description, status, created_at, updated_at, deleted_at)
   - Proper indexes on user_id and email fields
   - Foreign key relationships enforced

4. **Web Interface**
   - Landing page with login/register forms
   - Dashboard showing task list
   - Task creation form
   - Inline task editing
   - Task deletion with confirmation
   - Responsive layout for mobile/tablet/desktop

5. **REST API**
   - All 6 endpoints from specification
   - OpenAPI/Swagger documentation auto-generated
   - Consistent error response format
   - Request validation
   - Authentication middleware

### Out of Scope - Explicitly Excluded
- AI Chatbot features (Phase 3)
- Kubernetes deployment (Phase 4)
- Real-time collaboration/WebSockets
- Task sharing between users
- Task categories/tags/labels
- File attachments
- Task comments
- Email notifications
- OAuth providers (Google, GitHub, etc.)
- Task due dates/reminders
- Task priorities/ordering beyond creation time
- Search/filtering beyond basic list
- Pagination (implement in future if needed)

## Quality Standards

### Code Quality
- **Linting**: ESLint for TypeScript, Ruff for Python (zero warnings allowed)
- **Formatting**: Prettier for TypeScript, Black for Python (auto-format on save)
- **Type Coverage**: 100% for new code (no implicit any, strict mypy)
- **Complexity**: Maximum cyclomatic complexity of 10 per function
- **Function Length**: Maximum 50 lines per function (excluding tests)
- **Documentation**: Docstrings for all public functions (Google style)

### Testing Standards
- **Unit Tests**: All business logic functions must have unit tests
- **Integration Tests**: All API endpoints must have integration tests
- **E2E Tests**: Critical user flows (register, login, CRUD) must have E2E tests
- **Test Coverage**: Minimum 80% backend, 70% frontend
- **Test Speed**: Unit tests < 100ms each, integration tests < 1s each
- **Test Isolation**: No shared state between tests, use fixtures/factories
- **Test Data**: Use factories (factory-boy for Python, faker for data generation)

### Performance Standards
- **API Response Time**: p95 < 200ms for CRUD operations, < 500ms for authentication
- **Frontend Load Time**: First Contentful Paint < 1.5s, Time to Interactive < 3s
- **Database Queries**: N+1 queries forbidden (use eager loading)
- **Bundle Size**: Initial JavaScript bundle < 200KB gzipped
- **Database Connection Pool**: Max 20 connections, min 5 connections

### Security Standards
- **Authentication**: JWT with 15-minute expiry, refresh token rotation
- **Password Policy**: Minimum 8 characters, validated on both client and server
- **Rate Limiting**: 5 requests/minute for auth endpoints, 100/minute for CRUD
- **HTTPS**: Enforced in production, HSTS headers enabled
- **CORS**: Whitelist specific origins, no wildcard in production
- **SQL Injection**: Prevented via ORM parameterization (no raw queries)
- **XSS**: Prevented via React escaping + Content Security Policy
- **Secrets**: Never committed; use .env files with .gitignore

### Documentation Standards
- **README**: Setup instructions, architecture overview, API documentation
- **API Docs**: Auto-generated OpenAPI spec, examples for each endpoint
- **Code Comments**: Explain WHY not WHAT, document complex business logic
- **ADRs**: Architectural Decision Records for significant design choices
- **PHRs**: Prompt History Records for all Claude Code interactions
- **Changelog**: Track all feature additions and breaking changes

## Development Workflow

### Spec-Driven Development Process
1. **Specification Phase**
   - Write feature spec in `specs/<feature>/spec.md`
   - Define acceptance criteria and user stories
   - Get user approval via `/sp.specify`

2. **Planning Phase**
   - Create architectural plan in `specs/<feature>/plan.md`
   - Document technology choices and design decisions
   - Create ADRs for significant decisions via `/sp.adr`
   - Get user approval via `/sp.plan`

3. **Task Breakdown Phase**
   - Break down into testable tasks in `specs/<feature>/tasks.md`
   - Define test cases for each task
   - Estimate complexity (S/M/L)
   - Get user approval via `/sp.tasks`

4. **Implementation Phase (Red-Green-Refactor)**
   - **Red**: Write failing tests first
   - **Green**: Generate minimal code via Claude Code to pass tests
   - **Refactor**: Improve code while keeping tests green
   - Commit after each task completion

5. **Quality Validation Phase**
   - Run full test suite (unit + integration + E2E)
   - Run linters and type checkers
   - Check test coverage thresholds
   - Security scan for common vulnerabilities
   - Performance profiling for critical paths

6. **Documentation Phase**
   - Update API documentation
   - Update README if needed
   - Create PHR via `/sp.phr`
   - Commit all documentation updates

### Git Workflow
- **Branching**: feature branches from main (`feature/<feature-name>`)
- **Commits**: Conventional commits (feat:, fix:, test:, docs:, refactor:)
- **Commit Frequency**: After each completed task (small, atomic commits)
- **Pull Requests**: Required for all changes, include checklist
- **PR Description**: Link to spec, list changes, include test results
- **Review**: Self-review via `/sp.checklist` before merging

## Reusable Intelligence from Phase 1

### Extended Agents
Adapt these Phase 1 agents for web context:
- **todo-project-orchestrator**: Coordinate full-stack development
- **spec-designer**: Design web API and UI specifications
- **code-generator**: Generate Next.js and FastAPI code
- **quality-validator**: Validate across frontend + backend + database
- **documentor**: Document API contracts and component usage

### Extended Skills
Adapt these Phase 1 skills for web CRUD:
- **add-task**: POST /api/tasks endpoint + UI form
- **list-tasks**: GET /api/tasks endpoint + UI list component
- **complete-task**: PUT /api/tasks/{id} with status update
- **delete-task**: DELETE /api/tasks/{id} endpoint + UI confirmation
- **edit-task**: PUT /api/tasks/{id} endpoint + inline editing UI

### Validation Patterns
Extend Phase 1 validation for web:
- Input validation: Pydantic models (backend) + Zod schemas (frontend)
- Business rules: User can only access their own tasks
- Error handling: Consistent error response format across API
- State management: Optimistic updates with rollback on error

## Governance

### Constitution Authority
- This Constitution supersedes all other development practices
- All PRs must reference compliance with relevant principles
- Violations must be justified in ADR or rejected
- Amendments require user approval and version increment

### Compliance Checks
Every PR must verify:
- [ ] All code generated by Claude Code (no manual edits)
- [ ] Specification exists and approved before implementation
- [ ] Tests written before implementation (TDD)
- [ ] All tests passing (unit + integration + E2E)
- [ ] Type checking passes (TypeScript strict, mypy strict)
- [ ] Linting passes (zero warnings)
- [ ] Security scan passes (no high/critical vulnerabilities)
- [ ] Test coverage meets thresholds (80% backend, 70% frontend)
- [ ] API contracts match specification
- [ ] Documentation updated (README, API docs, PHR)
- [ ] No secrets committed (.env in .gitignore)

### Amendment Process
1. Propose change in ADR format
2. Discuss trade-offs and alternatives
3. Get user approval
4. Update Constitution with version increment
5. Create migration plan if needed
6. Update all affected specs and code
7. Document in changelog

### Runtime Guidance
For detailed development guidance, see:
- `hackathon-todo-phase2/CLAUDE.md` - Claude Code agent rules
- `specs/overview.md` - Project overview and architecture
- `.specify/templates/` - Spec-Kit Plus templates

**Version**: 1.0.0 | **Ratified**: 2025-12-28 | **Last Amended**: 2025-12-28
