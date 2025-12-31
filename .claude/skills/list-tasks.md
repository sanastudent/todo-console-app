# List Tasks

Display tasks in a formatted list with filtering and sorting options.

## Purpose
Retrieves and displays all tasks in a user-friendly format, with options to filter by status and sort by creation date.

## Parameters

### Optional
- `filter` (string): Filter tasks by status
  - Values: `"all"`, `"pending"`, `"completed"`
  - Default: `"all"`

- `sortBy` (string): Sort order for tasks
  - Values: `"created-asc"`, `"created-desc"`
  - Default: `"created-desc"` (newest first)

- `format` (string): Output format
  - Values: `"table"`, `"list"`, `"json"`
  - Default: `"table"` for console, `"json"` for web

## Output Formats

### Table Format (Console)
```
╔════╤═══════════════════════╤═══════════╤═══════════════════════╗
║ ID │ Title                 │ Status    │ Created               ║
╠════╪═══════════════════════╪═══════════╪═══════════════════════╣
║ 1  │ Buy groceries         │ Pending   │ 2025-12-28 10:30 AM   ║
║ 2  │ Complete project      │ Completed │ 2025-12-27 02:15 PM   ║
╚════╧═══════════════════════╧═══════════╧═══════════════════════╝
```

### List Format (Console)
```
Tasks (2 total, 1 pending, 1 completed):

[1] Buy groceries
    Status: Pending
    Created: 2025-12-28 10:30 AM

[2] Complete project
    Status: Completed
    Created: 2025-12-27 02:15 PM
    Completed: 2025-12-28 09:00 AM
```

### JSON Format (Web)
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Buy groceries",
      "description": "",
      "status": "pending",
      "createdAt": "2025-12-28T10:30:00Z",
      "completedAt": null
    }
  ],
  "total": 2,
  "pending": 1,
  "completed": 1
}
```

## Returns

- **Console**: Formatted string ready to print
- **Web**: Array of task objects or JSON response
- Empty state message if no tasks exist

## Usage Examples

### Console Implementation (Phase 1)
```javascript
// Show all tasks
const allTasks = listTasks();
console.log(allTasks);

// Show only pending tasks
const pendingTasks = listTasks({ filter: "pending" });

// Show oldest tasks first
const oldestFirst = listTasks({ sortBy: "created-asc" });
```

### Web Implementation (Phase 2)
```javascript
// API endpoint
GET /api/tasks?filter=pending&sortBy=created-desc

// Response
{
  "tasks": [...],
  "total": 5,
  "pending": 3,
  "completed": 2
}
```

## Filtering Options

- `all`: Display all tasks regardless of status
- `pending`: Display only incomplete tasks
- `completed`: Display only finished tasks

## Sorting Options

- `created-asc`: Oldest tasks first
- `created-desc`: Newest tasks first (default)

## Edge Cases

- Empty task list: Display "No tasks found" message
- Filter returns no results: Display "No [status] tasks found"
- Long titles: Truncate with ellipsis in table format
- Missing timestamps: Display "Unknown" or default date

## Implementation Notes

- Cache formatted output for performance
- Consider pagination for large task lists
- Include summary statistics (total, pending, completed)
- Format dates in user's local timezone
- Highlight overdue tasks if due dates are added later
