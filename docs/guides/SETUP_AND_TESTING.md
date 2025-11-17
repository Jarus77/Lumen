# Setup and Testing Guide

## Phase 1 MVP - What We've Built So Far

### Backend (Python Flask)
- ✅ Enhanced database models (User, Flask, Comment, Asset, CanvasElement, Tag)
- ✅ Authentication system with Flask-Login
- ✅ WebSocket support with Flask-SocketIO
- ✅ REST API for CRUD operations
- ✅ Real-time collaboration features

### Frontend (Vue 3)
- ✅ Pinia stores (auth, flask)
- ✅ Video player with timeline and comment markers
- ✅ Video recorder component (webcam/screen recording)
- ✅ Authentication views (login/register)
- ✅ Router with auth guards

---

## Step 1: Install Backend Dependencies

```bash
cd backend

# Install new dependencies
pip install -r requirements.txt

# If you get errors, try upgrading pip first:
pip install --upgrade pip
```

**Expected issues:**
- `psycopg2-binary` - This is for PostgreSQL. If you want to stick with SQLite for now, we can remove it.
- `eventlet` - Required for Flask-SocketIO

---

## Step 2: Install Frontend Dependencies

```bash
cd frontend

# Install new packages
npm install
```

This will install:
- `vue-router` (already had it)
- `pinia` (state management)
- `socket.io-client` (WebSocket)
- `video.js` (video player - we're using HTML5 instead)
- `recordrtc` (recording - we're using MediaRecorder API instead)

---

## Step 3: Test Backend

### A. Start the NEW backend

```bash
cd backend

# Run the new backend
python app_new.py
```

**Expected output:**
```
✅ Database initialized!
✅ Demo user created (username: demo, password: demo123)
🚀 Flask backend starting on http://localhost:5000
📡 WebSocket enabled for real-time collaboration
```

**Test endpoints:**

```bash
# 1. Health check
curl http://localhost:5000/api/health

# 2. Try to access flasks (should fail - not authenticated)
curl http://localhost:5000/api/flasks

# 3. Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"demo","password":"demo123"}' \
  -c cookies.txt

# 4. Get flasks (should work with cookie)
curl http://localhost:5000/api/flasks -b cookies.txt
```

---

## Step 4: Test Frontend

```bash
cd frontend

# Start dev server
npm run dev
```

**Expected output:**
```
VITE v5.x.x ready in xxx ms

➜  Local:   http://localhost:5173/
```

**What to test:**

1. **Open http://localhost:5173** - Should redirect to `/auth`
2. **Try to register** - Create a new account
3. **Try demo login** - username: `demo`, password: `demo123`
4. **Dashboard should load** - Empty for now
5. **Check browser console** - Look for errors

---

## Common Issues and Fixes

### Issue 1: CORS Errors
```
Access to XMLHttpRequest blocked by CORS policy
```
**Fix:** Backend is configured with CORS, but make sure `withCredentials: true` is set in frontend axios calls.

### Issue 2: Flask-SocketIO Not Starting
```
ModuleNotFoundError: No module named 'eventlet'
```
**Fix:**
```bash
pip install eventlet
```

### Issue 3: Database Errors
```
sqlalchemy.exc.OperationalError: no such table
```
**Fix:** Delete old database and let it recreate:
```bash
cd backend
rm instance/flask_app.db
python app_new.py
```

### Issue 4: Frontend Import Errors
```
Failed to resolve import 'pinia'
```
**Fix:**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

---

## Docker Setup (Recommended)

Let's create Docker configuration for easier deployment and development:

### Create Docker files:

**backend/Dockerfile**
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose port
EXPOSE 5000

# Run application
CMD ["python", "app_new.py"]
```

**frontend/Dockerfile**
```dockerfile
FROM node:20-alpine

WORKDIR /app

# Install dependencies
COPY package*.json ./
RUN npm install

# Copy application
COPY . .

# Expose port
EXPOSE 5173

# Run development server
CMD ["npm", "run", "dev", "--", "--host"]
```

**Root docker-compose.yml**
```yaml
version: '3.8'

services:
  backend:
    build: ./backend
    ports:
      - "5000:5000"
    volumes:
      - ./backend:/app
      - ./backend/instance:/app/instance
    environment:
      - FLASK_ENV=development
      - DATABASE_URL=sqlite:///flask_app.db

  frontend:
    build: ./frontend
    ports:
      - "5173:5173"
    volumes:
      - ./frontend:/app
      - /app/node_modules
    depends_on:
      - backend
    environment:
      - VITE_API_URL=http://localhost:5000

  # Optional: PostgreSQL for production
  # postgres:
  #   image: postgres:15-alpine
  #   environment:
  #     POSTGRES_DB: flask_db
  #     POSTGRES_USER: flask_user
  #     POSTGRES_PASSWORD: flask_pass
  #   volumes:
  #     - postgres_data:/var/lib/postgresql/data
  #   ports:
  #     - "5432:5432"

# volumes:
#   postgres_data:
```

**Run with Docker:**
```bash
# Build and start
docker-compose up --build

# Stop
docker-compose down
```

---

## Testing Checklist

### Backend Tests
- [ ] Health endpoint responds
- [ ] Can register new user
- [ ] Can login with demo account
- [ ] Can create Flask project
- [ ] Can fetch Flask projects
- [ ] WebSocket connects successfully

### Frontend Tests
- [ ] Login page loads
- [ ] Can register new account
- [ ] Can login with demo account
- [ ] Dashboard loads after login
- [ ] Can create new Flask (modal works)
- [ ] No console errors

### Integration Tests
- [ ] Frontend can connect to backend
- [ ] Authentication works end-to-end
- [ ] WebSocket connection establishes
- [ ] Can create Flask from frontend
- [ ] Can see created Flasks in dashboard

---

## Next Steps After Testing

Once Phase 1 is working:

1. **Update Dashboard View** - Show list of Flasks with new data
2. **Create Enhanced Flask Editor** - Integrate video player + recorder
3. **Test Video Recording** - Ensure webcam/screen capture works
4. **Test Real-time Features** - Open two browsers, test live updates
5. **Add File Upload** - For video file uploads (not just YouTube)

---

## Development Workflow

**Recommended approach:**

1. **Test after each major feature**
2. **Keep backend and frontend running in separate terminals**
3. **Check browser DevTools console frequently**
4. **Use React DevTools / Vue DevTools for debugging**
5. **Test with multiple browser tabs (simulate multiple users)**

**When you add a new feature:**
1. Write the backend route
2. Test it with `curl` or Postman
3. Write the frontend component
4. Test in browser
5. Fix any issues before moving on

---

## Debugging Tips

**Backend:**
```python
# Add debug prints
print(f"DEBUG: User {current_user.id} created flask")

# Check logs in terminal where backend is running
```

**Frontend:**
```javascript
// Add console logs
console.log('Auth store state:', authStore.$state)
console.log('Flask data:', flask)

// Use Vue DevTools in browser
```

**WebSocket:**
```javascript
// Monitor WebSocket events
socket.on('connect', () => console.log('✅ Connected'))
socket.on('disconnect', () => console.log('❌ Disconnected'))
```

---

## Want me to help test now?

I can:
1. Create a test script to verify backend endpoints
2. Fix any issues we encounter
3. Create missing components (Dashboard update, Editor)
4. Set up Docker if you want

What would you like to do first?
