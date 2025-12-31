# Setup Guide - Todo Web Application Phase 2

## Table of Contents
- [Prerequisites](#prerequisites)
- [Database Setup (Neon)](#database-setup-neon)
- [Backend Setup](#backend-setup)
- [Frontend Setup](#frontend-setup)
- [Docker Setup](#docker-setup)
- [Verification](#verification)

## Prerequisites

Before you begin, ensure you have the following installed:

- **Node.js**: 20+ LTS ([Download](https://nodejs.org/))
- **Python**: 3.13+ ([Download](https://www.python.org/))
- **Docker & Docker Compose**: Latest version ([Download](https://www.docker.com/))
- **Git**: Latest version ([Download](https://git-scm.com/))

## Database Setup (Neon)

### T010: Create Neon PostgreSQL Database Instance

1. **Create Neon Account**
   - Visit [https://neon.tech](https://neon.tech)
   - Sign up for a free account (or log in)

2. **Create New Project**
   - Click "New Project"
   - Name: `todo-app-phase2`
   - Region: Choose closest to your deployment region
   - PostgreSQL version: 16

3. **Get Connection String**
   - After project creation, copy the connection string
   - Format: `postgresql://user:password@ep-xxxxx.region.aws.neon.tech/neondb`

4. **Update Environment Variables**

   **For local development (backend/.env):**
   ```bash
   # Use local PostgreSQL via Docker
   DATABASE_URL=postgresql+asyncpg://todo_user:todo_password@localhost:5432/todo_db
   ```

   **For production (deployment):**
   ```bash
   # Use Neon connection string
   DATABASE_URL=postgresql+asyncpg://user:password@ep-xxxxx.region.aws.neon.tech/neondb?sslmode=require
   ```

5. **Verify Connection**
   ```bash
   # After backend is set up, test connection
   cd backend
   python -c "from sqlmodel import create_engine; engine = create_engine('your-neon-url'); print('Connected!')"
   ```

### Neon Database Configuration

**Connection Pooling:**
- Neon provides automatic connection pooling
- Recommended settings in backend/.env:
  ```bash
  DB_POOL_SIZE=20
  DB_MAX_OVERFLOW=10
  DB_POOL_TIMEOUT=30
  ```

**Branches (Optional):**
- Neon supports database branches for dev/staging/production
- Create branches via Neon console
- Each branch has its own connection string

## Backend Setup

### Step 1: Create Virtual Environment

```bash
cd backend
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### Step 2: Install Dependencies

```bash
# Install production dependencies
pip install -r requirements.txt

# Install development dependencies (linting, testing)
pip install -r requirements-dev.txt
```

### Step 3: Configure Environment Variables

```bash
# Copy example file
cp .env.example .env

# Edit .env with your values
# Minimum required:
# - DATABASE_URL (Neon connection string or local)
# - SECRET_KEY (generate with: openssl rand -hex 32)
```

### Step 4: Verify Setup

```bash
# Check Python version
python --version  # Should be 3.13+

# Check installed packages
pip list | grep fastapi
pip list | grep sqlmodel

# Run linter
ruff check .  # Should run without errors

# Run type checker
mypy src  # Should run (may have errors until code is written)

# Run tests (will be empty initially)
pytest  # Should show 0 tests collected
```

## Frontend Setup

### Step 1: Install Dependencies

```bash
cd frontend
npm install
```

### Step 2: Configure Environment Variables

```bash
# Copy example file
cp .env.local.example .env.local

# Edit .env.local
# NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Step 3: Verify Setup

```bash
# Check Node version
node --version  # Should be 20+

# Check TypeScript config
npx tsc --noEmit  # Should run (may have errors until code is written)

# Run linter
npm run lint  # Should run

# Run tests (will be empty initially)
npm run test  # Should show 0 tests
```

## Docker Setup

### Step 1: Verify Docker Installation

```bash
docker --version
docker-compose --version
```

### Step 2: Build and Start Services

```bash
# From project root
docker-compose up --build

# Or run in detached mode
docker-compose up -d
```

This will start:
- **PostgreSQL**: `localhost:5432`
- **Backend API**: `http://localhost:8000`
- **Frontend App**: `http://localhost:3000`

### Step 3: View Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f db
```

### Step 4: Stop Services

```bash
docker-compose down

# With volume cleanup (removes database data)
docker-compose down -v
```

## Verification

### Phase 0 Checkpoint ✅

Verify that the development environment is ready:

**1. Directory Structure Exists:**
```bash
ls -la
# Should see: backend/, frontend/, docker-compose.yml, .gitignore, README.md
```

**2. Backend Configuration:**
```bash
cd backend
ls -la
# Should see: requirements.txt, pyproject.toml, .env.example, pytest.ini
```

**3. Frontend Configuration:**
```bash
cd frontend
ls -la
# Should see: package.json, tsconfig.json, next.config.js, vitest.config.ts
```

**4. Docker Compose Works:**
```bash
docker-compose up
# All three services should start without errors
```

**5. Services Accessible:**
- Frontend: http://localhost:3000 (may show Next.js default page)
- Backend: http://localhost:8000 (may show 404 until routes added)
- Backend Docs: http://localhost:8000/docs (may show empty docs)

**6. Linters Run:**
```bash
# Backend
cd backend
ruff check .  # Should run

# Frontend
cd frontend
npm run lint  # Should run
```

**7. Tests Run:**
```bash
# Backend
cd backend
pytest  # Should show "collected 0 items"

# Frontend
cd frontend
npm run test  # Should run with 0 tests
```

**8. Environment Variables:**
- `.env` files are in `.gitignore`
- `.env.example` files exist with placeholders
- Can copy examples to create working `.env` files

### Troubleshooting

**Database connection fails:**
- Check DATABASE_URL format
- Verify Neon project is active
- Check firewall/network settings

**Docker build fails:**
- Clear cache: `docker-compose build --no-cache`
- Check Docker daemon is running
- Verify Docker Compose version

**Port conflicts:**
- Check if ports 3000, 5432, 8000 are available
- Change ports in docker-compose.yml if needed

**npm install fails:**
- Clear cache: `npm cache clean --force`
- Delete node_modules and package-lock.json, retry
- Check Node version is 20+

**pip install fails:**
- Upgrade pip: `pip install --upgrade pip`
- Check Python version is 3.13+
- Try with --no-cache-dir flag

## Next Steps

After Phase 0 setup is complete:

1. **Phase 1**: Implement database layer (models, migrations)
2. **Phase 2**: Build authentication backend (register, login, JWT)
3. **Phase 3**: Build task CRUD backend (API endpoints)
4. **Phase 4**: Build frontend authentication (login/register pages)
5. **Phase 5**: Build frontend task management (dashboard, CRUD UI)
6. **Phase 6**: Polish UI and responsive design
7. **Phase 7**: Testing and quality assurance
8. **Phase 8**: Deployment to production

## References

- **Main README**: `../README.md`
- **Implementation Plan**: `../specs/phase2-todo-web-app/plan.md`
- **Task Breakdown**: `../specs/phase2-todo-web-app/tasks.md`
- **Neon Documentation**: https://neon.tech/docs
- **FastAPI Documentation**: https://fastapi.tiangolo.com
- **Next.js Documentation**: https://nextjs.org/docs
