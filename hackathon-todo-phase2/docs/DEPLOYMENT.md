# Deployment Runbook

Complete deployment guide for the Todo Web Application to production environments.

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Backend Deployment (Railway/Render)](#backend-deployment)
- [Frontend Deployment (Vercel)](#frontend-deployment)
- [Database Setup (Neon)](#database-setup)
- [Post-Deployment Verification](#post-deployment-verification)
- [Rollback Procedures](#rollback-procedures)
- [Troubleshooting](#troubleshooting)
- [Monitoring](#monitoring)

## Overview

### Architecture

```
User Browser
    ↓
Vercel (Frontend - Next.js)
    ↓
Railway/Render (Backend - FastAPI)
    ↓
Neon PostgreSQL (Database)
```

### Deployment Flow

1. Setup Neon PostgreSQL database
2. Deploy backend to Railway/Render
3. Run database migrations
4. Deploy frontend to Vercel
5. Configure CORS and environment variables
6. Verify end-to-end functionality

## Prerequisites

### Required Accounts

- [ ] GitHub account with repository access
- [ ] Neon account (https://neon.tech)
- [ ] Railway account (https://railway.app) OR Render account (https://render.com)
- [ ] Vercel account (https://vercel.com)

### Required Tools

- [ ] Git CLI
- [ ] Node.js 18+ (for local testing)
- [ ] Python 3.11+ (for local testing)
- [ ] Database client (psql, pgAdmin, or DBeaver)

### Pre-Deployment Checklist

- [ ] All tests passing locally
- [ ] Backend coverage >= 80%
- [ ] Security scans clean
- [ ] .env.example files documented
- [ ] README files complete
- [ ] Git repository pushed to GitHub

## Database Setup (Neon)

### Step 1: Create Neon Project

1. Go to https://console.neon.tech
2. Click "New Project"
3. Configure:
   - **Project Name**: `todo-web-app-prod`
   - **PostgreSQL Version**: 15 or later
   - **Region**: Choose closest to your users
4. Click "Create Project"

### Step 2: Get Connection String

1. In Neon dashboard, go to "Connection Details"
2. Copy the connection string:
   ```
   postgresql://user:password@ep-xxxxx.region.aws.neon.tech/neondb
   ```
3. For FastAPI, modify to use asyncpg:
   ```
   postgresql+asyncpg://user:password@ep-xxxxx.region.aws.neon.tech/neondb
   ```

### Step 3: Configure Database

1. Enable connection pooling (recommended)
2. Set connection limit: 20-50 connections
3. Enable "Autosuspend" to save costs during inactivity
4. Note the connection details for backend deployment

## Backend Deployment

### Option A: Railway Deployment

#### Step 1: Create Railway Project

1. Go to https://railway.app
2. Click "New Project"
3. Select "Deploy from GitHub repo"
4. Authorize Railway to access your repository
5. Select the todo app repository
6. Choose root directory: `/hackathon-todo-phase2/backend`

#### Step 2: Configure Environment Variables

In Railway dashboard, go to Variables and add:

```bash
# Database
DATABASE_URL=postgresql+asyncpg://user:pass@host/db

# Authentication (CRITICAL: Generate new key!)
SECRET_KEY=<run: openssl rand -hex 32>
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_HOURS=24

# Security
BCRYPT_ROUNDS=12

# CORS (Update with your Vercel URL)
CORS_ORIGINS=https://your-app.vercel.app,https://www.yourdomain.com

# Application
ENVIRONMENT=production

# Database Pool
DB_POOL_SIZE=20
DB_MAX_OVERFLOW=10
DB_POOL_TIMEOUT=30
```

#### Step 3: Configure Build & Deploy

Railway auto-detects Python. Verify settings:

- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `uvicorn src.main:app --host 0.0.0.0 --port $PORT`
- **Port**: Uses `$PORT` environment variable

Or use the `railway.json` and `Procfile` in the backend directory.

#### Step 4: Deploy

1. Railway automatically deploys on push to main
2. Monitor deployment logs
3. Wait for "Deployed successfully" message
4. Note the Railway URL: `https://your-app.railway.app`

#### Step 5: Run Database Migrations

```bash
# Option 1: Via Railway CLI
railway run alembic upgrade head

# Option 2: SSH into Railway container
railway shell
alembic upgrade head
exit

# Option 3: Trigger migration via API (if you set up endpoint)
curl -X POST https://your-app.railway.app/admin/migrate
```

### Option B: Render Deployment

#### Step 1: Create Web Service

1. Go to https://dashboard.render.com
2. Click "New +"" → "Web Service"
3. Connect GitHub repository
4. Configure:
   - **Name**: `todo-backend`
   - **Root Directory**: `hackathon-todo-phase2/backend`
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn src.main:app --host 0.0.0.0 --port $PORT`

#### Step 2: Configure Environment Variables

Same as Railway (see above).

#### Step 3: Deploy

Render automatically deploys on push to main.

### Step 6: Verify Backend Deployment

```bash
# Check health endpoint
curl https://your-backend-url.railway.app/health
# Expected: {"status": "healthy"}

# Check API docs
open https://your-backend-url.railway.app/docs

# Test registration
curl -X POST https://your-backend-url.railway.app/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"test123456","name":"Test User"}'
```

## Frontend Deployment (Vercel)

### Step 1: Create Vercel Project

1. Go to https://vercel.com/dashboard
2. Click "Add New..." → "Project"
3. Import Git Repository
4. Select your todo app repository
5. Configure:
   - **Framework Preset**: Next.js (auto-detected)
   - **Root Directory**: `hackathon-todo-phase2/frontend`
   - **Build Command**: `npm run build` (auto-detected)
   - **Output Directory**: `.next` (auto-detected)

### Step 2: Configure Environment Variables

Add in Vercel project settings → Environment Variables:

```bash
NEXT_PUBLIC_API_URL=https://your-backend.railway.app
NODE_ENV=production
```

**Important**: Variables starting with `NEXT_PUBLIC_` are exposed to the browser.

### Step 3: Deploy

1. Click "Deploy"
2. Vercel builds and deploys automatically
3. Wait for "Deployment Ready" message
4. Note the Vercel URL: `https://your-app.vercel.app`

### Step 4: Configure Custom Domain (Optional)

1. In Vercel project settings → Domains
2. Add your custom domain
3. Configure DNS:
   - **A Record**: Points to Vercel IP
   - **CNAME**: Points to `cname.vercel-dns.com`
4. Wait for DNS propagation (up to 24 hours)

### Step 5: Update Backend CORS

Update Railway/Render environment variable:

```bash
CORS_ORIGINS=https://your-app.vercel.app,https://www.yourdomain.com
```

Redeploy backend for CORS changes to take effect.

### Step 6: Verify Frontend Deployment

```bash
# Open frontend
open https://your-app.vercel.app

# Check console for errors
# - Open browser DevTools
# - Check Console tab
# - Check Network tab for API calls
```

## Post-Deployment Verification

### Automated Tests

```bash
# Test backend API
curl https://your-backend.railway.app/health
curl https://your-backend.railway.app/docs

# Test frontend
curl -I https://your-app.vercel.app
# Should return 200 OK
```

### Manual QA Checklist

- [ ] **Frontend loads** without errors
- [ ] **Registration flow** works
  - Navigate to /register
  - Create account with email/password
  - Redirected to dashboard
- [ ] **Login flow** works
  - Logout if logged in
  - Navigate to /login
  - Login with test credentials
  - Redirected to dashboard
- [ ] **Task CRUD** works
  - Create new task
  - Edit task title
  - Mark task complete
  - Delete task
- [ ] **Data isolation** works
  - Create second user
  - Verify users can't see each other's tasks
- [ ] **Authentication** persists
  - Refresh page → still logged in
  - Close tab → reopen → still logged in
- [ ] **Logout** works
  - Click logout
  - Redirected to login
  - Can't access dashboard

### Security Checks

- [ ] **HTTPS enforced** on both frontend and backend
- [ ] **CORS configured** correctly (no CORS errors in browser)
- [ ] **JWT validation** working (401 on invalid token)
- [ ] **Password hashing** working (can't see plain passwords)
- [ ] **SQL injection** prevented (test with `' OR '1'='1`)
- [ ] **XSS prevention** working (test with `<script>alert(1)</script>`)

### Performance Checks

```bash
# Frontend performance (Lighthouse)
npm install -g lighthouse
lighthouse https://your-app.vercel.app --view

# Backend performance
# Test p95 latency < 500ms for auth, < 200ms for CRUD
ab -n 100 -c 10 https://your-backend.railway.app/health
```

## Rollback Procedures

### Backend Rollback (Railway)

1. Go to Railway dashboard → Deployments
2. Find previous working deployment
3. Click "Redeploy" on that deployment
4. Monitor logs for successful rollback

### Backend Rollback (Render)

1. Go to Render dashboard → Deploys
2. Find previous working deployment
3. Click "Redeploy" on that commit
4. Monitor logs for successful rollback

### Database Rollback

```bash
# Rollback one migration
railway run alembic downgrade -1

# Rollback to specific revision
railway run alembic downgrade <revision_id>

# Check current revision
railway run alembic current
```

**WARNING**: Database rollbacks can cause data loss. Always backup first!

### Frontend Rollback (Vercel)

1. Go to Vercel dashboard → Deployments
2. Find previous working deployment
3. Click "..." → "Promote to Production"
4. Instant rollback (no rebuild needed)

## Troubleshooting

### Backend Issues

#### Backend Not Starting

```bash
# Check logs
railway logs

# Common issues:
# 1. DATABASE_URL incorrect → Verify connection string
# 2. Missing SECRET_KEY → Check environment variables
# 3. Port binding → Railway sets $PORT automatically

# Test locally with production settings
export DATABASE_URL=<neon-url>
export SECRET_KEY=<your-key>
uvicorn src.main:app --port 8000
```

#### Database Connection Errors

```bash
# Test connection
psql "postgresql+asyncpg://user:pass@host/db"

# Check:
# 1. Connection string format (asyncpg for FastAPI)
# 2. Database exists
# 3. User has permissions
# 4. IP allowlist (Neon allows all by default)
```

#### Migration Failures

```bash
# Check current revision
alembic current

# Check pending migrations
alembic history

# Force revision (DANGER: Only if you know what you're doing)
alembic stamp head

# Rollback and retry
alembic downgrade -1
alembic upgrade head
```

### Frontend Issues

#### Frontend Shows Blank Page

```bash
# Check browser console for errors
# Common issues:
# 1. API URL incorrect → Check NEXT_PUBLIC_API_URL
# 2. CORS errors → Check backend CORS_ORIGINS
# 3. Build errors → Check Vercel build logs

# Test build locally
npm run build
npm start
```

#### API Calls Failing

```bash
# Check:
# 1. NEXT_PUBLIC_API_URL set correctly
# 2. Backend is running and healthy
# 3. CORS configured on backend
# 4. Network tab in DevTools for error details

# Test API directly
curl https://your-backend.railway.app/health
```

#### Authentication Not Working

```bash
# Check:
# 1. JWT token being sent (Network tab → Headers)
# 2. Token format: "Bearer <token>"
# 3. Token not expired (24 hour default)
# 4. SECRET_KEY matches between login and validation

# Debug JWT
# Use https://jwt.io to decode token and check payload
```

### Common Errors

| Error | Cause | Solution |
|-------|-------|----------|
| 503 Service Unavailable | Backend not started | Check Railway/Render logs |
| CORS Error | Origins not configured | Update CORS_ORIGINS env var |
| 401 Unauthorized | Invalid/expired token | Login again |
| 404 Not Found | Wrong API URL | Check NEXT_PUBLIC_API_URL |
| 500 Internal Server Error | Backend exception | Check Railway/Render logs |
| Database connection timeout | Connection pool exhausted | Increase DB_POOL_SIZE |

## Monitoring

### Health Checks

Setup automated health checks:

```bash
# Backend health
curl https://your-backend.railway.app/health

# Frontend health
curl -I https://your-app.vercel.app

# Setup cron job or use UptimeRobot/Pingdom
```

### Logging

**Railway/Render**:
- View logs in dashboard
- Set up log drains for persistent storage
- Configure alerts for errors

**Vercel**:
- View function logs in dashboard
- Integration with Datadog, LogRocket, etc.

### Error Tracking

Recommended tools:
- **Sentry**: Error tracking and performance monitoring
- **LogRocket**: Session replay
- **Datadog**: Full-stack monitoring

### Metrics to Monitor

- **Response Times**: p50, p95, p99
- **Error Rate**: 5xx errors per minute
- **Uptime**: Target 99.9%
- **Database**: Connection pool usage, query times
- **Frontend**: Core Web Vitals (LCP, FID, CLS)

## Maintenance

### Regular Tasks

**Daily**:
- [ ] Check error logs
- [ ] Monitor uptime

**Weekly**:
- [ ] Review performance metrics
- [ ] Check security advisories
- [ ] Update dependencies if needed

**Monthly**:
- [ ] Database backup and test restore
- [ ] Review and rotate secrets
- [ ] Capacity planning

### Updating Dependencies

```bash
# Backend
pip list --outdated
pip install -U <package>
pip freeze > requirements.txt

# Frontend
npm outdated
npm update
npm audit fix

# Test after updates!
```

### Scaling

**Backend (Railway)**:
- Increase instances (horizontal scaling)
- Upgrade plan for more resources (vertical scaling)
- Setup database read replicas

**Frontend (Vercel)**:
- Automatic scaling (handles traffic spikes)
- Edge caching for static assets
- ISR for dynamic content

## Security Best Practices

- [ ] Rotate SECRET_KEY every 90 days
- [ ] Use different keys for dev/staging/prod
- [ ] Enable 2FA on all deployment accounts
- [ ] Restrict database access to application IPs only
- [ ] Regular security scans with Bandit
- [ ] Keep dependencies updated
- [ ] Monitor for vulnerabilities (npm audit, safety check)
- [ ] Set up SSL/TLS (automatic on Vercel/Railway)
- [ ] Configure security headers (HSTS, CSP, X-Frame-Options)

## Support

For deployment issues:
- **Railway**: https://railway.app/help
- **Render**: https://render.com/docs
- **Vercel**: https://vercel.com/support
- **Neon**: https://neon.tech/docs

## Appendix

### Environment Variables Reference

See:
- `backend/.env.example` - Backend environment variables
- `frontend/.env.local.example` - Frontend environment variables

### Deployment Checklist PDF

Print and use for each deployment:
- [ ] Neon database created
- [ ] Backend deployed to Railway/Render
- [ ] Migrations run
- [ ] Frontend deployed to Vercel
- [ ] CORS configured
- [ ] All QA tests passing
- [ ] Monitoring configured
- [ ] Documentation updated
