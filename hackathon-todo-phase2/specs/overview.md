# Todo Web Application - Phase 2 Overview

## Project Description

The Todo Web Application is a full-stack task management system that enables users to create, manage, and track their tasks through a modern web interface. This is Phase 2 of the Todo Console App project, transitioning from a command-line interface to a feature-rich web application.

## Vision

Build a secure, scalable, and user-friendly web application that provides:
- Seamless task management across devices
- Secure user authentication and data isolation
- Real-time, responsive user experience
- Professional UI/UX design
- Foundation for future advanced features

## Technology Stack

### Frontend
- **Framework**: Next.js 15 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Authentication**: Better Auth integration
- **State Management**: React hooks and Context API
- **Deployment**: Vercel

### Backend
- **Framework**: FastAPI (Python)
- **Language**: Python 3.11+
- **ORM**: SQLModel (combines SQLAlchemy + Pydantic)
- **Validation**: Pydantic models
- **Authentication**: JWT tokens via Better Auth
- **Deployment**: Railway or Render

### Database
- **Provider**: Neon (Serverless PostgreSQL)
- **ORM**: SQLModel
- **Migrations**: Alembic
- **Features**: Connection pooling, auto-scaling

## Phase 2 Objectives

### Core Features (MVP)
1. **User Authentication**
   - User registration and login
   - JWT-based session management
   - Protected routes and API endpoints
   - Secure password handling

2. **Task Management**
   - Create tasks with title and description
   - View all tasks for authenticated user
   - Update task details
   - Mark tasks as complete/incomplete
   - Delete tasks
   - Filter tasks by status

3. **User Interface**
   - Responsive design (mobile, tablet, desktop)
   - Clean, modern UI with Tailwind CSS
   - Intuitive task creation and editing
   - Real-time updates
   - Loading states and error handling

4. **Data Persistence**
   - PostgreSQL database via Neon
   - User-isolated data (users only see their tasks)
   - Proper data relationships and constraints
   - Optimized queries with indexes

### Non-Functional Requirements

#### Security
- All API endpoints require authentication (except login/register)
- Users can only access their own tasks
- Input validation on frontend and backend
- SQL injection prevention via ORM
- XSS prevention via React
- Secure password hashing
- HTTPS in production

#### Performance
- API response time < 200ms (p95)
- Page load < 3 seconds (First Contentful Paint)
- Database queries optimized with indexes
- Frontend code splitting and lazy loading

#### Scalability
- Serverless database (Neon) with auto-scaling
- Stateless backend for horizontal scaling
- Efficient database connection pooling
- CDN for static assets (Vercel)

#### User Experience
- Mobile-first responsive design
- WCAG 2.1 AA accessibility compliance
- Clear error messages
- Loading indicators
- Optimistic UI updates

## Architecture

### High-Level Architecture
```
┌─────────────┐
│   Browser   │
│  (Next.js)  │
└──────┬──────┘
       │ HTTPS
       ▼
┌─────────────┐
│   Vercel    │
│  (Frontend) │
└──────┬──────┘
       │ REST API
       ▼
┌─────────────┐
│  Railway/   │
│  Render     │
│ (FastAPI)   │
└──────┬──────┘
       │ SQL
       ▼
┌─────────────┐
│    Neon     │
│ (PostgreSQL)│
└─────────────┘
```

### Component Architecture

#### Frontend (Next.js)
```
app/
├── (auth)/
│   ├── login/
│   └── register/
├── (dashboard)/
│   ├── tasks/
│   └── profile/
├── api/           # API routes (Better Auth)
├── components/    # Reusable UI components
├── lib/           # Utilities and helpers
└── layout.tsx     # Root layout
```

#### Backend (FastAPI)
```
app/
├── api/
│   └── v1/
│       ├── tasks.py      # Task endpoints
│       └── auth.py       # Auth endpoints
├── models/
│   ├── task.py           # Task model
│   └── user.py           # User model
├── schemas/
│   ├── task.py           # Task schemas
│   └── user.py           # User schemas
├── services/
│   ├── task_service.py   # Business logic
│   └── auth_service.py   # Auth logic
└── main.py               # FastAPI app
```

## Data Model

### User
- id (UUID, primary key)
- email (string, unique)
- password_hash (string)
- name (string)
- created_at (timestamp)
- updated_at (timestamp)

### Task
- id (UUID, primary key)
- user_id (UUID, foreign key to User)
- title (string, 1-100 chars)
- description (string, max 500 chars)
- status (enum: pending, completed)
- created_at (timestamp)
- updated_at (timestamp)
- completed_at (timestamp, nullable)

## API Design

### Authentication
- `POST /api/v1/auth/register` - Create new user account
- `POST /api/v1/auth/login` - Authenticate and get JWT token
- `POST /api/v1/auth/logout` - Invalidate session
- `GET /api/v1/auth/me` - Get current user info

### Tasks
- `POST /api/v1/tasks` - Create new task
- `GET /api/v1/tasks` - List all tasks for current user
- `GET /api/v1/tasks/{id}` - Get specific task
- `PATCH /api/v1/tasks/{id}` - Update task
- `DELETE /api/v1/tasks/{id}` - Delete task
- `PATCH /api/v1/tasks/{id}/complete` - Mark task as complete

## Development Workflow

### Spec-Driven Development
1. Review specification: `@specs/features/[feature].md`
2. Reference API spec: `@specs/api/rest-endpoints.md`
3. Check database schema: `@specs/database/schema.md`
4. Review UI components: `@specs/ui/components.md`
5. Generate implementation code using Claude Code
6. Write tests based on spec requirements
7. Deploy and verify

### Using @ Notation
When working with Claude Code:
```
# Reference a spec file
@specs/features/task-crud.md

# Generate implementation
"Implement the task creation feature from @specs/features/task-crud.md"

# Reference API spec
"Create the API endpoints defined in @specs/api/rest-endpoints.md"

# Reference database schema
"Set up the database models from @specs/database/schema.md"
```

## Success Criteria

Phase 2 is complete when:
- [ ] Users can register and log in
- [ ] Users can create, read, update, and delete tasks
- [ ] Users can only access their own tasks
- [ ] Web UI is responsive and accessible
- [ ] All API endpoints are secured with JWT
- [ ] Database is properly configured with Neon
- [ ] Application is deployed and accessible
- [ ] All tests pass (80%+ coverage)
- [ ] Documentation is complete

## Timeline

### Week 1: Foundation
- Database setup (Neon)
- FastAPI backend scaffold
- User authentication
- Basic API endpoints

### Week 2: Frontend
- Next.js setup with Better Auth
- UI components
- Task CRUD interface
- API integration

### Week 3: Polish & Deploy
- Testing (unit + integration)
- Security review
- Performance optimization
- Documentation
- Deployment to production

## Next Steps

After Phase 2 completion, proceed to:
- **Phase 3**: Enhanced Features (categories, due dates, priorities)
- **Phase 4**: Premium Features (real-time, analytics, mobile app)

## References

- Configuration: `@.spec-kit/config.yaml`
- Features: `@specs/features/task-crud.md`
- API: `@specs/api/rest-endpoints.md`
- Database: `@specs/database/schema.md`
- UI: `@specs/ui/components.md`
- Claude Skills: `@.claude/skills/`
- Agent Definitions: `@.claude/agents/`
