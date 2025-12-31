'use client'

import { useState, useEffect } from 'react'
import { api, Task } from '@/lib/api'
import TaskItem from './TaskItem'
import TaskForm from './TaskForm'
import { useToast } from '@/contexts/ToastContext'

type FilterType = 'all' | 'pending' | 'completed'

export default function TaskList() {
  const toast = useToast()
  const [tasks, setTasks] = useState<Task[]>([])
  const [filteredTasks, setFilteredTasks] = useState<Task[]>([])
  const [filter, setFilter] = useState<FilterType>('all')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [editingTask, setEditingTask] = useState<Task | null>(null)
  const [showCreateForm, setShowCreateForm] = useState(false)

  // Load tasks on mount
  useEffect(() => {
    loadTasks()
  }, [])

  // Filter tasks when filter or tasks change
  useEffect(() => {
    filterTasks()
  }, [filter, tasks])

  const loadTasks = async () => {
    try {
      setLoading(true)
      const data = await api.getTasks()
      setTasks(data)
      setError('')
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load tasks')
    } finally {
      setLoading(false)
    }
  }

  const filterTasks = () => {
    let filtered = tasks
    if (filter === 'pending') {
      filtered = tasks.filter((t) => t.status === 'pending')
    } else if (filter === 'completed') {
      filtered = tasks.filter((t) => t.status === 'completed')
    }
    setFilteredTasks(filtered)
  }

  const handleCreateTask = async (data: {
    title: string
    description: string
  }) => {
    try {
      const newTask = await api.createTask(data)
      setTasks([newTask, ...tasks])
      setShowCreateForm(false)
      toast.success('Task created successfully!')
    } catch (err) {
      toast.error('Failed to create task. Please try again.')
      throw err
    }
  }

  const handleUpdateTask = async (data: {
    title: string
    description: string
  }) => {
    if (!editingTask) return

    try {
      const updatedTask = await api.updateTask(editingTask.id, data)
      setTasks(tasks.map((t) => (t.id === updatedTask.id ? updatedTask : t)))
      setEditingTask(null)
      toast.success('Task updated successfully!')
    } catch (err) {
      toast.error('Failed to update task. Please try again.')
      throw err
    }
  }

  const handleToggleComplete = async (id: string) => {
    const task = tasks.find((t) => t.id === id)
    if (!task) return

    try {
      if (task.status === 'completed') {
        // Uncomplete task
        const updatedTask = await api.updateTask(id, { status: 'pending' })
        setTasks(tasks.map((t) => (t.id === updatedTask.id ? updatedTask : t)))
        toast.success('Task marked as pending')
      } else {
        // Complete task
        const completedTask = await api.completeTask(id)
        setTasks(tasks.map((t) => (t.id === completedTask.id ? completedTask : t)))
        toast.success('Task completed!')
      }
    } catch (err) {
      toast.error('Failed to update task status')
    }
  }

  const handleDeleteTask = async (id: string) => {
    try {
      await api.deleteTask(id)
      setTasks(tasks.filter((t) => t.id !== id))
      toast.success('Task deleted successfully')
    } catch (err) {
      toast.error('Failed to delete task')
      throw err
    }
  }

  const stats = {
    total: tasks.length,
    pending: tasks.filter((t) => t.status === 'pending').length,
    completed: tasks.filter((t) => t.status === 'completed').length,
  }

  if (loading) {
    return (
      <div className="text-center py-12">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
        <p className="mt-4 text-gray-600">Loading tasks...</p>
      </div>
    )
  }

  return (
    <div className="space-y-4 sm:space-y-6">
      {/* Stats - Responsive grid */}
      <div className="grid grid-cols-3 gap-3 sm:gap-4">
        <div className="bg-white rounded-lg shadow p-3 sm:p-4">
          <p className="text-xs sm:text-sm text-gray-600">Total</p>
          <p className="text-xl sm:text-2xl font-bold text-gray-900">{stats.total}</p>
        </div>
        <div className="bg-white rounded-lg shadow p-3 sm:p-4">
          <p className="text-xs sm:text-sm text-gray-600">Pending</p>
          <p className="text-xl sm:text-2xl font-bold text-blue-600">{stats.pending}</p>
        </div>
        <div className="bg-white rounded-lg shadow p-3 sm:p-4">
          <p className="text-xs sm:text-sm text-gray-600">Completed</p>
          <p className="text-xl sm:text-2xl font-bold text-green-600">{stats.completed}</p>
        </div>
      </div>

      {/* Create task button - Touch-friendly */}
      {!showCreateForm && !editingTask && (
        <button
          onClick={() => setShowCreateForm(true)}
          className="w-full px-4 py-3 sm:py-3.5 text-sm sm:text-base font-medium text-white bg-blue-600 hover:bg-blue-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 transition-colors duration-200 min-h-tap"
        >
          + New Task
        </button>
      )}

      {/* Create form */}
      {showCreateForm && (
        <TaskForm
          onSubmit={handleCreateTask}
          onCancel={() => setShowCreateForm(false)}
          submitLabel="Create Task"
        />
      )}

      {/* Edit form */}
      {editingTask && (
        <TaskForm
          onSubmit={handleUpdateTask}
          onCancel={() => setEditingTask(null)}
          initialData={editingTask}
          submitLabel="Update Task"
        />
      )}

      {/* Error display */}
      {error && (
        <div className="bg-red-50 border border-red-200 rounded-lg p-4">
          <p className="text-sm text-red-800">{error}</p>
        </div>
      )}

      {/* Filter tabs - Responsive, touch-friendly with ARIA */}
      <div className="flex gap-1 sm:gap-2 border-b border-gray-200 overflow-x-auto" role="tablist" aria-label="Task filters">
        <button
          onClick={() => setFilter('all')}
          role="tab"
          aria-selected={filter === 'all'}
          aria-controls="task-list"
          className={`px-3 sm:px-4 py-2.5 sm:py-2 text-xs sm:text-sm font-medium border-b-2 transition-colors duration-200 whitespace-nowrap min-h-tap ${
            filter === 'all'
              ? 'border-blue-600 text-blue-600'
              : 'border-transparent text-gray-600 hover:text-gray-900'
          }`}
        >
          All ({stats.total})
        </button>
        <button
          onClick={() => setFilter('pending')}
          role="tab"
          aria-selected={filter === 'pending'}
          aria-controls="task-list"
          className={`px-3 sm:px-4 py-2.5 sm:py-2 text-xs sm:text-sm font-medium border-b-2 transition-colors duration-200 whitespace-nowrap min-h-tap ${
            filter === 'pending'
              ? 'border-blue-600 text-blue-600'
              : 'border-transparent text-gray-600 hover:text-gray-900'
          }`}
        >
          Pending ({stats.pending})
        </button>
        <button
          onClick={() => setFilter('completed')}
          role="tab"
          aria-selected={filter === 'completed'}
          aria-controls="task-list"
          className={`px-3 sm:px-4 py-2.5 sm:py-2 text-xs sm:text-sm font-medium border-b-2 transition-colors duration-200 whitespace-nowrap min-h-tap ${
            filter === 'completed'
              ? 'border-blue-600 text-blue-600'
              : 'border-transparent text-gray-600 hover:text-gray-900'
          }`}
        >
          Completed ({stats.completed})
        </button>
      </div>

      {/* Task list with ARIA */}
      {filteredTasks.length === 0 ? (
        <div className="text-center py-12" role="status" aria-live="polite">
          <svg
            className="mx-auto h-12 w-12 text-gray-400"
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
            aria-hidden="true"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"
            />
          </svg>
          <h3 className="mt-2 text-sm font-medium text-gray-900">No tasks</h3>
          <p className="mt-1 text-sm text-gray-500">
            {filter === 'all'
              ? 'Get started by creating a new task.'
              : `No ${filter} tasks.`}
          </p>
        </div>
      ) : (
        <div
          id="task-list"
          role="tabpanel"
          aria-label={`${filter} tasks`}
          className="space-y-3"
        >
          {filteredTasks.map((task) => (
            <TaskItem
              key={task.id}
              task={task}
              onToggleComplete={handleToggleComplete}
              onEdit={setEditingTask}
              onDelete={handleDeleteTask}
            />
          ))}
        </div>
      )}
    </div>
  )
}
