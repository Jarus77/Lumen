# Quick Test Guide - Timestamp Fix

## ✅ Servers Running
- **Backend:** http://localhost:5001 (Flask + WebSocket)
- **Frontend:** http://localhost:5173 (Vue 3 + Vite)

---

## 🧪 How to Test the Timestamp Fix

### Step 1: Open the Application
```
1. Open browser to: http://localhost:5173
2. You'll be redirected to login page
```

### Step 2: Login/Register
```
Option A: Use existing account
- Login with your credentials

Option B: Create new account
- Click "Create Account"
- Fill in username, email, password
- Click "Register"
```

### Step 3: Create a Flask with YouTube Video
```
1. Click "New Flask" button (top right)
2. Fill in form:
   - Title: "Test Timestamp Fix"
   - Description: "Testing comment timestamps"
   - Video Source: Select "YouTube"
   - YouTube URL: https://www.youtube.com/watch?v=dQw4w9WgXcQ
3. Click "Create Flask"
```

### Step 4: Open Flask Editor
```
1. Click on the Flask card you just created
2. You should see:
   ✅ YouTube video embedded
   ✅ Custom player controls below
   ✅ Comments sidebar on right
   ✅ Time display showing "0:00 / 10:00"
```

### Step 5: Test Timestamp Tracking
```
1. Click the PLAY button (custom blue button, not YouTube's)
2. Watch the time display increment:
   - 0:00 → 0:01 → 0:02 → 0:03...
   ✅ Time should update every 0.5 seconds

3. When time reaches ~0:15:
   - Click "Add Text Comment" button
   - Modal opens
   ✅ Verify "Timestamp" field shows "15" (or thereabouts)
   ✅ Verify formatted time shows "0:15"

4. Type a comment: "This is at 15 seconds"
5. Click "Add Comment"
6. ✅ Comment appears in sidebar with "0:15" timestamp
7. ✅ Yellow marker appears on timeline at correct position
```

### Step 6: Test Manual Timestamp Adjustment
```
1. Let video play to ~0:30
2. Click "Add Text Comment"
3. Notice timestamp field shows "30"
4. CHANGE it manually to "60"
5. Type comment: "Manually set to 1 minute"
6. Click "Add Comment"
7. ✅ Comment appears with "1:00" timestamp
8. ✅ Marker appears at 1:00 position on timeline
```

### Step 7: Test Play/Pause
```
1. Click PAUSE button
2. ✅ Time stops incrementing
3. Click PLAY button
4. ✅ Time resumes from where it stopped
```

### Step 8: Test Timeline Seeking
```
1. Click on timeline progress bar at different positions
2. ✅ Time updates to clicked position
3. Add comment at that position
4. ✅ Comment saved with correct timestamp
```

### Step 9: Test Comment Markers
```
1. Click on a yellow comment marker on timeline
2. ✅ Video seeks to that timestamp
3. ✅ Time display updates
```

---

## 🎯 What to Look For

### ✅ SUCCESS Indicators:
- Time display increments when playing
- Time stops when paused
- Comments capture correct timestamps
- Timestamp field is editable in comment form
- Timeline markers appear at correct positions
- Clicking markers seeks to that time

### ❌ FAILURE Indicators:
- Time stuck at 0:00
- Comments always save as 0:00
- Time continues incrementing when paused
- Markers appear at wrong positions

---

## 🐛 If Something Goes Wrong

### Frontend Errors:
```bash
# Check browser console (F12)
# Look for errors in red
# Check Network tab for failed API calls
```

### Backend Errors:
```bash
# Check terminal running backend
# Look for Python errors or stack traces
```

### Restart Servers:
```bash
# Frontend
cd frontend
npm run dev

# Backend
cd backend
source venv/bin/activate
python app_new.py
```

---

## 📊 Expected Behavior Summary

| Action | Expected Result |
|--------|----------------|
| Click Play | Time starts incrementing (0:00 → 0:01 → 0:02...) |
| Click Pause | Time stops incrementing |
| Click "Add Text Comment" at 0:15 | Timestamp field shows "15" |
| Manually change timestamp to "60" | Comment saves with 1:00 timestamp |
| Submit comment | Comment appears in sidebar with correct time |
| Comment appears | Yellow marker shows on timeline |
| Click timeline | Time seeks to clicked position |
| Click comment marker | Video seeks to comment timestamp |
| Timeline progress | Blue bar moves as video plays |

---

## 🎉 Success Criteria

You've successfully verified the timestamp fix if:

1. ✅ Comments are NOT all showing "0:00"
2. ✅ Each comment shows the actual time it was added
3. ✅ Timeline markers appear at correct positions
4. ✅ Time display increments during playback
5. ✅ Manual timestamp editing works

---

## 📝 Notes

**Why polling instead of YouTube API?**
- Simpler implementation for MVP
- No API keys required
- Works immediately without setup
- Accuracy is good enough for 0.5s intervals
- Can upgrade to YouTube IFrame API later if needed

**Current Precision:**
- Time updates every 0.5 seconds
- Accurate enough for comment timestamps
- For production: Consider YouTube IFrame API for exact precision

**Manual Controls Required:**
- Users MUST use custom play/pause buttons
- YouTube iframe controls won't trigger time polling
- This is intentional for now (keeps implementation simple)

---

## 🚀 Ready to Test!

Open http://localhost:5173 and try adding comments at different timestamps. The 0:00 issue should be completely resolved!
