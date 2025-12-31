# Database Schema Specification

**Created**: 2025-12-28
**Status**: Draft
**Database**: Neon Serverless PostgreSQL
**ORM**: SQLModel (SQLAlchemy + Pydantic)

## Overview

This document defines the complete database schema for the Todo Web Application Phase 2. The schema supports user authentication and task management with proper data isolation, referential integrity, and performance optimization.

## Database Provider

**Neon Serverless PostgreSQL**
- Version: PostgreSQL 16+
- Features: Auto-scaling, connection pooling, branching
- Region: Auto-selected based on deployment
- Connection: Encrypted TLS 1.3
- Backup: Automatic daily backups with point-in-time recovery

## Schema Design Principles

1. **Data Isolation**: Users can only access their own data via foreign key constraints
2. **Referential Integrity**: All relationships enforced at database level
3. **UUID Primary Keys**: Globally unique identifiers for distributed systems
4. **Timestamps**: Automatic tracking of creation and modification times
5. **Indexes**: Strategic indexing for query performance
6. **Constraints**: Business rules enforced at database level
7. **No Soft Deletes (Phase 2)**: Hard deletes for simplicity; soft deletes in future phases

## Tables

### Users Table

Stores user account information and authentication credentials.

```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE users (
    -- Primary Key
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    -- Authentication
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,

    -- Profile
    name VARCHAR(100) NOT NULL,

    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW() NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW() NOT NULL,

    -- Constraints
    CONSTRAINT email_format CHECK (email ~* '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'),
    CONSTRAINT email_lowercase CHECK (email = LOWER(email)),
    CONSTRAINT name_not_empty CHECK (LENGTH(TRIM(name)) > 0),
    CONSTRAINT password_hash_not_empty CHECK (LENGTH(password_hash) > 0)
);

-- Indexes for performance
CREATE UNIQUE INDEX idx_users_email ON users(LOWER(email));
CREATE INDEX idx_users_created_at ON users(created_at DESC);

-- Comments
COMMENT ON TABLE users IS 'User accounts with authentication credentials';
COMMENT ON COLUMN users.id IS 'Unique user identifier (UUID v4)';
COMMENT ON COLUMN users.email IS 'Unique email address (lowercase, RFC 5322 format)';
COMMENT ON COLUMN users.password_hash IS 'Bcrypt hashed password (never plain text)';
COMMENT ON COLUMN users.name IS 'User display name (1-100 characters)';
COMMENT ON COLUMN users.created_at IS 'Account creation timestamp (UTC)';
COMMENT ON COLUMN users.updated_at IS 'Last account update timestamp (UTC)';
```

**Field Specifications:**

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | Globally unique user identifier |
| email | VARCHAR(255) | UNIQUE, NOT NULL | User email (lowercase, validated format) |
| password_hash | VARCHAR(255) | NOT NULL | Bcrypt hash of password (12+ rounds) |
| name | VARCHAR(100) | NOT NULL | User display name (trimmed, non-empty) |
| created_at | TIMESTAMP WITH TIME ZONE | NOT NULL, DEFAULT NOW() | Account creation time (UTC) |
| updated_at | TIMESTAMP WITH TIME ZONE | NOT NULL, DEFAULT NOW() | Last modification time (UTC) |

**Business Rules:**
- Email must be valid RFC 5322 format
- Email must be unique across all users
- Email is stored in lowercase for case-insensitive matching
- Password is never stored in plain text (bcrypt hashed)
- Name must not be empty after trimming whitespace
- Timestamps are in UTC timezone

---

### Tasks Table

Stores todo tasks with ownership, status, and timestamps.

```sql
CREATE TYPE task_status AS ENUM ('pending', 'completed');

CREATE TABLE tasks (
    -- Primary Key
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    -- Foreign Key
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,

    -- Task Data
    title VARCHAR(100) NOT NULL,
    description TEXT DEFAULT '' NOT NULL,
    status task_status DEFAULT 'pending' NOT NULL,

    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW() NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW() NOT NULL,
    completed_at TIMESTAMP WITH TIME ZONE,

    -- Constraints
    CONSTRAINT title_not_empty CHECK (LENGTH(TRIM(title)) > 0),
    CONSTRAINT title_max_length CHECK (LENGTH(title) <= 100),
    CONSTRAINT description_max_length CHECK (LENGTH(description) <= 500),
    CONSTRAINT completed_at_when_completed CHECK (
        (status = 'completed' AND completed_at IS NOT NULL) OR
        (status = 'pending' AND completed_at IS NULL)
    )
);

-- Indexes for performance
CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_tasks_status ON tasks(status);
CREATE INDEX idx_tasks_created_at ON tasks(created_at DESC);
CREATE INDEX idx_tasks_user_status ON tasks(user_id, status);
CREATE INDEX idx_tasks_user_created ON tasks(user_id, created_at DESC);

-- Comments
COMMENT ON TABLE tasks IS 'User todo tasks with status tracking';
COMMENT ON COLUMN tasks.id IS 'Unique task identifier (UUID v4)';
COMMENT ON COLUMN tasks.user_id IS 'Owner user ID (foreign key to users.id)';
COMMENT ON COLUMN tasks.title IS 'Task title (1-100 characters, required)';
COMMENT ON COLUMN tasks.description IS 'Task description (max 500 characters, optional)';
COMMENT ON COLUMN tasks.status IS 'Task status (pending or completed)';
COMMENT ON COLUMN tasks.created_at IS 'Task creation timestamp (UTC)';
COMMENT ON COLUMN tasks.updated_at IS 'Last task update timestamp (UTC)';
COMMENT ON COLUMN tasks.completed_at IS 'Task completion timestamp (UTC, null if pending)';
```

**Field Specifications:**

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | Globally unique task identifier |
| user_id | UUID | FOREIGN KEY, NOT NULL, CASCADE DELETE | Owner user reference |
| title | VARCHAR(100) | NOT NULL | Task title (trimmed, 1-100 chars) |
| description | TEXT | NOT NULL, DEFAULT '' | Task description (max 500 chars) |
| status | task_status | NOT NULL, DEFAULT 'pending' | Task status (enum) |
| created_at | TIMESTAMP WITH TIME ZONE | NOT NULL, DEFAULT NOW() | Task creation time (UTC) |
| updated_at | TIMESTAMP WITH TIME ZONE | NOT NULL, DEFAULT NOW() | Last modification time (UTC) |
| completed_at | TIMESTAMP WITH TIME ZONE | NULLABLE | Completion time (UTC, null if pending) |

**Business Rules:**
- Title must not be empty after trimming whitespace
- Title maximum length is 100 characters
- Description maximum length is 500 characters
- Status must be either 'pending' or 'completed'
- When status is 'completed', completed_at must be set
- When status is 'pending', completed_at must be null
- Tasks are cascade deleted when user is deleted
- All timestamps are in UTC timezone

---

## Relationships

### User → Tasks (One-to-Many)

```sql
-- Relationship definition (already in tasks table)
user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE
```

**Characteristics:**
- One user can have many tasks (0..*)
- Each task belongs to exactly one user (1)
- When user is deleted, all their tasks are deleted (CASCADE)
- Foreign key enforced at database level
- Index on user_id for fast task retrieval

**Query Examples:**

```sql
-- Get all tasks for a user
SELECT * FROM tasks WHERE user_id = 'user-uuid' ORDER BY created_at DESC;

-- Get pending tasks for a user
SELECT * FROM tasks WHERE user_id = 'user-uuid' AND status = 'pending';

-- Get completed tasks for a user
SELECT * FROM tasks WHERE user_id = 'user-uuid' AND status = 'completed';

-- Count tasks by status for a user
SELECT status, COUNT(*) FROM tasks
WHERE user_id = 'user-uuid'
GROUP BY status;
```

---

## Indexes

Strategic indexes for query performance optimization.

### Users Table Indexes

```sql
-- Primary key index (automatic)
CREATE UNIQUE INDEX users_pkey ON users(id);

-- Email uniqueness and lookup (case-insensitive)
CREATE UNIQUE INDEX idx_users_email ON users(LOWER(email));

-- Recent users sorting
CREATE INDEX idx_users_created_at ON users(created_at DESC);
```

**Purpose:**
- `users_pkey`: Fast user lookup by ID (automatic from PRIMARY KEY)
- `idx_users_email`: Unique constraint + fast email lookup (case-insensitive)
- `idx_users_created_at`: Sort users by registration date

### Tasks Table Indexes

```sql
-- Primary key index (automatic)
CREATE UNIQUE INDEX tasks_pkey ON tasks(id);

-- User's tasks retrieval
CREATE INDEX idx_tasks_user_id ON tasks(user_id);

-- Filter by status
CREATE INDEX idx_tasks_status ON tasks(status);

-- Sort by creation date
CREATE INDEX idx_tasks_created_at ON tasks(created_at DESC);

-- Composite: User's tasks by status
CREATE INDEX idx_tasks_user_status ON tasks(user_id, status);

-- Composite: User's tasks sorted by creation date
CREATE INDEX idx_tasks_user_created ON tasks(user_id, created_at DESC);
```

**Purpose:**
- `tasks_pkey`: Fast task lookup by ID (automatic from PRIMARY KEY)
- `idx_tasks_user_id`: Get all tasks for a user (FK index)
- `idx_tasks_status`: Filter tasks by status globally
- `idx_tasks_created_at`: Sort all tasks by date
- `idx_tasks_user_status`: Get user's tasks filtered by status (compound)
- `idx_tasks_user_created`: Get user's tasks sorted by date (compound)

**Query Optimization:**
- User's pending tasks: Uses `idx_tasks_user_status`
- User's recent tasks: Uses `idx_tasks_user_created`
- Single task lookup: Uses `tasks_pkey`

---

## Triggers

Automatic timestamp updates for data consistency.

### Updated At Trigger Function

```sql
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

COMMENT ON FUNCTION update_updated_at_column() IS
'Automatically updates updated_at timestamp on row modification';
```

### Users Table Trigger

```sql
CREATE TRIGGER update_users_updated_at
BEFORE UPDATE ON users
FOR EACH ROW
EXECUTE FUNCTION update_updated_at_column();

COMMENT ON TRIGGER update_users_updated_at ON users IS
'Updates users.updated_at timestamp automatically on every UPDATE';
```

### Tasks Table Trigger

```sql
CREATE TRIGGER update_tasks_updated_at
BEFORE UPDATE ON tasks
FOR EACH ROW
EXECUTE FUNCTION update_updated_at_column();

COMMENT ON TRIGGER update_tasks_updated_at ON tasks IS
'Updates tasks.updated_at timestamp automatically on every UPDATE';
```

**Behavior:**
- Triggers fire BEFORE UPDATE operations
- Automatically sets updated_at to current timestamp (NOW())
- Applies to every row update
- Ensures updated_at is always accurate without application code

---

## SQLModel Definitions

Python/SQLModel representations of the database schema.

### User Model

```python
from sqlmodel import Field, SQLModel, Relationship
from typing import Optional, List
from datetime import datetime
from uuid import UUID, uuid4
import re

def validate_email(email: str) -> str:
    """Validate and normalize email"""
    email = email.lower().strip()
    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
    if not re.match(pattern, email):
        raise ValueError("Invalid email format")
    return email

class User(SQLModel, table=True):
    __tablename__ = "users"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    email: str = Field(max_length=255, unique=True, index=True, sa_column_kwargs={"nullable": False})
    password_hash: str = Field(max_length=255, sa_column_kwargs={"nullable": False})
    name: str = Field(min_length=1, max_length=100, sa_column_kwargs={"nullable": False})
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"nullable": False})
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"nullable": False})

    # Relationships
    tasks: List["Task"] = Relationship(back_populates="user", cascade_delete=True)

    def __repr__(self) -> str:
        return f"User(id={self.id}, email={self.email}, name={self.name})"
```

### Task Model

```python
from sqlmodel import Field, SQLModel, Relationship
from typing import Optional
from datetime import datetime
from uuid import UUID, uuid4
from enum import Enum

class TaskStatus(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"

class Task(SQLModel, table=True):
    __tablename__ = "tasks"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="users.id", nullable=False, index=True)
    title: str = Field(min_length=1, max_length=100, sa_column_kwargs={"nullable": False})
    description: str = Field(default="", max_length=500, sa_column_kwargs={"nullable": False})
    status: TaskStatus = Field(default=TaskStatus.PENDING, sa_column_kwargs={"nullable": False})
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"nullable": False})
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"nullable": False})
    completed_at: Optional[datetime] = Field(default=None, nullable=True)

    # Relationships
    user: User = Relationship(back_populates="tasks")

    def __repr__(self) -> str:
        return f"Task(id={self.id}, title={self.title}, status={self.status})"
```

---

## Database Migrations (Alembic)

### Initial Migration

```python
"""Initial schema with users and tasks

Revision ID: 001_initial_schema
Revises:
Create Date: 2025-12-28

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = '001_initial_schema'
down_revision = None
branch_labels = None
depends_on = None

def upgrade() -> None:
    # Enable UUID extension
    op.execute('CREATE EXTENSION IF NOT EXISTS "uuid-ossp"')

    # Create task_status enum
    task_status = postgresql.ENUM('pending', 'completed', name='task_status')
    task_status.create(op.get_bind())

    # Create users table
    op.create_table(
        'users',
        sa.Column('id', postgresql.UUID(), server_default=sa.text('uuid_generate_v4()'), nullable=False),
        sa.Column('email', sa.VARCHAR(255), nullable=False),
        sa.Column('password_hash', sa.VARCHAR(255), nullable=False),
        sa.Column('name', sa.VARCHAR(100), nullable=False),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('NOW()'), nullable=False),
        sa.Column('updated_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('NOW()'), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email'),
        sa.CheckConstraint("email ~* '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'", name='email_format'),
        sa.CheckConstraint('email = LOWER(email)', name='email_lowercase'),
        sa.CheckConstraint('LENGTH(TRIM(name)) > 0', name='name_not_empty'),
        sa.CheckConstraint('LENGTH(password_hash) > 0', name='password_hash_not_empty')
    )

    # Create tasks table
    op.create_table(
        'tasks',
        sa.Column('id', postgresql.UUID(), server_default=sa.text('uuid_generate_v4()'), nullable=False),
        sa.Column('user_id', postgresql.UUID(), nullable=False),
        sa.Column('title', sa.VARCHAR(100), nullable=False),
        sa.Column('description', sa.TEXT(), server_default='', nullable=False),
        sa.Column('status', task_status, server_default='pending', nullable=False),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('NOW()'), nullable=False),
        sa.Column('updated_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('NOW()'), nullable=False),
        sa.Column('completed_at', sa.TIMESTAMP(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
        sa.CheckConstraint('LENGTH(TRIM(title)) > 0', name='title_not_empty'),
        sa.CheckConstraint('LENGTH(title) <= 100', name='title_max_length'),
        sa.CheckConstraint('LENGTH(description) <= 500', name='description_max_length'),
        sa.CheckConstraint(
            "(status = 'completed' AND completed_at IS NOT NULL) OR (status = 'pending' AND completed_at IS NULL)",
            name='completed_at_when_completed'
        )
    )

    # Create indexes
    op.create_index('idx_users_email', 'users', [sa.text('LOWER(email)')], unique=True)
    op.create_index('idx_users_created_at', 'users', ['created_at'], postgresql_using='btree', postgresql_ops={'created_at': 'DESC'})

    op.create_index('idx_tasks_user_id', 'tasks', ['user_id'])
    op.create_index('idx_tasks_status', 'tasks', ['status'])
    op.create_index('idx_tasks_created_at', 'tasks', ['created_at'], postgresql_using='btree', postgresql_ops={'created_at': 'DESC'})
    op.create_index('idx_tasks_user_status', 'tasks', ['user_id', 'status'])
    op.create_index('idx_tasks_user_created', 'tasks', ['user_id', 'created_at'], postgresql_using='btree', postgresql_ops={'created_at': 'DESC'})

    # Create triggers
    op.execute("""
        CREATE OR REPLACE FUNCTION update_updated_at_column()
        RETURNS TRIGGER AS $$
        BEGIN
            NEW.updated_at = NOW();
            RETURN NEW;
        END;
        $$ LANGUAGE plpgsql;
    """)

    op.execute("""
        CREATE TRIGGER update_users_updated_at
        BEFORE UPDATE ON users
        FOR EACH ROW
        EXECUTE FUNCTION update_updated_at_column();
    """)

    op.execute("""
        CREATE TRIGGER update_tasks_updated_at
        BEFORE UPDATE ON tasks
        FOR EACH ROW
        EXECUTE FUNCTION update_updated_at_column();
    """)

def downgrade() -> None:
    # Drop triggers
    op.execute('DROP TRIGGER IF EXISTS update_tasks_updated_at ON tasks')
    op.execute('DROP TRIGGER IF EXISTS update_users_updated_at ON users')
    op.execute('DROP FUNCTION IF EXISTS update_updated_at_column()')

    # Drop indexes
    op.drop_index('idx_tasks_user_created', 'tasks')
    op.drop_index('idx_tasks_user_status', 'tasks')
    op.drop_index('idx_tasks_created_at', 'tasks')
    op.drop_index('idx_tasks_status', 'tasks')
    op.drop_index('idx_tasks_user_id', 'tasks')
    op.drop_index('idx_users_created_at', 'users')
    op.drop_index('idx_users_email', 'users')

    # Drop tables
    op.drop_table('tasks')
    op.drop_table('users')

    # Drop enum
    sa.Enum(name='task_status').drop(op.get_bind())
```

---

## Database Configuration

### Environment Variables

```bash
# .env
DATABASE_URL=postgresql://user:password@neon-host.neon.tech:5432/database?sslmode=require
DATABASE_POOL_SIZE=20
DATABASE_POOL_MAX_OVERFLOW=10
DATABASE_POOL_TIMEOUT=30
DATABASE_ECHO_SQL=false  # Set to true for SQL logging in development
```

### Connection Pool Settings

```python
from sqlmodel import create_engine
from sqlalchemy.pool import NullPool, QueuePool

# Development (with connection pooling)
engine = create_engine(
    DATABASE_URL,
    echo=False,  # Set to True for SQL logging
    pool_size=5,  # Minimum connections
    max_overflow=10,  # Maximum connections
    pool_timeout=30,  # Connection timeout (seconds)
    pool_pre_ping=True,  # Verify connections before use
    pool_recycle=3600  # Recycle connections after 1 hour
)

# Production (Neon serverless with optimized pooling)
engine = create_engine(
    DATABASE_URL,
    echo=False,
    pool_size=20,
    max_overflow=10,
    pool_timeout=30,
    pool_pre_ping=True,
    pool_recycle=300  # Recycle more frequently for serverless
)
```

---

## Data Validation Rules

### Email Validation
- Format: RFC 5322 compliant (validated by regex)
- Case: Stored in lowercase
- Uniqueness: Enforced at database level
- Maximum length: 255 characters

### Password
- Storage: Never stored in plain text
- Hashing: Bcrypt with 12+ rounds
- Validation: Minimum 8 characters (enforced at application level)
- Database: Stores only the hash (max 255 chars)

### Task Title
- Required: Cannot be empty after trimming
- Minimum length: 1 character
- Maximum length: 100 characters
- Trimming: Whitespace removed before storage

### Task Description
- Optional: Can be empty string
- Maximum length: 500 characters
- Default: Empty string ('')
- Trimming: Whitespace removed before storage

### Task Status
- Values: 'pending' or 'completed' (enum)
- Default: 'pending'
- Constraint: completed_at must align with status

### Timestamps
- Format: TIMESTAMP WITH TIME ZONE (UTC)
- Precision: Microseconds
- Auto-set: created_at, updated_at (on insert)
- Auto-update: updated_at (on update via trigger)

---

## Performance Considerations

### Query Optimization
1. **User's Tasks**: Index `idx_tasks_user_created` for fast retrieval
2. **Filtered Tasks**: Index `idx_tasks_user_status` for status filtering
3. **Email Lookup**: Unique index on `LOWER(email)` for case-insensitive search
4. **Cascade Deletes**: Automatic cleanup when user is deleted

### Connection Pooling
- Minimum pool size: 5 (development), 20 (production)
- Maximum overflow: 10
- Timeout: 30 seconds
- Pre-ping: Enabled (verify connections before use)
- Recycle: 1 hour (development), 5 minutes (production for serverless)

### Neon Serverless Optimizations
- Auto-scaling based on load
- Automatic suspend during inactivity
- Branch databases for development/testing
- Connection pooling handled by Neon

---

## Security Considerations

1. **Password Security**: Never store plain text passwords; use bcrypt
2. **SQL Injection**: Prevented by SQLModel ORM parameterization
3. **Data Isolation**: Foreign keys enforce user ownership
4. **Cascade Deletes**: User deletion removes all related tasks
5. **TLS Encryption**: All connections use TLS 1.3
6. **Connection String**: Never commit DATABASE_URL to version control

---

## Testing Data

### Sample Users

```sql
-- Sample user (password: "password123")
INSERT INTO users (email, password_hash, name) VALUES
('john@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYq.dcy2lqO', 'John Doe'),
('jane@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYq.dcy2lqO', 'Jane Smith');
```

### Sample Tasks

```sql
-- Sample tasks for john@example.com
INSERT INTO tasks (user_id, title, description, status) VALUES
((SELECT id FROM users WHERE email = 'john@example.com'), 'Buy groceries', 'Milk, eggs, bread', 'pending'),
((SELECT id FROM users WHERE email = 'john@example.com'), 'Finish project', 'Complete Phase 2 implementation', 'completed');

-- Update completed task
UPDATE tasks SET completed_at = NOW() WHERE status = 'completed';
```

---

## References

- Neon Documentation: https://neon.tech/docs
- SQLModel Documentation: https://sqlmodel.tiangolo.com
- Alembic Documentation: https://alembic.sqlalchemy.org
- PostgreSQL 16 Documentation: https://www.postgresql.org/docs/16/
- Constitution: `@.specify/memory/constitution.md`
- Authentication Spec: `@specs/features/authentication.md`
- Task CRUD Spec: `@specs/features/task-crud.md`
- API Spec: `@specs/api/rest-endpoints.md`
