# Todo Frontend Application

Modern Next.js 16+ web application with React, TypeScript, and Tailwind CSS for the Todo Web Application.

## Features

- **Modern Stack**: Next.js 16+ with App Router
- **Type Safety**: TypeScript with strict mode
- **Styling**: Tailwind CSS 4.0+ for responsive design
- **Authentication**: JWT-based auth with React Context
- **State Management**: React Context API
- **Form Handling**: Client-side validation with Zod
- **Testing**: Vitest for unit tests, Playwright for E2E
- **Optimistic Updates**: Instant UI feedback for better UX

## Tech Stack

- **Framework**: Next.js 16.1.1+ (App Router)
- **Language**: TypeScript 5.0+ (strict mode)
- **UI Library**: React 19
- **Styling**: Tailwind CSS 4.0+
- **Authentication**: Better Auth with JWT
- **Validation**: Zod schemas
- **HTTP Client**: Fetch API
- **Testing**: Vitest, React Testing Library, Playwright
- **Deployment**: Vercel

## Quick Start

### Prerequisites

- Node.js 18+ LTS
- npm or yarn package manager
- Backend API running (see `backend/README.md`)

### Installation

```bash
# Install dependencies
npm install --legacy-peer-deps

# Note: --legacy-peer-deps is required for React 19 compatibility
```

### Configuration

```bash
# Copy environment template
cp .env.local.example .env.local

# Edit .env.local with your settings:
# NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Running Development Server

```bash
# Start development server
npm run dev

# Open browser to http://localhost:3000
```

### Building for Production

```bash
# Create production build
npm run build

# Start production server
npm start

# Preview production build locally
npm run build && npm start
```

## Project Structure

```
frontend/
├── src/
│   ├── app/                        # Next.js App Router
│   │   ├── (auth)/                 # Auth-related pages
│   │   │   ├── login/
│   │   │   │   └── page.tsx        # Login page
│   │   │   └── register/
│   │   │       └── page.tsx        # Registration page
│   │   ├── (dashboard)/            # Protected dashboard pages
│   │   │   ├── layout.tsx          # Dashboard layout with auth
│   │   │   └── page.tsx            # Main dashboard (task list)
│   │   ├── layout.tsx              # Root layout
│   │   └── globals.css             # Global styles
│   ├── components/
│   │   ├── auth/
│   │   │   ├── LoginForm.tsx       # Login form component
│   │   │   ├── RegisterForm.tsx    # Registration form
│   │   │   └── ProtectedRoute.tsx  # Auth guard component
│   │   ├── tasks/
│   │   │   ├── TaskList.tsx        # Task list container
│   │   │   ├── TaskItem.tsx        # Individual task component
│   │   │   ├── TaskForm.tsx        # Create/edit task form
│   │   │   ├── TaskFilters.tsx     # Status filter buttons
│   │   │   └── EmptyState.tsx      # Empty state component
│   │   ├── layout/
│   │   │   └── Header.tsx          # App header with logout
│   │   └── ui/                     # Reusable UI components
│   │       ├── Button.tsx
│   │       ├── Input.tsx
│   │       ├── Card.tsx
│   │       ├── Modal.tsx
│   │       ├── Loading.tsx
│   │       └── Toast.tsx
│   ├── lib/
│   │   ├── api/
│   │   │   ├── client.ts           # API client with JWT
│   │   │   ├── auth.ts             # Auth API methods
│   │   │   └── tasks.ts            # Task API methods
│   │   ├── auth/
│   │   │   ├── AuthContext.tsx     # Auth context provider
│   │   │   ├── useAuth.ts          # Auth hook
│   │   │   └── better-auth.ts      # Better Auth configuration
│   │   └── utils/
│   │       ├── validation.ts       # Zod validation schemas
│   │       └── toast.ts            # Toast notification utility
│   └── types/
│       ├── user.ts                 # User type definitions
│       ├── task.ts                 # Task type definitions
│       └── api.ts                  # API response types
├── tests/
│   ├── unit/                       # Unit tests
│   │   ├── api-client.test.ts
│   │   └── task-api.test.ts
│   ├── components/                 # Component tests
│   │   ├── LoginForm.test.tsx
│   │   ├── RegisterForm.test.tsx
│   │   ├── TaskList.test.tsx
│   │   ├── TaskForm.test.tsx
│   │   └── TaskItem.test.tsx
│   └── e2e/                        # E2E tests
│       ├── auth-flow.spec.ts
│       └── task-crud.spec.ts
├── public/                         # Static assets
│   └── favicon.ico
├── .env.local.example              # Environment variables template
├── next.config.js                  # Next.js configuration
├── tailwind.config.ts              # Tailwind CSS configuration
├── tsconfig.json                   # TypeScript configuration
├── vitest.config.ts                # Vitest configuration
├── playwright.config.ts            # Playwright configuration
├── package.json                    # Dependencies and scripts
└── README.md                       # This file
```

## Available Scripts

```bash
# Development
npm run dev              # Start development server (port 3000)
npm run build            # Create production build
npm start                # Start production server

# Testing
npm run test             # Run unit and component tests
npm run test:coverage    # Run tests with coverage
npm run test:e2e         # Run E2E tests with Playwright
npm run test:e2e:ui      # Run E2E tests with Playwright UI

# Code Quality
npm run lint             # Run ESLint
npm run lint:fix         # Fix ESLint errors
npm run type-check       # Run TypeScript compiler check
npm run format           # Format code with Prettier
```

## Key Features

### Authentication

The app uses JWT-based authentication:

1. **Registration**: `/register` - Create new account
2. **Login**: `/login` - Get JWT token
3. **Protected Routes**: Automatic redirect to login if not authenticated
4. **Token Storage**: Stored in localStorage
5. **Auto Logout**: On token expiration or 401 responses

### Task Management

Full CRUD operations with optimistic updates:

- **Create**: Add new tasks with title and description
- **Read**: View all tasks with status filtering
- **Update**: Edit task title and description
- **Complete**: Toggle task completion status
- **Delete**: Remove tasks with confirmation

### UI Components

Reusable components built with Tailwind CSS:

- **Forms**: Login, Registration, Task Create/Edit
- **Lists**: Task list with filtering
- **Modals**: Delete confirmation
- **Toast**: Success/error notifications
- **Loading**: Skeleton screens and spinners

### Responsive Design

Mobile-first design with breakpoints:
- Mobile: Default (< 768px)
- Tablet: 768px - 1024px
- Desktop: 1024px+

## Testing

### Unit Tests (Vitest)

```bash
# Run unit tests
npm run test

# Run with coverage
npm run test:coverage

# Run in watch mode
npm run test -- --watch

# Run specific test file
npm run test src/components/TaskList.test.tsx
```

### Component Tests (React Testing Library)

Tests include:
- Component rendering
- User interactions
- Form validation
- API integration
- Error handling

### E2E Tests (Playwright)

```bash
# Run E2E tests
npm run test:e2e

# Run with UI
npm run test:e2e:ui

# Run specific browser
npx playwright test --project=chromium
```

Test scenarios:
- Complete registration flow
- Complete login flow
- Protected route access
- Task CRUD operations
- User isolation

## API Integration

### API Client

The `lib/api/client.ts` provides a wrapper around fetch:

```typescript
import { apiClient } from '@/lib/api/client';

// Automatically includes JWT token
const response = await apiClient('/tasks', {
  method: 'POST',
  body: JSON.stringify({ title: 'New task' })
});
```

Features:
- Automatic JWT token inclusion
- 401 handling (redirect to login)
- Error handling
- TypeScript types

### Authentication API

```typescript
import { login, register, getCurrentUser } from '@/lib/api/auth';

// Register
const { user, access_token } = await register({
  email: 'user@example.com',
  password: 'password123',
  name: 'User Name'
});

// Login
const { user, access_token } = await login({
  email: 'user@example.com',
  password: 'password123'
});

// Get current user
const user = await getCurrentUser();
```

### Tasks API

```typescript
import {
  createTask,
  getTasks,
  updateTask,
  toggleComplete,
  deleteTask
} from '@/lib/api/tasks';

// Create task
const task = await createTask({
  title: 'Buy groceries',
  description: 'Milk and eggs'
});

// Get all tasks
const tasks = await getTasks();

// Filter tasks
const pendingTasks = await getTasks('pending');

// Update task
const updated = await updateTask(taskId, {
  title: 'Updated title'
});

// Toggle completion
const completed = await toggleComplete(taskId, true);

// Delete task
await deleteTask(taskId);
```

## State Management

### Auth Context

Provides authentication state throughout the app:

```typescript
import { useAuth } from '@/lib/auth/useAuth';

function Component() {
  const { user, isAuthenticated, login, logout } = useAuth();

  if (!isAuthenticated) {
    return <LoginForm />;
  }

  return <div>Welcome {user.name}</div>;
}
```

State includes:
- `user`: Current user object
- `token`: JWT token
- `isAuthenticated`: Boolean auth status
- `isLoading`: Loading state
- `login()`: Login function
- `logout()`: Logout function
- `register()`: Registration function

## Styling

### Tailwind CSS

Utility-first CSS framework configured for:
- Mobile-first responsive design
- Custom color palette
- Custom fonts
- Dark mode support (future)

### Component Styling

```tsx
// Example component with Tailwind
export function Button({ children, variant = 'primary' }) {
  const baseStyles = 'px-4 py-2 rounded-md font-medium transition-colors';
  const variants = {
    primary: 'bg-blue-600 text-white hover:bg-blue-700',
    secondary: 'bg-gray-200 text-gray-900 hover:bg-gray-300',
  };

  return (
    <button className={`${baseStyles} ${variants[variant]}`}>
      {children}
    </button>
  );
}
```

## Form Validation

### Zod Schemas

Client-side validation using Zod:

```typescript
import { z } from 'zod';

export const loginSchema = z.object({
  email: z.string().email('Invalid email address'),
  password: z.string().min(8, 'Password must be at least 8 characters'),
});

export const taskSchema = z.object({
  title: z.string().min(1, 'Title is required').max(100),
  description: z.string().max(500).optional(),
});
```

## Deployment

### Vercel Deployment

1. **Connect Repository**:
   - Import project from GitHub
   - Vercel auto-detects Next.js

2. **Configure Environment Variables**:
   ```
   NEXT_PUBLIC_API_URL=https://your-backend.railway.app
   ```

3. **Deploy**:
   - Push to main branch
   - Automatic deployments on every commit
   - Preview deployments for PRs

### Build Configuration

Next.js automatically:
- Optimizes images
- Code splits routes
- Generates static pages where possible
- Minifies JavaScript and CSS
- Tree-shakes unused code

## Performance

- **Initial Load**: < 200KB gzipped
- **First Contentful Paint**: < 1.5s
- **Time to Interactive**: < 3s
- **Route Changes**: Instant with client-side navigation
- **Image Optimization**: Next.js Image component
- **Code Splitting**: Automatic route-based splitting

## Accessibility

- **ARIA Labels**: All interactive elements
- **Keyboard Navigation**: Full keyboard support
- **Screen Reader**: Compatible
- **Focus Management**: Proper focus handling
- **Color Contrast**: WCAG AA compliant

## Browser Support

- Chrome (last 2 versions)
- Firefox (last 2 versions)
- Safari (last 2 versions)
- Edge (last 2 versions)

## Troubleshooting

### npm Install Issues

```bash
# React 19 compatibility requires legacy peer deps
npm install --legacy-peer-deps

# Clear cache if needed
npm cache clean --force
rm -rf node_modules package-lock.json
npm install --legacy-peer-deps
```

### Build Errors

```bash
# Type check
npm run type-check

# Clear Next.js cache
rm -rf .next
npm run build
```

### API Connection Issues

```bash
# Check environment variable
echo $NEXT_PUBLIC_API_URL

# Verify backend is running
curl http://localhost:8000/health
```

### Hot Reload Not Working

```bash
# Restart dev server
# Kill process on port 3000
# Windows: netstat -ano | findstr :3000
# Mac/Linux: lsof -ti:3000 | xargs kill

# Restart
npm run dev
```

## Development Tips

### Adding New Components

1. Create component file in appropriate directory
2. Export from component
3. Write tests in `tests/components/`
4. Add Storybook story (if using Storybook)

### Adding New Pages

1. Create page in `src/app/`
2. Use App Router conventions
3. Add E2E test in `tests/e2e/`
4. Update navigation if needed

### Debugging

```typescript
// Enable React DevTools
// Install browser extension

// Debug API calls
console.log('API call:', { url, options });

// Debug state
const { user } = useAuth();
console.log('Current user:', user);
```

## Contributing

1. Write tests for new features
2. Follow existing code style
3. Run linters before committing
4. Ensure all tests pass
5. Update documentation

## License

[Your License Here]

## Support

- **Frontend**: http://localhost:3000
- **Backend Docs**: http://localhost:8000/docs
- **Issues**: Create GitHub issue
- **Specifications**: See `specs/` directory in project root
