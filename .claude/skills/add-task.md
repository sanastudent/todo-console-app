# Add Task

Add a new task to the todo list with validation.

## Purpose
Creates a new task with a title and optional description, validating input constraints before adding to the system.

## Parameters

### Required
- `title` (string): The task title
  - Must be 1-100 characters
  - Cannot be empty or whitespace only

### Optional
- `description` (string): Additional details about the task
  - Maximum 500 characters
  - Defaults to empty string if not provided

## Validation Rules

1. **Title Validation**
   - Length: 1-100 characters
   - Cannot be null, undefined, or empty
   - Whitespace-only titles are rejected
   - Error message: "Title must be between 1 and 100 characters"

2. **Description Validation**
   - Maximum length: 500 characters
   - Can be empty or omitted
   - Error message: "Description cannot exceed 500 characters"

## Returns

Success response returns a task object:
```javascript
{
  id: string | number,        // Unique task identifier
  title: string,              // Task title
  description: string,        // Task description
  status: "pending",          // Initial status
  createdAt: Date | string,   // Creation timestamp
  completedAt: null           // Null until completed
}
```

## Usage Examples

### Console Implementation (Phase 1)
```javascript
// Minimal task
const task1 = addTask({ title: "Buy groceries" });

// Task with description
const task2 = addTask({
  title: "Complete project",
  description: "Finish the todo app console implementation"
});
```

### Web Implementation (Phase 2)
```javascript
// API endpoint
POST /api/tasks
{
  "title": "Review pull request",
  "description": "Check the new feature implementation"
}
```

## Error Handling

Return appropriate errors for:
- Missing title
- Title too short (< 1 char) or too long (> 100 chars)
- Description too long (> 500 chars)
- System errors (database, file system, etc.)

## Implementation Notes

- Generate unique IDs (UUID, timestamp, or auto-increment)
- Set initial status to "pending"
- Record creation timestamp
- Persist to storage (file, database, or in-memory)
- Return the complete task object for confirmation
