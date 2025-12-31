# Complete Task

Mark a task as complete with validation.

## Purpose
Changes a task's status from "pending" to "completed" and records the completion timestamp.

## Parameters

### Required
- `task_id` (string | number): The unique identifier of the task to complete
  - Must reference an existing task
  - Task must currently have "pending" status

## Validation Rules

1. **Task Existence**
   - Task ID must exist in the system
   - Error message: "Task not found with ID: {task_id}"

2. **Task Status**
   - Task must have status "pending"
   - Already completed tasks should not be re-completed
   - Error message: "Task is already completed"

3. **ID Format**
   - Must be valid format (string UUID or numeric ID)
   - Error message: "Invalid task ID format"

## Returns

Success response returns the updated task object:
```javascript
{
  id: string | number,
  title: string,
  description: string,
  status: "completed",        // Updated status
  createdAt: Date | string,
  completedAt: Date | string  // Completion timestamp
}
```

## Usage Examples

### Console Implementation (Phase 1)
```javascript
// Complete a task by ID
const completedTask = completeTask({ task_id: 1 });
console.log(`✓ Completed: ${completedTask.title}`);

// With error handling
try {
  completeTask({ task_id: 999 });
} catch (error) {
  console.error(error.message); // "Task not found with ID: 999"
}
```

### Web Implementation (Phase 2)
```javascript
// API endpoint
PATCH /api/tasks/:id/complete
// or
PUT /api/tasks/:id
{
  "status": "completed"
}

// Response
{
  "success": true,
  "task": {
    "id": 1,
    "title": "Buy groceries",
    "status": "completed",
    "completedAt": "2025-12-28T14:30:00Z"
  }
}
```

## State Changes

### Before
```javascript
{
  id: 1,
  title: "Buy groceries",
  status: "pending",
  createdAt: "2025-12-28T10:00:00Z",
  completedAt: null
}
```

### After
```javascript
{
  id: 1,
  title: "Buy groceries",
  status: "completed",
  createdAt: "2025-12-28T10:00:00Z",
  completedAt: "2025-12-28T14:30:00Z"
}
```

## Error Handling

Return appropriate errors for:
- Non-existent task ID
- Already completed tasks
- Invalid ID format
- Permission issues (if multi-user)
- System errors (database, file system)

## Implementation Notes

- Record exact timestamp when task is completed
- Persist changes immediately to storage
- Consider adding "uncomplete" functionality for mistakes
- Optional: Calculate and store duration (createdAt to completedAt)
- Optional: Trigger notifications or webhooks on completion
- Ensure atomic operation (status and timestamp update together)

## Idempotency

For web implementations, consider:
- Completing an already-completed task returns success (idempotent)
- Return the current state without error
- Alternative: Return 409 Conflict with current state
