# Current Issues Analysis & Fix Plan

**Date:** November 16, 2024
**Status:** Multiple critical issues identified

---

## 🔴 Critical Issues Found

### 1. Layout Issues

**Problem:** Video takes entire page, not centered like Flask.do
- Current: Video fills 60vh (full width)
- Expected: Video centered, limited width, with black space around it
- Reference: `14-youtube-player-integration.png`

**Fix Required:**
- Video should be max-width ~900-1200px, centered
- Black background on sides
- Timeline should span full width below video

### 2. Canvas Component Issues

**Console Errors:**
```
- Missing required prop: "timestamp"
- No canvas annotations at this timestamp
- Failed to load resource: 400 (BAD REQUEST) at /api/flasks/10/canvas/batch1
```

**Problems:**
- `CanvasAnnotation.vue` expects timestamp prop but not receiving it
- API endpoint `/api/flasks/.../canvas/batch1` doesn't exist
- Component trying to fetch annotations that don't exist yet

**Fix Required:**
- Remove or properly implement CanvasAnnotation component
- Don't load it until we actually have the feature built
- For now, focus on timeline canvas below video

### 3. Video Playback Error (Uploaded Files)

**Problem:** Uploaded videos show YouTube error
- "An error occurred. Please try again later"
- Playback ID error

**Root Cause:**
- VideoPlayer component receiving wrong `video-source-type`
- Line 60 in FlaskEditorView: `:video-source-type="flask.video_source_type || 'upload'"`
- Defaulting to 'upload' but video might be YouTube or vice versa

**Fix Required:**
- Ensure backend correctly sets `video_source_type` when creating Flask
- Check if uploaded video URL is being properly constructed
- Video URL format should be: `http://localhost:5001/uploads/videos/{filename}`

### 4. Console Warnings

**Vue Warnings:**
```
- Event "timeUpdate" is emitted but handler is registered for "timeupdate"
- Missing required prop: "timestamp" at CanvasAnnotation
```

**Fix Required:**
- Fix event name casing (timeUpdate → timeupdate)
- Remove CanvasAnnotation from FlaskEditorView temporarily

### 5. Timeline Component Issues

**Problem:** `InfiniteCanvasTimeline` has complex logic but no comments to show
-  Comments should appear on canvas below timeline
- Currently trying to do too much at once

**Fix Required:**
- Simplify to match Flask.do exactly
- Timeline at top → Comments on dotted canvas below
- Start simple, add features incrementally

---

## 📊 What Should Work (According to Flask.do)

### Layout Structure (from screenshots):

```
┌─────────────────────────────────────────────┐
│              Header (white)                  │
│    ← Back    Title            Share Button  │
├─────────────────────────────────────────────┤
│                                             │
│          BLACK BACKGROUND                   │
│     ┌─────────────────────┐                │
│     │                     │                 │
│     │   VIDEO PLAYER      │  ← Centered    │
│     │   (max-width)       │                 │
│     │                     │                 │
│     └─────────────────────┘                │
│                                             │
│  ▬▬▬▬▬●▬▬▬▬▬▬●▬▬▬▬▬▬▬▬▬▬▬  ← Timeline       │
│  0:00  0:30  1:00      2:00                │
│                                             │
├─────────────────────────────────────────────┤
│  • • • • • • • • • • • • • • • • • • • •   │
│  • • • ┌──────────┐ • • • • • • • • • •   │
│  • • • │ Comment  │ • • ┌────────┐ • •   │  ← Canvas
│  • • • │  Card    │ • • │Comment │ • •   │    (Dotted grid)
│  • • • └──────────┘ • • └────────┘ • •   │
│  • • • • • • • • • • • • • • • • • • • •   │
└─────────────────────────────────────────────┘
```

### Key Differences from Current Implementation:

1. **Video Area:**
   - ❌ Current: Full width
   - ✅ Should be: Centered, limited width

2. **Timeline:**
   - ❌ Current: Complex component with all features
   - ✅ Should be: Simple ruler with markers

3. **Canvas:**
   - ❌ Current: Trying to do drawings on video
   - ✅ Should be: Dotted grid below video for comment cards

4. **Comments:**
   - ❌ Current: In grid layout (old approach)
   - ✅ Should be: Floating cards on canvas

---

## 🎯 Fix Plan (Priority Order)

### Phase 1: Fix Immediate Errors (30 min)

1. **Remove broken CanvasAnnotation**
   - Comment out lines 75-81 in FlaskEditorView.vue
   - Remove drawing tool button (lines 285-294)

2. **Fix video playback**
   - Check backend video_source_type logic
   - Ensure uploaded video URLs are correct format
   - Test both YouTube and upload paths

3. **Fix event name casing**
   - Change `@timeUpdate` to `@timeupdate` in VideoPlayer

4. **Remove console warnings**
   - Add proper prop validation
   - Handle missing data gracefully

### Phase 2: Fix Layout (1 hour)

1. **Center video player**
   ```vue
   <!-- Change from: -->
   <div class="w-full h-full max-w-7xl">

   <!-- To: -->
   <div class="w-full max-w-4xl mx-auto">
   ```

2. **Adjust video height**
   - Don't force 60vh
   - Let aspect-ratio handle it
   - Add black padding around video

3. **Fix timeline position**
   - Should be directly below video
   - Full width of screen
   - Simple ruler, not complex component

### Phase 3: Simplify Canvas (2 hours)

1. **Replace InfiniteCanvasTimeline**
   - Create new `SimpleCanvasTimeline.vue`
   - Just dotted grid + comment cards
   - No dragging yet (MVP)

2. **Position comments**
   - Calculate X position from timestamp
   - Stack Y position vertically
   - Fixed card width (280-300px)

3. **Add dotted grid CSS**
   ```css
   background: #0A0A0A;
   background-image: radial-gradient(
     circle,
     rgba(255,255,255,0.05) 1px,
     transparent 1px
   );
   background-size: 28px 28px;
   ```

### Phase 4: Match Flask.do Design (1 hour)

1. **Dark theme**
   - Pure black backgrounds
   - Remove white areas
   - Match color scheme exactly

2. **Comment cards**
   - Dark gray cards with blur
   - Proper shadows
   - Rounded corners
   - Tag pills

3. **Timeline markers**
   - Colored dots/bars
   - Gradient effects
   - Smooth animations

---

## 🔧 Immediate Actions

### Step 1: Stop the Bleeding

Run this to see exact errors:
```bash
cd frontend
npm run dev
# Check browser console
```

### Step 2: Quick Fixes

I'll create these files:
1. Fixed `FlaskEditorView.vue` - Remove broken components
2. Fixed `VideoPlayer.vue` - Correct event names
3. New `SimpleCanvasTimeline.vue` - Basic working canvas
4. Backend check for video URLs

### Step 3: Test

1. Upload video → Should play correctly
2. YouTube link → Should embed correctly
3. Add comment → Should appear on canvas
4. Timeline → Should show markers

---

## 📝 What Works Already

✅ Authentication
✅ Flask CRUD
✅ Video upload to backend
✅ Comment creation
✅ WebSocket connection
✅ Presence indicators
✅ Share modal

## ❌ What's Broken

1. Video playback for uploads
2. Layout doesn't match Flask.do
3. Canvas component errors
4. Too complex for MVP
5. Multiple console errors

---

## 🎯 Target State (Next 3 Hours)

**Goal:** Working MVP matching Flask.do basics

1. ✅ Video plays (YouTube + uploads)
2. ✅ Layout matches screenshot 14
3. ✅ Comments show on canvas below video
4. ✅ Timeline shows comment markers
5. ✅ Click marker → Jump to timestamp
6. ✅ No console errors
7. ✅ Dark theme throughout

**NOT in MVP:**
- ❌ Dragging comment cards
- ❌ Drawing on video
- ❌ Thread connectors (curved lines)
- ❌ Pan/zoom canvas
- ❌ Complex animations

---

## Ready to Fix?

I'll now create fixed versions of the components. Should I proceed?

**Fix Order:**
1. FlaskEditorView.vue - Remove broken parts, fix layout
2. VideoPlayer.vue - Fix events, ensure video plays
3. SimpleCanvasTimeline.vue - New basic canvas
4. Backend video URL check
5. Test everything

Let me know and I'll start fixing! 🚀
