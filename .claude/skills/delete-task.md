# Delete Task

Delete a task safely from the system.

## Purpose
Permanently removes a task from the todo list with proper validation and confirmation.

## Parameters

### Required
- `task_id` (string | number): The unique identifier of the task to delete
  - Must reference an existing task
  - Can delete tasks with any status (pending or completed)

### Optional
- `confirm` (boolean): Confirmation flag for safety
  - Default: `false` (require explicit confirmation)
  - Use `true` to skip confirmation prompt

## Validation Rules

1. **Task Existence**
   - Task ID must exist in the system
   - Error message: "Task not found with ID: {task_id}"

2. **ID Format**
   - Must be valid format (string UUID or numeric ID)
   - Error message: "Invalid task ID format"

## Returns

Success response:
```javascript
{
  success: true,
  message: "Task deleted successfully",
  deletedTask: {
    id: string | number,
    title: string,
    status: string
  }
}
```

Failure response:
```javascript
{
  success: false,
  error: "Task not found with ID: {task_id}"
}
```

## Usage Examples

### Console Implementation (Phase 1)
```javascript
// Delete with confirmation prompt
const result = deleteTask({ task_id: 1 });
// Prompts: "Are you sure you want to delete 'Buy groceries'? (y/n)"

// Delete without confirmation
const result = deleteTask({ task_id: 1, confirm: true });
console.log(result.message); // "Task deleted successfully"

// Error handling
try {
  deleteTask({ task_id: 999, confirm: true });
} catch (error) {
  console.error(error.message); // "Task not found with ID: 999"
}
```

### Web Implementation (Phase 2)
```javascript
// API endpoint
DELETE /api/tasks/:id

// Response
{
  "success": true,
  "message": "Task deleted successfully",
  "deletedTask": {
    "id": 1,
    "title": "Buy groceries"
  }
}
```

## Safety Features

### Confirmation Prompt (Console)
```
Are you sure you want to delete this task?
  Title: Buy groceries
  Status: Pending
  Created: 2025-12-28 10:00 AM

This action cannot be undone.
Delete task? (y/n):
```

### Soft Delete Option
For production systems, consider implementing soft delete:
```javascript
{
  id: 1,
  title: "Buy groceries",
  status: "deleted",
  deletedAt: "2025-12-28T15:00:00Z",
  isDeleted: true
}
```

## Error Handling

Return appropriate errors for:
- Non-existent task ID
- Invalid ID format
- Permission issues (if multi-user)
- System errors (database, file system)
- Deletion confirmation declined

## Implementation Notes

### Hard Delete (Permanent)
- Remove task completely from storage
- Cannot be recovered
- Recommended for: Simple console apps, testing

### Soft Delete (Recoverable)
- Mark task as deleted but keep in database
- Can be recovered or permanently deleted later
- Recommended for: Production apps, web implementations
- Filter deleted tasks from normal list views

### Cascading Deletes
If tasks have related data (comments, attachments, etc.):
- Delete or orphan related records
- Clean up file system resources
- Update any aggregate statistics

## Audit Trail

For production systems, consider logging:
- Who deleted the task
- When it was deleted
- Task details before deletion
- Reason for deletion (optional)

## Return Values

Always return deleted task information for:
- Undo functionality
- User confirmation
- Audit logging
- Analytics
