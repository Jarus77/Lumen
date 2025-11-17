# 🚀 Quick Start Guide - Flask Video Collaboration

## What We've Built (Phase 1 MVP)

You now have a working foundation for your Flask clone with:
- ✅ User authentication (register/login)
- ✅ Video player with timeline
- ✅ Video/screen recording for comments
- ✅ Real-time collaboration (WebSocket)
- ✅ Comment system with timeline markers
- ✅ Modern Vue 3 frontend with Pinia state management

---

## Option 1: Quick Start (Without Docker)

### Step 1: Install Backend Dependencies

```bash
cd backend

# Create virtual environment (if not exists)
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Mac/Linux
# OR
venv\Scripts\activate  # On Windows

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Start Backend

```bash
# Make sure you're in backend folder with venv activated
python app_new.py
```

**Expected output:**
```
✅ Database initialized!
✅ Demo user created (username: demo, password: demo123)
🚀 Flask backend starting on http://localhost:5000
📡 WebSocket enabled for real-time collaboration
```

**Keep this terminal running!**

### Step 3: Test Backend (Optional but Recommended)

Open a NEW terminal:

```bash
cd backend

# Activate venv
source venv/bin/activate

# Run test script
python test_api.py
```

This will test all endpoints and show you if everything works!

### Step 4: Install Frontend Dependencies

Open a NEW terminal:

```bash
cd frontend

# Install packages
npm install
```

### Step 5: Start Frontend

```bash
# Still in frontend folder
npm run dev
```

**Expected output:**
```
VITE v5.x.x ready in xxx ms
➜  Local:   http://localhost:5173/
```

### Step 6: Test the App!

1. Open browser: **http://localhost:5173**
2. You'll be redirected to login page
3. Try demo account:
   - Username: `demo`
   - Password: `demo123`
4. Or register a new account
5. After login, you'll see the dashboard (empty for now)

---

## Option 2: Docker (Recommended for Easy Setup)

### Prerequisites
- Install Docker Desktop: https://www.docker.com/products/docker-desktop

### Start Everything with One Command

```bash
# From the root folder (flask-reengineering)
docker-compose up --build
```

This will:
- Build backend and frontend containers
- Start both services
- Set up networking between them

**Access the app:**
- Frontend: http://localhost:5173
- Backend: http://localhost:5000

**Stop everything:**
```bash
docker-compose down
```

---

## Testing Checklist

Once everything is running:

### ✅ Backend Tests
1. Visit: http://localhost:5000/api/health
   - Should show: `{"status": "Backend is running!", ...}`

### ✅ Frontend Tests
1. Visit: http://localhost:5173
2. Should see login page (blue/purple gradient)
3. Click "Register" tab
4. Create a new account
5. Should redirect to dashboard
6. Click "+ New Flask" button
7. Create a test project with a YouTube URL
8. Should create successfully!

### ✅ Browser Console
- Open DevTools (F12)
- Check Console tab
- Should see: `✅ WebSocket connected`

---

## Common Issues & Fixes

### Issue 1: Port Already in Use

```
Error: Port 5000 is already in use
```

**Fix:**
```bash
# Find what's using port 5000
lsof -ti:5000 | xargs kill -9

# Or change port in backend/app_new.py:
# socketio.run(app, debug=True, port=5001)
```

### Issue 2: Module Not Found (Backend)

```
ModuleNotFoundError: No module named 'flask_socketio'
```

**Fix:**
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

### Issue 3: Cannot Find Module (Frontend)

```
Failed to resolve import 'pinia'
```

**Fix:**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### Issue 4: CORS Errors in Browser

```
Access to XMLHttpRequest blocked by CORS policy
```

**Fix:** Make sure backend is running and you're using `http://localhost:5173` (not `127.0.0.1`)

### Issue 5: WebSocket Not Connecting

Check browser console. If you see errors:

**Fix:**
```bash
cd backend
pip install eventlet python-socketio flask-socketio
```

---

## What's Next?

After verifying Phase 1 works:

### Immediate Next Steps:
1. ✅ Update Dashboard View - Show created Flasks nicely
2. ✅ Create Full Flask Editor View - Integrate video player + recorder
3. ✅ Test Video Recording - Ensure webcam works
4. ✅ Test Real-time Features - Open 2 browser tabs

### Phase 2 (Canvas & Advanced Features):
- Timeline canvas with drawings
- File upload for videos
- Comment threading and replies
- Tagging system
- Sharing & permissions

---

## Development Tips

### Keep 3 Terminals Open:

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate
python app_new.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

**Terminal 3 - Commands/Testing:**
```bash
# Use this for git, testing, etc.
```

### Quick Restart:
```bash
# Backend: Ctrl+C then:
python app_new.py

# Frontend: Ctrl+C then:
npm run dev
```

### Check Logs:
- Backend logs appear in Terminal 1
- Frontend logs in Terminal 2
- Browser logs in DevTools Console (F12)

---

## Need Help?

1. **Backend not starting?**
   - Check `backend/instance/flask_app.db` exists
   - Try deleting it and restart

2. **Frontend not loading?**
   - Clear browser cache
   - Try incognito/private window

3. **Still stuck?**
   - Check SETUP_AND_TESTING.md for detailed troubleshooting
   - Look at browser console for errors
   - Check backend terminal for error messages

---

## Ready to Start?

Choose your path:
- **Easy:** Follow "Option 1: Quick Start"
- **Cleaner:** Follow "Option 2: Docker"

Then come back and we'll continue building features! 🚀
