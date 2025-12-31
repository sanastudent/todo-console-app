# 🎯 Todo App - Complete User Guide

## ✅ SYSTEM STATUS: FULLY OPERATIONAL

Both backend and frontend servers are running and all features are working!

### Servers Running:
- ✅ **Backend API**: http://localhost:8000 (FastAPI)
- ✅ **Frontend**: http://localhost:3001 (Next.js)
- ✅ **Database**: SQLite (test.db)
- ✅ **API Docs**: http://localhost:8000/docs

---

## 🚨 IMPORTANT: Account for Mrspraise786@gmail.com

### Current Status:
The email `Mrspraise786@gmail.com` is **already registered** in the database, but the password you're trying doesn't match.

### Solution Options:

#### Option 1: Register with a New Email (RECOMMENDED)
Since you can't remember the old password, create a fresh account:

1. Go to http://localhost:3001
2. Click "create a new account"
3. Use details:
   - **Name**: Mrs Praise
   - **Email**: `mrspraise786@gmail.com` (different case) OR `praise786@gmail.com` OR any other email
   - **Password**: `SecurePass123!` (or any password you'll remember)
4. Click "Create account"
5. You'll be automatically logged in!

#### Option 2: Reset Database (If you want to use exact same email)
**Warning**: This will delete ALL existing data!

1. Stop the backend server (Ctrl+C in backend terminal)
2. Delete database:
   ```bash
   cd hackathon-todo-phase2/backend
   rm test.db
   python create_db.py
   ```
3. Restart backend:
   ```bash
   python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
   ```
4. Now register with `Mrspraise786@gmail.com` and new password

---

## 🎯 Complete Feature Guide

### 1. User Registration ✅
**What it does**: Creates a new account with JWT authentication

**How to use**:
1. Navigate to http://localhost:3001
2. Click "create a new account" link
3. Fill in form:
   - Name: Your full name
   - Email: Valid email address
   - Password: Minimum 8 characters
   - Confirm Password: Must match
4. Click "Create account"

**Expected result**:
- ✅ Account created
- ✅ JWT token saved to localStorage
- ✅ Automatically redirected to dashboard
- ✅ See your empty task list

**Backend endpoint**: `POST /auth/register`

---

### 2. User Login ✅
**What it does**: Authenticates existing users

**How to use**:
1. Go to http://localhost:3001/login
2. Enter your email and password
3. Click "Sign in"

**Expected result**:
- ✅ JWT token saved
- ✅ Redirected to dashboard
- ✅ See your task list

**Backend endpoint**: `POST /auth/login`

---

### 3. View All Tasks ✅
**What it does**: Shows all your tasks with full details

**How to use**:
- Automatically loaded when dashboard opens
- Each task shows:
  - ✅ Title
  - ✅ Description
  - ✅ Status (pending/completed)
  - ✅ Created date
  - ✅ Completed date (if done)
  - ✅ Checkbox to toggle completion
  - ✅ Edit button
  - ✅ Delete button

**Expected result**:
- ✅ Task list displays all your tasks
- ✅ Empty state if no tasks
- ✅ Tasks sorted by creation date

**Backend endpoint**: `GET /tasks`

---

### 4. Create Task ✅
**What it does**: Adds a new task to your list

**How to use**:
1. On dashboard, find "Add Task" form at top
2. Enter task title (required)
3. Enter description (optional)
4. Click "Add Task"

**Example**:
- Title: "Buy groceries"
- Description: "Milk, eggs, bread, cheese"

**Expected result**:
- ✅ Task appears in list immediately
- ✅ Shows as "pending" status
- ✅ Form clears for next task
- ✅ Shows created date

**Backend endpoint**: `POST /tasks`

---

### 5. Edit Task ✅
**What it does**: Updates title and description of existing task

**How to use**:
1. Find task you want to edit
2. Click "Edit" button
3. Modal opens with current values
4. Modify title and/or description
5. Click "Save"

**Or to cancel**:
- Click "Cancel" to close without saving

**Expected result**:
- ✅ Modal opens with pre-filled data
- ✅ Changes save immediately
- ✅ Task updates in list
- ✅ Modal closes

**Backend endpoint**: `PATCH /tasks/{id}`

---

### 6. Toggle Task Completion ✅
**What it does**: Marks task as complete or incomplete

**How to use**:
1. Find task in list
2. Click checkbox next to task title

**Visual feedback**:
- ✅ Checked = Task completed
- ✅ Title gets strikethrough
- ✅ Text becomes gray
- ✅ Shows "Completed: [date]"
- ✅ Unchecked = Task pending
- ✅ Normal text style
- ✅ Shows "Created: [date]"

**Expected result**:
- ✅ Status toggles immediately
- ✅ Visual style updates
- ✅ Date changes
- ✅ Can toggle back and forth

**Backend endpoint**: `POST /tasks/{id}/complete`

---

### 7. Delete Task ✅
**What it does**: Permanently removes task

**How to use**:
1. Find task you want to delete
2. Click red "Delete" button
3. Task disappears immediately

**Note**: No confirmation dialog - deletion is instant!

**Expected result**:
- ✅ Task removed from list immediately
- ✅ No way to undo (permanent)

**Backend endpoint**: `DELETE /tasks/{id}`

---

### 8. Logout ✅
**What it does**: Ends your session

**How to use**:
1. Click "Logout" button in top-right corner
2. Redirected to login page

**Expected result**:
- ✅ JWT token cleared from localStorage
- ✅ Redirected to login page
- ✅ Must log in again to see tasks

---

## 🧪 Step-by-Step Testing Guide

### Test Flow (5 minutes):

**Step 1: Register**
```
URL: http://localhost:3001
Action: Click "create a new account"
Input:
  - Name: Test User
  - Email: test$(date)@example.com
  - Password: TestPass123!
  - Confirm: TestPass123!
Expected: Redirect to dashboard, empty task list
```

**Step 2: Create First Task**
```
Action: Fill "Add Task" form
Input:
  - Title: Buy groceries
  - Description: Milk, eggs, bread
Expected: Task appears below form
```

**Step 3: Create Second Task**
```
Input:
  - Title: Finish homework
  - Description: Math chapter 5
Expected: Second task in list
```

**Step 4: Create Third Task**
```
Input:
  - Title: Call dentist
  - Description: Schedule checkup
Expected: Three tasks total
```

**Step 5: Edit Task**
```
Action: Click "Edit" on "Finish homework"
Input: Change title to "Complete homework"
Expected: Title updates in list
```

**Step 6: Toggle Completion**
```
Action: Click checkbox on "Buy groceries"
Expected:
  - Checkbox checked
  - Text has strikethrough
  - Gray color
  - Shows "Completed: [today]"
```

**Step 7: Un-toggle**
```
Action: Click checkbox again
Expected:
  - Checkbox unchecked
  - Strikethrough removed
  - Normal color
```

**Step 8: Delete Task**
```
Action: Click "Delete" on "Call dentist"
Expected: Task disappears, 2 tasks remain
```

**Step 9: Logout**
```
Action: Click "Logout"
Expected: Redirect to login page
```

**Step 10: Login Again**
```
Input: Same email and password
Expected: See same 2 tasks from before
```

---

## 🔍 Troubleshooting

### Problem: "Email already registered"
**Solution**: Email is already in database. Options:
1. Use different email for new account
2. Try to remember original password
3. Reset database (see "Reset Database" above)

### Problem: "Incorrect email or password"
**Solution**:
1. Check email spelling (case-sensitive!)
2. Check password is correct
3. Try registering with new email if forgotten

### Problem: Tasks not loading
**Solution**:
1. Check browser console (F12) for errors
2. Verify you're logged in (check for token in localStorage)
3. Try logout and login again
4. Check backend is running: http://localhost:8000/health

### Problem: Can't create tasks
**Solution**:
1. Check browser console for errors
2. Verify backend is running
3. Check JWT token exists in localStorage
4. Try logout and login again

### Problem: Backend not responding
**Solution**:
```bash
# Check if backend is running
curl http://localhost:8000/health

# If not, restart it
cd hackathon-todo-phase2/backend
python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

### Problem: Frontend not loading
**Solution**:
```bash
# Check if frontend is running
curl http://localhost:3001/api/health

# If not, restart it
cd hackathon-todo-phase2/frontend
npm run dev:auto
```

---

## 📊 Technical Details

### Authentication Flow
1. **Register/Login** → Backend creates JWT token
2. **Frontend** → Saves token to localStorage
3. **API Requests** → Token sent in `Authorization: Bearer {token}` header
4. **Backend** → Verifies token, returns user's data only
5. **User Isolation** → Each user sees only their own tasks

### Database Schema
```sql
users (
  id UUID PRIMARY KEY,
  email VARCHAR UNIQUE,
  name VARCHAR,
  password_hash VARCHAR,
  created_at TIMESTAMP,
  updated_at TIMESTAMP
)

tasks (
  id UUID PRIMARY KEY,
  user_id UUID FOREIGN KEY → users.id,
  title VARCHAR(100),
  description VARCHAR(500),
  status VARCHAR(20), -- 'pending' or 'completed'
  created_at TIMESTAMP,
  updated_at TIMESTAMP,
  completed_at TIMESTAMP NULL
)
```

### API Endpoints
```
Authentication:
  POST /auth/register → Create account
  POST /auth/login → Get JWT token
  GET /auth/me → Get current user

Tasks (all require JWT):
  GET /tasks → List all user's tasks
  POST /tasks → Create new task
  GET /tasks/{id} → Get single task
  PATCH /tasks/{id} → Update task
  POST /tasks/{id}/complete → Mark complete
  DELETE /tasks/{id} → Delete task

System:
  GET / → API info
  GET /health → Health check
  GET /docs → Swagger UI
```

---

## ✅ Feature Verification Checklist

Use this to verify everything works:

- [ ] Can register new account
- [ ] Can login with credentials
- [ ] Dashboard loads and shows empty state
- [ ] Can create task with title only
- [ ] Can create task with title and description
- [ ] Task appears in list immediately
- [ ] Can see task details (title, description, dates)
- [ ] Can click Edit button
- [ ] Edit modal opens with current data
- [ ] Can modify title
- [ ] Can modify description
- [ ] Changes save when clicking Save
- [ ] Can cancel edit without saving
- [ ] Can click checkbox to mark complete
- [ ] Task shows strikethrough when complete
- [ ] Shows "Completed: [date]" when done
- [ ] Can uncheck to mark incomplete again
- [ ] Can click Delete button
- [ ] Task disappears immediately
- [ ] Can create multiple tasks
- [ ] All tasks show in list
- [ ] Can logout
- [ ] Can login again
- [ ] Tasks persist after logout/login
- [ ] Each user only sees their own tasks

---

## 🎊 Success!

Your Phase II Todo application is **fully functional** with:
- ✅ Complete authentication (register/login/logout)
- ✅ Full CRUD operations (Create, Read, Update, Delete)
- ✅ Task completion toggling
- ✅ User data isolation
- ✅ RESTful API design
- ✅ Modern responsive UI
- ✅ JWT security
- ✅ Persistent storage

**Access your app**: http://localhost:3001

**View API docs**: http://localhost:8000/docs

---

**For Mrspraise786@gmail.com**: Just register with a new email or reset the database to use your preferred email!
