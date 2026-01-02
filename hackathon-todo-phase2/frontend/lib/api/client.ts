const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

export interface User {
  id: string
  email: string
  name: string
}

export interface Task {
  id: string
  user_id: string
  title: string
  description: string
  status: 'pending' | 'completed'
  created_at: string
  updated_at: string
  completed_at: string | null
}

export interface LoginData {
  email: string
  password: string
}

export interface RegisterData {
  email: string
  name: string
  password: string
}

export class ApiClient {
  private baseUrl: string
  private token: string | null = null

  constructor(baseUrl: string = API_URL) {
    this.baseUrl = baseUrl
  }

  setToken(token: string | null) {
    this.token = token
  }

  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    const headers: HeadersInit = {
      'Content-Type': 'application/json',
      ...options.headers,
    }

    if (this.token) {
      headers['Authorization'] = `Bearer ${this.token}`
    }

    try {
      const response = await fetch(`${this.baseUrl}${endpoint}`, {
        ...options,
        headers,
      })

      if (!response.ok) {
        throw new Error(`API error: ${response.statusText}`)
      }

      // Handle 204 No Content responses (like DELETE)
      if (response.status === 204) {
        return undefined as T
      }

      return response.json()
    } catch (error) {
      if (error instanceof TypeError && error.message === 'Failed to fetch') {
        throw new Error(`Cannot connect to API server at ${this.baseUrl}. Please ensure the backend server is running.`)
      }
      throw error
    }
  }

  // Auth endpoints
  async login(data: LoginData): Promise<{ token: string; user: User }> {
    const response = await this.request<{ access_token: string; user: User }>('/auth/login', {
      method: 'POST',
      body: JSON.stringify(data),
    })
    return { token: response.access_token, user: response.user }
  }

  async register(data: RegisterData): Promise<{ token: string; user: User }> {
    const response = await this.request<{ access_token: string; user: User }>('/auth/register', {
      method: 'POST',
      body: JSON.stringify(data),
    })
    return { token: response.access_token, user: response.user }
  }

  // Task endpoints
  async getTasks(): Promise<Task[]> {
    return this.request('/tasks')
  }

  async createTask(title: string, description?: string): Promise<Task> {
    return this.request('/tasks', {
      method: 'POST',
      body: JSON.stringify({ title, description: description || '' }),
    })
  }

  async updateTask(id: string, updates: { title?: string; description?: string; status?: 'pending' | 'completed' }): Promise<Task> {
    return this.request(`/tasks/${id}`, {
      method: 'PATCH',
      body: JSON.stringify(updates),
    })
  }

  async toggleComplete(id: string): Promise<Task> {
    return this.request(`/tasks/${id}/complete`, {
      method: 'POST',
    })
  }

  async deleteTask(id: string): Promise<void> {
    await this.request(`/tasks/${id}`, {
      method: 'DELETE',
    })
  }
}

export const apiClient = new ApiClient()
