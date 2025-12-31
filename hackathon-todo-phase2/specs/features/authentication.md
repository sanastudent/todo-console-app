# Feature Specification: User Authentication

**Feature Branch**: `feature/authentication`
**Created**: 2025-12-28
**Status**: Draft
**Input**: User authentication with JWT for Phase 2 Todo Web Application

## User Scenarios & Testing *(mandatory)*

### User Story 1 - User Registration (Priority: P1)

A new user visits the application and creates an account to start managing their tasks. Registration is the entry point to the entire application and must be secure, user-friendly, and reliable.

**Why this priority**: Without user registration, no one can access the application. This is the foundational feature that enables all other functionality. Must be implemented first.

**Independent Test**: Can be fully tested by submitting valid registration data via the registration form and verifying that a new user account is created in the database with properly hashed password. Delivers immediate value by allowing users to access the application.

**Acceptance Scenarios**:

1. **Given** a user is on the registration page, **When** they submit valid email, password (8+ chars), and name, **Then** a new account is created, JWT token is returned, and user is redirected to dashboard
2. **Given** a user enters an email that already exists, **When** they submit the registration form, **Then** they see error message "Email already registered" with HTTP 409
3. **Given** a user enters a password shorter than 8 characters, **When** they submit the form, **Then** they see validation error "Password must be at least 8 characters"
4. **Given** a user enters an invalid email format, **When** they submit the form, **Then** they see validation error "Invalid email format"
5. **Given** registration is successful, **When** the response is received, **Then** the JWT token is stored securely and user data is available

---

### User Story 2 - User Login (Priority: P1)

A returning user authenticates with their credentials to access their tasks. Login must be fast, secure, and provide clear feedback on authentication status.

**Why this priority**: Equal priority to registration. Returning users cannot access their data without login. Must be implemented alongside registration for a complete authentication flow.

**Independent Test**: Can be fully tested by submitting valid credentials and verifying JWT token generation and user session establishment. Delivers immediate value by allowing existing users to access their tasks.

**Acceptance Scenarios**:

1. **Given** a registered user is on the login page, **When** they submit correct email and password, **Then** they receive a JWT token and are redirected to dashboard
2. **Given** a user enters incorrect password, **When** they submit the login form, **Then** they see error "Invalid email or password" with HTTP 401
3. **Given** a user enters an email that doesn't exist, **When** they submit the login form, **Then** they see error "Invalid email or password" with HTTP 401
4. **Given** a user successfully logs in, **When** they navigate to protected routes, **Then** their JWT token is included in all API requests
5. **Given** a user's token has expired, **When** they make an API request, **Then** they receive 401 error and are redirected to login

---

### User Story 3 - Protected Routes and Sessions (Priority: P2)

An authenticated user can access protected resources while unauthenticated users are redirected to login. The system must maintain session state and handle token expiration gracefully.

**Why this priority**: Necessary for security but can be partially implemented after basic login/registration. The application can work with basic auth before implementing sophisticated session management.

**Independent Test**: Can be tested by attempting to access protected routes without authentication and verifying redirect behavior. Also test token inclusion in API requests. Delivers value by enforcing security boundaries.

**Acceptance Scenarios**:

1. **Given** an unauthenticated user, **When** they try to access `/dashboard`, **Then** they are redirected to `/login`
2. **Given** an authenticated user, **When** they access `/dashboard`, **Then** the page loads with their task data
3. **Given** an authenticated user makes an API request, **When** the request is sent, **Then** the JWT token is included in Authorization header
4. **Given** a user's JWT token expires, **When** they make an API request, **Then** they receive 401 error and session is cleared
5. **Given** a user logs out, **When** they click logout, **Then** their JWT token is removed from client storage and they are redirected to login

---

### User Story 4 - Get Current User Information (Priority: P3)

An authenticated user can retrieve their profile information including task statistics. This provides context and personalization in the UI.

**Why this priority**: Nice to have but not critical for MVP. Users can manage tasks without seeing their profile stats. Can be implemented after core CRUD operations.

**Independent Test**: Can be tested by making GET request to `/api/v1/auth/me` with valid JWT and verifying user data response. Delivers value by providing user context in the UI.

**Acceptance Scenarios**:

1. **Given** an authenticated user, **When** they access their profile, **Then** they see their email, name, and creation date
2. **Given** an authenticated user has created tasks, **When** they view their profile, **Then** they see their total task count
3. **Given** an unauthenticated request to `/api/v1/auth/me`, **When** the request is made, **Then** 401 error is returned
4. **Given** an authenticated user, **When** the profile loads, **Then** task statistics (total, pending, completed) are displayed

---

### Edge Cases

- What happens when a user tries to register with an email containing special characters (e.g., user+tag@example.com)?
  - System should accept valid RFC 5322 email formats including + and . characters

- What happens when multiple registration requests are submitted simultaneously with the same email?
  - Database unique constraint should prevent duplicates; one succeeds, others get 409 conflict

- What happens when JWT token is malformed or tampered with?
  - System should reject with 401 Unauthorized and clear error message "Invalid authentication token"

- What happens when user tries to login with correct email but empty password?
  - Validation should reject with 400 Bad Request "Password is required"

- What happens when JWT token expires during an active session?
  - User should be logged out gracefully with redirect to login and message "Session expired, please login again"

- What happens when user closes browser and returns later with expired token?
  - System should detect expired token and redirect to login without showing dashboard

- What happens if database connection fails during registration?
  - System should return 500 Internal Server Error and log the error without exposing database details

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to register with email, password (8+ characters), and name
- **FR-002**: System MUST validate email format using RFC 5322 standard and ensure uniqueness
- **FR-003**: System MUST hash passwords using bcrypt with minimum 12 rounds before storage
- **FR-004**: System MUST never store plain-text passwords in database or logs
- **FR-005**: System MUST generate JWT tokens with 24-hour expiration upon successful login
- **FR-006**: System MUST include user ID and email in JWT token payload
- **FR-007**: System MUST validate JWT token signature on all protected API endpoints
- **FR-008**: System MUST return 401 Unauthorized for invalid, expired, or missing JWT tokens
- **FR-009**: System MUST prevent access to protected routes for unauthenticated users
- **FR-010**: System MUST redirect unauthenticated users to login page when accessing protected routes
- **FR-011**: System MUST provide clear error messages for authentication failures without exposing security details
- **FR-012**: System MUST log all authentication events (successful and failed login attempts) for security auditing
- **FR-013**: System MUST implement rate limiting on login endpoint (5 attempts per minute per IP)
- **FR-014**: System MUST implement rate limiting on registration endpoint (3 attempts per minute per IP)
- **FR-015**: Users MUST be able to logout and have their client-side JWT token cleared
- **FR-016**: System MUST provide endpoint to retrieve current authenticated user information
- **FR-017**: System MUST enforce HTTPS in production to protect JWT tokens in transit
- **FR-018**: System MUST set secure, httpOnly cookies for JWT storage in production
- **FR-019**: System MUST validate that passwords contain at least one letter and one number
- **FR-020**: System MUST trim and normalize email addresses (lowercase) before storage

### Key Entities

- **User**: Represents an authenticated user account
  - id: UUID primary key
  - email: unique email address (lowercase, trimmed, max 255 chars)
  - password_hash: bcrypt hashed password (never plain text)
  - name: user's display name (1-100 characters)
  - created_at: timestamp of account creation
  - updated_at: timestamp of last account modification
  - Relationships: Has many tasks (one-to-many)

- **JWT Token**: Authentication token issued to users
  - sub: user_id (UUID)
  - email: user's email address
  - exp: expiration timestamp (24 hours from issue)
  - iat: issued at timestamp
  - Note: Token is stateless and not stored in database (validated via signature)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can complete registration flow in under 60 seconds with valid credentials
- **SC-002**: Users can complete login flow in under 30 seconds with valid credentials
- **SC-003**: System handles at least 100 concurrent registration requests without degradation
- **SC-004**: Password hashing completes in under 500ms for optimal UX
- **SC-005**: JWT token validation adds less than 10ms latency to API requests
- **SC-006**: 100% of authentication endpoints return proper HTTP status codes (401, 409, 400, 201, 200)
- **SC-007**: Zero plain-text passwords stored in database or logs (security audit passes)
- **SC-008**: Registration validation catches 100% of invalid email formats
- **SC-009**: Rate limiting prevents brute force attacks (max 5 login attempts per minute per IP)
- **SC-010**: Authentication errors provide helpful messages without exposing security vulnerabilities
- **SC-011**: JWT tokens are properly validated on 100% of protected API endpoints
- **SC-012**: Users are automatically redirected to login when accessing protected routes while unauthenticated

## Technical Specifications

### Backend (FastAPI)

#### Authentication Middleware
```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from datetime import datetime, timedelta

security = HTTPBearer()

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:
    """Validate JWT token and return current user"""
    try:
        payload = jwt.decode(
            credentials.credentials,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid authentication")

        user = db.get(User, user_id)
        if user is None:
            raise HTTPException(status_code=401, detail="User not found")

        return user
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid authentication token")
```

#### Password Hashing
```python
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    """Hash password using bcrypt with 12 rounds"""
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify password against hash"""
    return pwd_context.verify(plain_password, hashed_password)
```

#### JWT Token Generation
```python
from jose import jwt
from datetime import datetime, timedelta

def create_access_token(user_id: str, email: str) -> str:
    """Create JWT token with 24-hour expiration"""
    expire = datetime.utcnow() + timedelta(hours=24)
    payload = {
        "sub": user_id,
        "email": email,
        "exp": expire,
        "iat": datetime.utcnow()
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
```

### Frontend (Next.js + Better Auth)

#### Auth Context
```typescript
// lib/auth-context.tsx
import { createContext, useContext, useState, useEffect } from 'react';

interface AuthContextType {
  user: User | null;
  token: string | null;
  login: (email: string, password: string) => Promise<void>;
  register: (email: string, password: string, name: string) => Promise<void>;
  logout: () => void;
  isAuthenticated: boolean;
  isLoading: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [token, setToken] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    // Load token from localStorage on mount
    const storedToken = localStorage.getItem('auth_token');
    if (storedToken) {
      setToken(storedToken);
      // Validate token and fetch user
      fetchCurrentUser(storedToken);
    } else {
      setIsLoading(false);
    }
  }, []);

  return (
    <AuthContext.Provider value={{ user, token, login, register, logout, isAuthenticated: !!user, isLoading }}>
      {children}
    </AuthContext.Provider>
  );
}
```

#### Protected Route Component
```typescript
// components/protected-route.tsx
import { useAuth } from '@/lib/auth-context';
import { useRouter } from 'next/navigation';
import { useEffect } from 'react';

export function ProtectedRoute({ children }: { children: React.ReactNode }) {
  const { isAuthenticated, isLoading } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (!isLoading && !isAuthenticated) {
      router.push('/login');
    }
  }, [isAuthenticated, isLoading, router]);

  if (isLoading) {
    return <div>Loading...</div>;
  }

  if (!isAuthenticated) {
    return null;
  }

  return <>{children}</>;
}
```

### Database Schema

```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    name VARCHAR(100) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes for performance
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_created_at ON users(created_at);

-- Trigger to update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_users_updated_at BEFORE UPDATE ON users
FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
```

### Security Configuration

#### Environment Variables
```bash
# Backend .env
SECRET_KEY=your-256-bit-secret-key-here  # Generate with: openssl rand -hex 32
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_HOURS=24
BCRYPT_ROUNDS=12

# Frontend .env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

#### Rate Limiting Configuration
```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)

@app.post("/api/v1/auth/login")
@limiter.limit("5/minute")
async def login(credentials: LoginRequest, request: Request):
    # Implementation
    pass

@app.post("/api/v1/auth/register")
@limiter.limit("3/minute")
async def register(user_data: RegisterRequest, request: Request):
    # Implementation
    pass
```

## API Endpoints Reference

See `@specs/api/rest-endpoints.md` for complete API documentation:

- `POST /api/v1/auth/register` - User registration
- `POST /api/v1/auth/login` - User authentication
- `GET /api/v1/auth/me` - Get current user

## Testing Strategy

### Unit Tests
- Password hashing and verification
- JWT token creation and validation
- Email validation
- Password strength validation

### Integration Tests
- Registration flow (valid, duplicate email, invalid input)
- Login flow (valid credentials, invalid credentials, rate limiting)
- Protected route access (authenticated, unauthenticated, expired token)
- Token refresh and expiration

### E2E Tests
- Complete registration and login flow
- Protected route navigation
- Logout and re-login
- Session persistence across page reloads

## Security Considerations

1. **Password Storage**: Never store plain-text passwords; use bcrypt with 12+ rounds
2. **JWT Security**: Use strong secret key (256-bit), short expiration (24h), HTTPS only
3. **Rate Limiting**: Prevent brute force attacks on auth endpoints
4. **Input Validation**: Validate and sanitize all user inputs on both client and server
5. **Error Messages**: Don't expose whether email exists in login errors (use generic message)
6. **HTTPS**: Enforce HTTPS in production to protect tokens in transit
7. **Secure Storage**: Use httpOnly cookies for JWT tokens (prevent XSS)
8. **CORS**: Whitelist specific origins, never use wildcard in production

## References

- API Documentation: `@specs/api/rest-endpoints.md`
- Database Schema: `@specs/database/schema.md`
- Constitution: `@.specify/memory/constitution.md`
- Overview: `@specs/overview.md`
