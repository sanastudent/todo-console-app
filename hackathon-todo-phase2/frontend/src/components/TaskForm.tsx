'use client'

import { useState, FormEvent } from 'react'
import { Task } from '@/lib/api'

interface TaskFormProps {
  onSubmit: (data: { title: string; description: string }) => Promise<void>
  onCancel?: () => void
  initialData?: Task
  submitLabel?: string
}

export default function TaskForm({
  onSubmit,
  onCancel,
  initialData,
  submitLabel = 'Create Task',
}: TaskFormProps) {
  const [title, setTitle] = useState(initialData?.title || '')
  const [description, setDescription] = useState(initialData?.description || '')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault()
    setError('')

    if (!title.trim()) {
      setError('Title is required')
      return
    }

    if (title.length > 100) {
      setError('Title must be 100 characters or less')
      return
    }

    if (description.length > 500) {
      setError('Description must be 500 characters or less')
      return
    }

    setLoading(true)
    try {
      await onSubmit({ title, description })
      // Reset form if creating new task
      if (!initialData) {
        setTitle('')
        setDescription('')
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to save task')
    } finally {
      setLoading(false)
    }
  }

  return (
    <form onSubmit={handleSubmit} className="bg-white rounded-lg shadow p-4 sm:p-6" aria-label={initialData ? "Edit task form" : "Create task form"}>
      {error && (
        <div className="mb-4 p-3 bg-red-50 border border-red-200 rounded-md" role="alert" aria-live="assertive">
          <p className="text-xs sm:text-sm text-red-800">{error}</p>
        </div>
      )}

      <div className="space-y-3 sm:space-y-4">
        <div>
          <label
            htmlFor="title"
            className="block text-sm font-medium text-gray-700 mb-1"
          >
            Title <span className="text-red-500">*</span>
          </label>
          <input
            type="text"
            id="title"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            placeholder="Enter task title..."
            maxLength={100}
            required
            aria-required="true"
            aria-describedby="title-hint"
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
          />
          <p id="title-hint" className="mt-1 text-xs text-gray-500" aria-live="polite">
            {title.length}/100 characters
          </p>
        </div>

        <div>
          <label
            htmlFor="description"
            className="block text-sm font-medium text-gray-700 mb-1"
          >
            Description
          </label>
          <textarea
            id="description"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            placeholder="Enter task description (optional)..."
            maxLength={500}
            rows={4}
            aria-describedby="description-hint"
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
          />
          <p id="description-hint" className="mt-1 text-xs text-gray-500" aria-live="polite">
            {description.length}/500 characters
          </p>
        </div>

        <div className="flex flex-col sm:flex-row gap-2 sm:gap-3">
          <button
            type="submit"
            disabled={loading}
            className="flex-1 px-4 py-2.5 sm:py-2 text-sm sm:text-base font-medium text-white bg-blue-600 hover:bg-blue-700 rounded-md focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 disabled:opacity-50 disabled:cursor-not-allowed transition-colors duration-200 min-h-tap"
          >
            {loading ? 'Saving...' : submitLabel}
          </button>
          {onCancel && (
            <button
              type="button"
              onClick={onCancel}
              disabled={loading}
              className="px-4 py-2.5 sm:py-2 text-sm sm:text-base font-medium text-gray-700 bg-white border border-gray-300 hover:bg-gray-50 rounded-md focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 transition-colors duration-200 min-h-tap"
            >
              Cancel
            </button>
          )}
        </div>
      </div>
    </form>
  )
}
