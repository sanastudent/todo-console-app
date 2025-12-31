'use client'

import { Task } from '@/lib/api'
import { useState } from 'react'

interface TaskItemProps {
  task: Task
  onToggleComplete: (id: string) => Promise<void>
  onEdit: (task: Task) => void
  onDelete: (id: string) => Promise<void>
}

export default function TaskItem({
  task,
  onToggleComplete,
  onEdit,
  onDelete,
}: TaskItemProps) {
  const [isDeleting, setIsDeleting] = useState(false)
  const [showConfirm, setShowConfirm] = useState(false)

  const handleToggleComplete = async () => {
    await onToggleComplete(task.id)
  }

  const handleDelete = async () => {
    setIsDeleting(true)
    try {
      await onDelete(task.id)
    } catch (error) {
      setIsDeleting(false)
      setShowConfirm(false)
    }
  }

  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
    })
  }

  return (
    <div className="bg-white border border-gray-200 rounded-lg p-3 sm:p-4 hover:shadow-md transition-shadow duration-200">
      <div className="flex items-start gap-2 sm:gap-3">
        {/* Checkbox - Touch-friendly with ARIA */}
        <input
          type="checkbox"
          checked={task.status === 'completed'}
          onChange={handleToggleComplete}
          aria-label={`Mark task "${task.title}" as ${task.status === 'completed' ? 'pending' : 'completed'}`}
          className="mt-1 h-5 w-5 sm:h-5 sm:w-5 text-blue-600 focus:ring-blue-500 border-gray-300 rounded cursor-pointer min-h-tap min-w-tap"
        />

        {/* Task content - Responsive text */}
        <div className="flex-1 min-w-0">
          <h3
            className={`text-base sm:text-lg font-medium break-words ${
              task.status === 'completed'
                ? 'line-through text-gray-500'
                : 'text-gray-900'
            }`}
          >
            {task.title}
          </h3>
          {task.description && (
            <p className="mt-1 text-xs sm:text-sm text-gray-600 break-words">{task.description}</p>
          )}
          <div className="mt-2 flex flex-col sm:flex-row sm:items-center gap-1 sm:gap-4 text-xs text-gray-500">
            <span>Created {formatDate(task.created_at)}</span>
            {task.completed_at && (
              <span className="text-green-600">
                Completed {formatDate(task.completed_at)}
              </span>
            )}
          </div>
        </div>

        {/* Actions - Touch-friendly buttons with ARIA */}
        <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-1 sm:gap-2" role="group" aria-label="Task actions">
          {task.status === 'pending' && (
            <button
              onClick={() => onEdit(task)}
              aria-label={`Edit task "${task.title}"`}
              className="px-3 py-2 text-xs sm:text-sm font-medium text-blue-600 hover:bg-blue-50 rounded-md transition-colors duration-200 min-h-tap whitespace-nowrap"
            >
              Edit
            </button>
          )}
          {!showConfirm ? (
            <button
              onClick={() => setShowConfirm(true)}
              aria-label={`Delete task "${task.title}"`}
              className="px-3 py-2 text-xs sm:text-sm font-medium text-red-600 hover:bg-red-50 rounded-md transition-colors duration-200 min-h-tap whitespace-nowrap"
            >
              Delete
            </button>
          ) : (
            <div className="flex flex-col sm:flex-row gap-1 sm:gap-2" role="group" aria-label="Delete confirmation">
              <button
                onClick={handleDelete}
                disabled={isDeleting}
                aria-label="Confirm delete"
                className="px-3 py-2 text-xs sm:text-sm font-medium text-white bg-red-600 hover:bg-red-700 rounded-md disabled:opacity-50 transition-colors duration-200 min-h-tap whitespace-nowrap"
              >
                {isDeleting ? 'Deleting...' : 'Confirm'}
              </button>
              <button
                onClick={() => setShowConfirm(false)}
                disabled={isDeleting}
                aria-label="Cancel delete"
                className="px-3 py-2 text-xs sm:text-sm font-medium text-gray-600 hover:bg-gray-100 rounded-md transition-colors duration-200 min-h-tap whitespace-nowrap"
              >
                Cancel
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
