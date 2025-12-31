# Edit Task

Edit an existing task's details with validation.

## Purpose
Updates a task's title and/or description while maintaining data integrity and validation rules.

## Parameters

### Required
- `task_id` (string | number): The unique identifier of the task to edit
  - Must reference an existing task

### Optional (at least one required)
- `new_title` (string): Updated task title
  - Length: 1-100 characters
  - Same validation as add-task

- `new_description` (string): Updated task description
  - Maximum: 500 characters
  - Same validation as add-task
  - Can be empty string to clear description

## Validation Rules

1. **Task Existence**
   - Task ID must exist in the system
   - Error message: "Task not found with ID: {task_id}"

2. **Title Validation** (if provided)
   - Length: 1-100 characters
   - Cannot be empty or whitespace only
   - Error message: "Title must be between 1 and 100 characters"

3. **Description Validation** (if provided)
   - Maximum length: 500 characters
   - Error message: "Description cannot exceed 500 characters"

4. **Update Requirement**
   - At least one field (title or description) must be provided
   - Error message: "No fields to update"

## Returns

Success response returns the updated task object:
```javascript
{
  id: string | number,
  title: string,              // Updated if new_title provided
  description: string,        // Updated if new_description provided
  status: string,             // Unchanged
  createdAt: Date | string,   // Unchanged
  completedAt: Date | string | null,  // Unchanged
  updatedAt: Date | string    // New timestamp
}
```

## Usage Examples

### Console Implementation (Phase 1)
```javascript
// Update title only
const task = editTask({
  task_id: 1,
  new_title: "Buy groceries and supplies"
});

// Update description only
const task = editTask({
  task_id: 1,
  new_description: "Get milk, bread, eggs, and vegetables"
});

// Update both
const task = editTask({
  task_id: 1,
  new_title: "Weekly grocery shopping",
  new_description: "Complete weekly shopping list"
});

// Clear description
const task = editTask({
  task_id: 1,
  new_description: ""
});
```

### Web Implementation (Phase 2)
```javascript
// API endpoint
PATCH /api/tasks/:id
{
  "title": "Updated task title",
  "description": "Updated description"
}

// or
PUT /api/tasks/:id
{
  "title": "Complete task title",
  "description": "Complete description",
  "status": "pending"  // Full object required for PUT
}

// Response
{
  "success": true,
  "task": {
    "id": 1,
    "title": "Updated task title",
    "description": "Updated description",
    "status": "pending",
    "createdAt": "2025-12-28T10:00:00Z",
    "updatedAt": "2025-12-28T15:30:00Z"
  }
}
```

## State Changes

### Before
```javascript
{
  id: 1,
  title: "Buy groceries",
  description: "",
  status: "pending",
  createdAt: "2025-12-28T10:00:00Z",
  completedAt: null
}
```

### After
```javascript
{
  id: 1,
  title: "Weekly grocery shopping",
  description: "Get milk, bread, eggs, and vegetables",
  status: "pending",
  createdAt: "2025-12-28T10:00:00Z",
  completedAt: null,
  updatedAt: "2025-12-28T15:30:00Z"
}
```

## Error Handling

Return appropriate errors for:
- Non-existent task ID
- Invalid title (too short, too long, empty)
- Invalid description (too long)
- No fields provided for update
- Invalid ID format
- Permission issues (if multi-user)
- System errors (database, file system)

## Implementation Notes

### Partial Updates (PATCH)
- Only update fields that are provided
- Leave other fields unchanged
- More flexible for API usage

### Full Updates (PUT)
- Replace entire task object
- Require all fields
- Safer for data integrity

### Audit Trail
Consider tracking edit history:
```javascript
{
  id: 1,
  title: "Current title",
  description: "Current description",
  editHistory: [
    {
      field: "title",
      oldValue: "Old title",
      newValue: "Current title",
      editedAt: "2025-12-28T15:30:00Z"
    }
  ]
}
```

### Validation
- Trim whitespace from title and description
- Prevent injection attacks (XSS, SQL)
- Sanitize input for console output
- Validate field types and formats

### Timestamps
- Add `updatedAt` timestamp on every edit
- Keep original `createdAt` unchanged
- Optional: Track last editor (userId) if multi-user

## Edge Cases

- Editing completed tasks: Allow or prevent?
- Concurrent edits: Last write wins or conflict detection?
- Empty updates: Skip update or return error?
- Unicode characters: Support emoji and special characters
- Whitespace: Trim or preserve?

## Best Practices

- Return the complete updated object for confirmation
- Persist changes atomically
- Validate before updating storage
- Provide clear error messages
- Support undo/redo if possible
