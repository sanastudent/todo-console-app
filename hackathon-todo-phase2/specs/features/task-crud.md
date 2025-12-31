# Feature Specification: Task CRUD Operations

## Overview

This specification defines the task Create, Read, Update, and Delete (CRUD) operations for the Todo Web Application. All operations require user authentication and enforce user data isolation.

## User Stories

### US-001: Create Task
**As a** logged-in user
**I want to** create a new task with a title and optional description
**So that** I can track things I need to do

**Acceptance Criteria:**
- User must be authenticated to create tasks
- Task title is required (1-100 characters)
- Task description is optional (max 500 characters)
- New tasks default to "pending" status
- Task is associated with the current user
- Success confirmation is displayed
- Task appears immediately in task list

### US-002: View Tasks
**As a** logged-in user
**I want to** view all my tasks
**So that** I can see what I need to do

**Acceptance Criteria:**
- User must be authenticated to view tasks
- Only tasks belonging to the current user are visible
- Tasks display: title, description, status, created date
- Empty state shown when user has no tasks
- Tasks can be filtered by status (all/pending/completed)
- Tasks are sorted by created date (newest first)

### US-003: Update Task
**As a** logged-in user
**I want to** edit my task's title and description
**So that** I can correct mistakes or add more details

**Acceptance Criteria:**
- User must be authenticated to update tasks
- User can only update their own tasks
- Title and description follow same validation as create
- Changes are saved immediately
- Success confirmation is displayed
- Updated task reflects changes in real-time

### US-004: Complete Task
**As a** logged-in user
**I want to** mark a task as complete
**So that** I can track my progress

**Acceptance Criteria:**
- User must be authenticated to complete tasks
- User can only complete their own tasks
- Task status changes from "pending" to "completed"
- Completion timestamp is recorded
- Visual indication shows task is completed
- User can un-complete a task (toggle back to pending)

### US-005: Delete Task
**As a** logged-in user
**I want to** delete a task
**So that** I can remove tasks I no longer need

**Acceptance Criteria:**
- User must be authenticated to delete tasks
- User can only delete their own tasks
- Confirmation dialog appears before deletion
- Task is permanently removed from database
- Success confirmation is displayed
- Task disappears from task list immediately

## Functional Requirements

### FR-001: Authentication Required
**Priority:** High
**Description:** All task operations require valid JWT authentication

**Requirements:**
- Every API request must include valid JWT token in Authorization header
- Expired tokens are rejected with 401 Unauthorized
- Invalid tokens are rejected with 401 Unauthorized
- Missing tokens are rejected with 401 Unauthorized

### FR-002: Data Isolation
**Priority:** High (Security Critical)
**Description:** Users can only access their own tasks

**Requirements:**
- Tasks are filtered by user_id from JWT token
- Attempting to access another user's task returns 404 Not Found
- User ID cannot be spoofed or modified in requests
- Database queries include user_id constraint

### FR-003: Task Creation
**Priority:** High
**Description:** Create new tasks with validation

**Requirements:**
- **Title Validation:**
  - Required field
  - Minimum length: 1 character
  - Maximum length: 100 characters
  - Whitespace-only titles rejected
  - Trimmed before storage

- **Description Validation:**
  - Optional field
  - Maximum length: 500 characters
  - Empty string allowed
  - Trimmed before storage

- **Status:**
  - Automatically set to "pending"
  - Cannot be set by user during creation

- **Timestamps:**
  - created_at: Set to current time
  - updated_at: Set to current time
  - completed_at: Set to null

- **User Association:**
  - user_id extracted from JWT token
  - Cannot be specified by user in request

### FR-004: Task Retrieval
**Priority:** High
**Description:** Retrieve tasks with filtering and sorting

**Requirements:**
- **Filtering:**
  - By status: all (default), pending, completed
  - By user: Always filtered to current user

- **Sorting:**
  - Default: created_at descending (newest first)
  - Optional: created_at ascending (oldest first)

- **Response Format:**
  - Array of task objects
  - Include all task fields
  - Include user-friendly timestamps

### FR-005: Task Update
**Priority:** Medium
**Description:** Update existing task details

**Requirements:**
- **Updatable Fields:**
  - title (with same validation as create)
  - description (with same validation as create)

- **Non-Updatable Fields:**
  - id (immutable)
  - user_id (immutable)
  - status (use separate complete endpoint)
  - created_at (immutable)
  - completed_at (only via complete endpoint)

- **Validation:**
  - Same rules as task creation
  - At least one field must be provided
  - Partial updates allowed

- **Timestamp:**
  - updated_at: Set to current time

### FR-006: Task Completion
**Priority:** High
**Description:** Mark tasks as complete or incomplete

**Requirements:**
- **Complete Action:**
  - Change status from "pending" to "completed"
  - Set completed_at to current timestamp
  - Update updated_at timestamp

- **Uncomplete Action:**
  - Change status from "completed" to "pending"
  - Set completed_at to null
  - Update updated_at timestamp

- **Idempotency:**
  - Completing already-completed task returns success
  - Uncompleting already-pending task returns success

### FR-007: Task Deletion
**Priority:** Medium
**Description:** Permanently delete tasks

**Requirements:**
- **Hard Delete:**
  - Task is permanently removed from database
  - Cannot be recovered after deletion

- **Validation:**
  - Task must exist
  - Task must belong to current user
  - No confirmation required at API level (handled by UI)

- **Response:**
  - Return success message
  - Include deleted task details (for undo in future)

## Non-Functional Requirements

### Security

#### NFR-001: Authentication
- All endpoints protected except auth endpoints
- JWT tokens expire after 24 hours
- Tokens include user_id claim
- Tokens signed with secure secret key

#### NFR-002: Authorization
- User can only access own tasks
- No admin bypass in Phase 2
- User ID from token, not request body

#### NFR-003: Input Validation
- Server-side validation for all inputs
- Prevent SQL injection via ORM
- Prevent XSS via React escaping
- Sanitize all text inputs

#### NFR-004: Rate Limiting
- Max 100 requests per minute per user
- Prevents abuse and DDoS

### Performance

#### NFR-005: Response Time
- List tasks: < 200ms (p95)
- Create task: < 150ms (p95)
- Update task: < 150ms (p95)
- Delete task: < 100ms (p95)

#### NFR-006: Database
- Index on user_id for fast filtering
- Index on created_at for fast sorting
- Connection pooling enabled

### Usability

#### NFR-007: Error Messages
- Clear, actionable error messages
- User-friendly language
- No technical stack traces to users

#### NFR-008: Loading States
- Show loading indicators during operations
- Optimistic UI updates where possible
- Error recovery with retry options

## Data Model

### Task Object
```typescript
{
  id: string;              // UUID
  user_id: string;         // UUID (foreign key)
  title: string;           // 1-100 chars
  description: string;     // 0-500 chars
  status: 'pending' | 'completed';
  created_at: string;      // ISO 8601 timestamp
  updated_at: string;      // ISO 8601 timestamp
  completed_at: string | null;  // ISO 8601 timestamp or null
}
```

## API Integration

See `@specs/api/rest-endpoints.md` for detailed API specifications:
- POST /api/v1/tasks - Create task
- GET /api/v1/tasks - List tasks
- PATCH /api/v1/tasks/{id} - Update task
- PATCH /api/v1/tasks/{id}/complete - Complete/uncomplete task
- DELETE /api/v1/tasks/{id} - Delete task

## UI Components

See `@specs/ui/components.md` for UI specifications:
- TaskForm - Create and edit tasks
- TaskList - Display all tasks
- TaskItem - Individual task display
- TaskFilters - Filter and sort controls

## Error Scenarios

### E-001: Unauthorized Access
**Condition:** No JWT token or invalid token
**Response:** 401 Unauthorized
**Message:** "Authentication required"

### E-002: Forbidden Access
**Condition:** User tries to access another user's task
**Response:** 404 Not Found
**Message:** "Task not found"
*Note: Use 404 instead of 403 to avoid leaking task existence*

### E-003: Invalid Title
**Condition:** Title empty or > 100 characters
**Response:** 400 Bad Request
**Message:** "Title must be between 1 and 100 characters"

### E-004: Invalid Description
**Condition:** Description > 500 characters
**Response:** 400 Bad Request
**Message:** "Description cannot exceed 500 characters"

### E-005: Task Not Found
**Condition:** Task ID doesn't exist
**Response:** 404 Not Found
**Message:** "Task not found"

### E-006: No Fields to Update
**Condition:** Update request with no fields
**Response:** 400 Bad Request
**Message:** "No fields provided for update"

## Testing Requirements

### Unit Tests
- Task validation logic
- User ID extraction from JWT
- Status transitions (pending ↔ completed)
- Timestamp generation

### Integration Tests
- Create task and verify in database
- Update task and verify changes
- Delete task and verify removal
- Filter tasks by status
- Sort tasks by created date

### E2E Tests
- Complete user flow: create → view → edit → complete → delete
- Authentication flow with task creation
- Data isolation between users
- Error handling for invalid inputs

## Implementation Notes

### Backend (FastAPI)
- Use SQLModel for ORM and schemas
- Implement dependency injection for current user
- Use Pydantic for request/response validation
- Implement proper exception handling

### Frontend (Next.js)
- Use React Hook Form for form handling
- Implement optimistic UI updates
- Use SWR or React Query for data fetching
- Handle loading and error states

### Database
- Use UUID for primary keys
- Implement foreign key constraints
- Add indexes for performance
- Use soft deletes in future phases

## Future Enhancements (Phase 3+)

- Task categories and tags
- Due dates with reminders
- Task priority levels
- Subtasks and checklists
- Task search functionality
- Bulk operations
- Task sharing between users
- Activity history/audit log

## Dependencies

- Authentication system (Better Auth)
- Database schema (@specs/database/schema.md)
- API endpoints (@specs/api/rest-endpoints.md)
- UI components (@specs/ui/components.md)

## References

- Phase 1 Skills: `@.claude/skills/`
- API Specification: `@specs/api/rest-endpoints.md`
- Database Schema: `@specs/database/schema.md`
- UI Components: `@specs/ui/components.md`
