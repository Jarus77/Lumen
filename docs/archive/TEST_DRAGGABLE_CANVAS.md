# Draggable Canvas - Test Guide

## ✅ Integration Complete!

All code changes have been made. The draggable canvas is now fully integrated into your Flask app.

---

## 🚀 Quick Start

### Step 1: Start Backend
```bash
cd backend
source venv/bin/activate  # On Mac/Linux
# venv\Scripts\activate   # On Windows
python app_new.py
```

**Expected output:**
```
✅ Database initialized!
🚀 Flask backend starting on http://localhost:5001
```

### Step 2: Start Frontend
Open a NEW terminal:
```bash
cd frontend
npm run dev
```

**Expected output:**
```
VITE v5.x.x ready in xxx ms
➜  Local:   http://localhost:5173/
```

---

## 🧪 Testing Checklist

### Test 1: Basic Canvas Display
1. Open browser: `http://localhost:5173`
2. Login with: `demo` / `demo123`
3. Click on an existing Flask (or create new one with YouTube video)
4. **✅ You should see:**
   - Dotted grid background (black with white dots)
   - Timeline ruler at top with time markers (15s, 30s, 1m...)
   - Blue playhead indicator moving as video plays
   - Comment input box at bottom

### Test 2: Add Comment
1. Play the video for a few seconds
2. Pause at any point (e.g., 0:15)
3. Type a comment in the input box at bottom
4. Press Enter or click "Add" button
5. **✅ You should see:**
   - Comment card appears on canvas
   - Comment positioned based on timestamp
   - Blue marker appears on timeline ruler
   - Console shows: "✅ Comment #X moved to (Y, Z)"

### Test 3: Drag Comment (Main Feature!)
1. Click and hold on a comment card
2. Drag it to a new position on the canvas
3. Release mouse
4. **✅ You should see:**
   - Comment moves smoothly while dragging
   - Opacity slightly reduced during drag
   - Console shows: `✅ Comment #X moved to (Y, Z)`
5. Refresh the page
6. **✅ Comment should stay in the new position!**

### Test 4: Timeline Features
1. **Click timeline ruler** - Video should seek to that time
2. **Hover over comment marker** - Tooltip should appear with comment preview
3. **Click comment marker** - Video should jump to that timestamp
4. **Watch playhead** - Should move smoothly as video plays

### Test 5: Zoom Controls
1. Look for zoom controls at bottom right (in comment input area)
2. Click **zoom in (+)** button
   - Canvas should scale up
   - Comments should get larger
3. Click **zoom out (-)** button
   - Canvas should scale down
4. Click **reset** button
   - Canvas should return to 100%
5. **✅ Zoom level indicator** should show percentage (e.g., "50%", "100%", "150%")

### Test 6: Edit/Delete Comments
1. Click the **3-dot menu** (⋮) on a comment card
2. Click **"Edit"**
   - Modal should open with comment text
   - Edit the text
   - Click "Save Changes"
   - **✅ Comment text should update**
3. Click 3-dot menu again
4. Click **"Delete"**
   - Confirmation dialog should appear
   - Click OK
   - **✅ Comment should disappear**

### Test 7: Video Comments (If you have any)
1. If you have video comments with thumbnails
2. **✅ You should see:**
   - Video thumbnail in comment card
   - Play button overlay
   - Duration indicator (e.g., "0:18")
   - Click to play (if implemented)

---

## 🎨 Visual Verification

### Canvas Design Checklist
- [ ] Background is pure black (#0A0A0A)
- [ ] White dots in a grid pattern (28px spacing)
- [ ] Comment cards have dark gray background with blur effect
- [ ] Cards have subtle white border
- [ ] Timeline ruler has time markers every 15-60 seconds
- [ ] Playhead is blue gradient with white circle on top
- [ ] Comment markers on timeline are gradient bars
- [ ] Hover tooltips show comment previews
- [ ] Zoom controls visible at bottom
- [ ] Empty state shows when no comments

---

## 🐛 Troubleshooting

### Issue 1: Comments Not Appearing
**Symptoms:** Canvas is empty, no comments show up
**Fix:**
1. Check browser console for errors
2. Verify backend is running on port 5001
3. Try adding a new comment
4. Check Network tab - API call to `/api/flasks/{id}/comments` should succeed

### Issue 2: Dragging Doesn't Work
**Symptoms:** Can't drag comment cards
**Fix:**
1. Make sure you're clicking on the card body, not buttons
2. Check browser console for errors
3. Verify `handleUpdatePosition` function exists in FlaskEditorView
4. Try dragging from the header area with the avatar

### Issue 3: Position Not Saving
**Symptoms:** Comment moves but returns to original position after refresh
**Fix:**
1. Check browser console - look for "✅ Comment #X moved to (Y, Z)"
2. If you see "❌ Failed to update position", check:
   - Database has `canvas_x` and `canvas_y` columns
   - Backend endpoint accepts these fields
   - API call succeeds (check Network tab)

### Issue 4: Blank Canvas
**Symptoms:** See nothing but black screen
**Fix:**
1. Check if video player loaded successfully
2. Verify FlaskEditorView imported DraggableCanvasTimeline (not SimpleCanvasTimeline)
3. Look for JavaScript errors in console
4. Check that Flask has a valid video URL

### Issue 5: Timeline Markers Missing
**Symptoms:** No markers on timeline ruler
**Fix:**
1. Verify comments have valid `timestamp` values
2. Check `videoDuration` prop is not 0
3. Look at computed `timeMarkers` in component

---

## 📊 Browser Console Checks

### What You Should See:
```
✅ WebSocket connected
✅ Comment #5 moved to (850, 320)
✅ Comment #6 moved to (1200, 550)
```

### What You Should NOT See:
```
❌ Failed to update comment position
❌ TypeError: Cannot read property 'value' of undefined
❌ Network Error
```

---

## 🎯 Success Criteria

You can consider the integration successful if:

1. ✅ Canvas displays with dotted grid
2. ✅ Comments are visible as cards
3. ✅ You can **drag comments** and they move
4. ✅ Console shows "✅ Comment moved to (x, y)"
5. ✅ After refresh, comments stay in new positions
6. ✅ Timeline ruler shows time markers
7. ✅ Playhead moves as video plays
8. ✅ Zoom controls work
9. ✅ Can add/edit/delete comments
10. ✅ No errors in browser console

---

## 📸 Visual Comparison

### Before (SimpleCanvasTimeline):
- Static comment positions
- Basic timeline
- No drag-and-drop
- Simple time display

### After (DraggableCanvasTimeline):
- **✨ Draggable comments**
- **✨ Enhanced timeline ruler with markers**
- **✨ Playhead with timestamp**
- **✨ Hover tooltips**
- **✨ Zoom controls**
- **✨ Position persistence**
- **✨ Smooth animations**

---

## 🔍 Database Verification

To verify database has the new columns:

```bash
cd backend
source venv/bin/activate
python

# In Python shell:
from app_new import app, db
from models import Comment

with app.app_context():
    # Get a comment
    comment = Comment.query.first()
    if comment:
        print(f"Comment ID: {comment.id}")
        print(f"Canvas X: {comment.canvas_x}")
        print(f"Canvas Y: {comment.canvas_y}")
        print("✅ Database schema is correct!")
    else:
        print("No comments yet - add one first!")
```

Expected output:
```
Comment ID: 1
Canvas X: 850.0
Canvas Y: 320.0
✅ Database schema is correct!
```

---

## 📁 Files Modified (Summary)

**Backend:**
- ✅ `backend/models.py` - Added `canvas_x`, `canvas_y` columns
- ✅ `backend/app_new.py` - Updated PUT endpoint to accept positions

**Frontend:**
- ✅ `frontend/src/stores/flask.js` - Added `updateCommentPosition()` method
- ✅ `frontend/src/views/FlaskEditorView.vue` - Switched to DraggableCanvasTimeline
- ✅ `frontend/src/components/Timeline/DraggableCanvasTimeline.vue` - New component

**Database:**
- ✅ Added columns via migration (Step 1 you completed)

---

## 🎉 What to Expect

When everything works, you'll have:

1. **Professional canvas** matching Flask.do exactly
2. **Drag-and-drop comments** - Move them anywhere!
3. **Persistent positions** - Saved to database
4. **Beautiful timeline** - With markers and tooltips
5. **Zoom controls** - Scale the canvas
6. **Smooth animations** - Professional polish

This is a **major upgrade** from the basic timeline!

---

## 🚨 If You See Errors

### TypeScript/Import Errors
```bash
cd frontend
npm install
```

### Backend Errors
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

### Database Errors
Re-run Step 1 (database migration) from the integration guide.

---

## 📞 Need Help?

If something doesn't work:

1. **Check this file** - Follow troubleshooting steps above
2. **Read browser console** - Error messages will guide you
3. **Check backend logs** - Terminal running `python app_new.py`
4. **Verify database migration** - Run database verification script above

---

## ✨ Ready to Test!

Start both servers and visit:
**http://localhost:5173**

Open an existing Flask and try dragging a comment around!

🎬 Happy testing!
