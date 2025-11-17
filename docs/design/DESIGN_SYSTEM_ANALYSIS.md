# Flask.do Design System Analysis & Implementation Plan

**Goal:** Re-engineer Flask.do with simple, aesthetic, user-centric design for production

---

## 1. Core Design Principles (from Flask.do analysis)

### Visual Philosophy
- **Minimalist & Dark** - Black background, content-focused
- **Color as Signal** - Tags use bright colors (purple, pink, green) against dark BG
- **Video-First** - Everything serves the video, no clutter
- **Spatial Canvas** - Comments float on infinite grid, not rigid sidebar
- **Smooth Interactions** - Gentle animations, drag & drop, natural flow

### User-Centric Features
1. **Zero Friction Commenting** - Click timeline → Record → Done
2. **No Walls of Text** - Video/audio comments are first-class citizens
3. **Flexible Organization** - Users create their own tag system
4. **Instant Sharing** - One click, no signup required for viewers
5. **Context Preservation** - Everything tied to exact video timestamp

---

## 2. UI Component Breakdown

### A. Video Player Area
```
┌─────────────────────────────────────────┐
│                                         │
│           VIDEO PLAYER                  │
│         (YouTube/Upload)                │
│                                         │
└─────────────────────────────────────────┘
         [Play] 00:09 / 19:26 [1x] [🔊] [⛶]
```

**Design Specs:**
- Player fills width, 16:9 aspect ratio
- Custom minimal controls (no browser default)
- Controls fade on mouse leave
- Timeline scrubber spans full width below player

**Implementation:**
- Component: `VideoPlayer.vue` (✅ Already exists)
- Enhancement needed: Match Flask.do aesthetics

---

### B. Timeline Scrubber with Markers

```
───●═══●───────●═══════●─────●───────────────
02s 04s      08s       12s   14s
```

**Design Specs:**
- Full-width horizontal timeline
- Time markers every 2-10 seconds (dynamic)
- Comment markers as colored dots/bars
- Gradient bars for comment duration ranges
- Hover shows preview tooltip

**Color Coding:**
- Blue: Regular comments
- Purple: Important
- Pink: Needs attention
- Green: Done/Approved
- Custom: User-defined tags

**Implementation:**
```javascript
// Component structure
components/Timeline/
├── TimelineRuler.vue       // Time markers
├── TimelineScrubber.vue    // Draggable playhead
├── CommentMarker.vue       // Individual comment dots
└── CommentRangeBar.vue     // Duration ranges
```

---

### C. Timeline Canvas (The Innovation)

```
┌─────────────────────────────────────────────────────┐
│  • • • • • • • • • • • • • • • • • • • • • • • • •  │
│  • • • • • • • • • • • • • • • • • • • • • • • • •  │
│  •     ┌──────────┐  •  ┌────────────┐  • • • • •  │
│  • •   │ Comment  │  •  │  Comment   │  • • • • •  │
│  • •   │  Card    │  •  │   Card     │  • • • • •  │
│  •     └──────────┘  •  └────────────┘  • • • • •  │
│  • • • • • • • • • • • • • • • • • • • • • • • • •  │
│  • • • • • • • • • • • • • • • • • • • • • • • • •  │
└─────────────────────────────────────────────────────┘
```

**Design Specs:**
- Infinite dotted grid (like Figma/FigJam)
- Dot spacing: ~20-30px
- Dot color: rgba(255,255,255,0.1)
- Pan: Click + drag background
- Zoom: Ctrl + scroll (optional for MVP)

**Comment Cards on Canvas:**
```
┌────────────────────────────┐
│ [Tag] [Tag]                │
│                            │
│ "Check the extras here"    │  ← Text comment
│                            │
│ 👤 Enrico        10m       │
└────────────────────────────┘

┌────────────────────────────┐
│ [Important]                │
│ ┌──────────────────────┐   │
│ │   Video Thumbnail    │   │  ← Video comment
│ │      [▶ 0:38]       │   │
│ └──────────────────────┘   │
│ "Intro is a bit too fast"  │
│                            │
│   💬 I love this           │  ← Reply
│   👤 John       9m         │
│                            │
│ 👤 Rick         1h         │
└────────────────────────────┘
```

**Card Specs:**
- Width: 280-320px (fixed)
- Height: Auto-expand
- Border radius: 12px
- Background: rgba(30, 30, 30, 0.95) with blur
- Border: 1px solid rgba(255,255,255,0.1)
- Shadow: Large soft shadow
- Hover: Subtle lift animation

**Implementation:**
```javascript
components/Canvas/
├── CanvasGrid.vue           // Infinite dot grid
├── CanvasPanZoom.vue        // Pan & zoom logic
├── CommentCard.vue          // Card container
├── TextComment.vue          // Text-only comment
├── VideoComment.vue         // Video thumbnail + text
└── CommentReply.vue         // Nested reply
```

---

### D. Comment Creation Flow

**Trigger:** Click anywhere on timeline
**Result:** Comment composer appears at that timestamp

```
┌──────────────────────────────────────┐
│  Leave your comment                  │
│  without any limitation.             │
│  ┌────────────────────────────────┐  │
│  │                                │  │
│  │  [Type here...]                │  │
│  │                                │  │
│  └────────────────────────────────┘  │
│                                      │
│  [🎥 Record]  [+ Tags]     [Send]   │
└──────────────────────────────────────┘
```

**Recording Options:**
- 🎥 Camera + Mic (default)
- 🖥️ Screen + Camera
- 🖥️ Screen only
- 🎤 Audio only

**Implementation:**
```vue
<!-- CommentComposer.vue -->
<template>
  <div class="comment-composer">
    <textarea placeholder="Leave your comment without any limitation." />
    <div class="actions">
      <RecordButton @record="handleRecord" />
      <TagSelector v-model="selectedTags" />
      <Button @click="submitComment">Send</Button>
    </div>
  </div>
</template>
```

---

### E. Tagging System

**Visual Design:**
```
[Extras]  [Important]  [Done]  [+]
  Blue      Pink       Green  Add
```

**Tag Management:**
- Click `+` to create new tag
- Choose color from palette
- Rename/delete existing tags
- Filter canvas by tag

**Predefined Tags (Default):**
- Important (Pink/Red)
- Done (Green)
- In Progress (Blue)
- Question (Purple)

**Implementation:**
```javascript
// Tag data structure
{
  id: 1,
  name: "Important",
  color: "#FF0080",  // Pink
  flask_id: 5,
  created_at: "..."
}

// Component
<TagPill :tag="tag" @click="filterByTag" />
```

---

## 3. Technical Architecture

### Frontend Component Tree

```
App.vue
├── AuthView.vue (login/register)
├── DashboardView.vue (Flask list)
└── FlaskEditorView.vue
    ├── TopBar.vue
    │   ├── Title
    │   ├── Breadcrumb
    │   └── ShareButton
    ├── VideoPlayerArea.vue
    │   ├── VideoPlayer.vue
    │   └── Timeline.vue
    │       ├── TimelineRuler.vue
    │       ├── TimelineScrubber.vue
    │       └── CommentMarker.vue (multiple)
    └── CanvasArea.vue
        ├── CanvasGrid.vue
        ├── CommentCard.vue (multiple)
        │   ├── CommentHeader.vue
        │   ├── CommentContent.vue
        │   │   ├── TextComment.vue
        │   │   └── VideoComment.vue
        │   └── CommentReplies.vue
        └── CommentComposer.vue
            ├── RecordingModal.vue
            └── TagSelector.vue
```

### State Management (Pinia Stores)

```javascript
stores/
├── auth.js          // ✅ Exists
├── flask.js         // ✅ Exists - needs enhancement
├── canvas.js        // NEW - canvas state, pan/zoom
├── comments.js      // NEW - comment CRUD, filtering
├── tags.js          // NEW - tag management
└── recording.js     // NEW - video recording state
```

---

## 4. Color Palette

```css
/* Dark Theme */
--bg-primary: #0A0A0A;           /* Pure black background */
--bg-secondary: #1A1A1A;         /* Cards, panels */
--bg-tertiary: #2A2A2A;          /* Hover states */

--text-primary: #FFFFFF;         /* Main text */
--text-secondary: #A0A0A0;       /* Muted text */
--text-tertiary: #606060;        /* Timestamps */

--border: rgba(255,255,255,0.1); /* Subtle borders */
--grid-dot: rgba(255,255,255,0.05); /* Canvas dots */

/* Accent Colors (Tags) */
--blue: #3B82F6;      /* Default, In Progress */
--purple: #A855F7;    /* Question, Review */
--pink: #EC4899;      /* Important, Urgent */
--green: #10B981;     /* Done, Approved */
--orange: #F97316;    /* Warning, Attention */
--yellow: #EAB308;    /* Highlight */
```

---

## 5. Animation & Interaction Patterns

### Micro-interactions
```css
/* Card hover */
.comment-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 20px 40px rgba(0,0,0,0.4);
  transition: all 0.2s ease;
}

/* Button press */
.button:active {
  transform: scale(0.98);
}

/* Fade in comments */
.comment-enter-active {
  animation: fadeSlideIn 0.3s ease;
}

@keyframes fadeSlideIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

---

## 6. Key User Flows

### Flow 1: Adding a Text Comment
```
1. Watch video
2. Pause at interesting moment (or video auto-pauses)
3. Click timeline at that point
4. Comment composer appears
5. Type feedback
6. (Optional) Add tags
7. Click Send
8. Comment card appears on canvas at that timestamp
```

### Flow 2: Recording Video Feedback
```
1. Click "Record" in comment composer
2. Choose recording type (camera/screen/both)
3. Allow permissions (one-time)
4. Record feedback (preview shows in real-time)
5. Stop recording
6. Preview playback
7. (Optional) Re-record or add text caption
8. Send
9. Video comment appears on canvas with thumbnail
```

### Flow 3: Organizing with Tags
```
1. View canvas full of comments
2. Create custom tags: "Approved", "Need Changes", "Client Feedback"
3. Click comment → Add tag
4. See timeline color-coded by tag
5. Click tag filter → Show only those comments
6. Export to PDF/checklist for client meeting
```

---

## 7. Responsive Design Strategy

### Desktop (Primary)
- Canvas takes full screen below video
- Comment cards float freely
- Full keyboard shortcuts

### Tablet (1024px - 768px)
- Canvas remains but limited pan
- Cards in 2-column grid
- Touch-friendly tap targets

### Mobile (< 768px)
- **NO CANVAS** - too complex for mobile
- Stack comments in vertical list
- Grouped by timestamp
- Tap timeline marker → Scroll to comment

**Decision:** Focus on desktop first (creative work happens on desktop)

---

## 8. Performance Considerations

### Canvas Rendering
- Virtualize comment cards (only render visible ones)
- Use CSS transform for pan/zoom (hardware accelerated)
- Debounce pan events
- Lazy load video thumbnails

### Video Comments Storage
- Upload to S3/Cloudinary
- Generate thumbnails server-side (FFmpeg)
- Compress videos (max 720p for comments)
- Progressive upload with chunks

---

## 9. Implementation Priority

### Phase 1: Core Canvas (Week 1-2)
- [ ] Create dotted grid canvas
- [ ] Implement pan (drag background)
- [ ] Place comment cards at fixed positions
- [ ] Click timeline → Create comment at that position
- [ ] Basic text comments only

### Phase 2: Comments Enhancement (Week 3-4)
- [ ] Video recording UI (MediaRecorder API)
- [ ] Upload recorded videos to backend
- [ ] Display video thumbnails in comment cards
- [ ] Threading/replies
- [ ] Comment editing/deletion

### Phase 3: Tagging System (Week 5)
- [ ] Create/edit/delete tags
- [ ] Assign tags to comments
- [ ] Filter canvas by tag
- [ ] Color-code timeline markers by tag

### Phase 4: Polish & Collaboration (Week 6-8)
- [ ] Real-time updates (WebSocket)
- [ ] Presence indicators (who's viewing)
- [ ] Smooth animations
- [ ] Keyboard shortcuts
- [ ] Sharing & permissions

---

## 10. Questions for You

Before we start coding, let me clarify:

### Design Decisions
1. **Canvas Zoom:** Include zoom (Ctrl+Scroll) in MVP or later?
2. **Comment Layout:** Auto-layout cards in rows or free-form drag anywhere?
3. **Mobile:** Build mobile view now or desktop-only first?

### Technical Choices
1. **Canvas Library:** Use Fabric.js/Konva.js or custom CSS grid?
2. **Video Storage:** Start with local files or integrate S3 immediately?
3. **Database:** Migrate to PostgreSQL now or stay with SQLite?

### Feature Priority
Which of these is most important to build first?
- A) Timeline canvas with comment cards
- B) Video recording and upload
- C) Tag system and filtering
- D) Real-time collaboration

---

## 11. Next Steps

1. **You provide:**
   - Additional screenshots in `design-references/` folder
   - Your answers to the questions above
   - Any specific UI preferences/changes

2. **I will:**
   - Create detailed component specs
   - Design Tailwind utility classes
   - Build components incrementally
   - Test each feature before moving on

3. **We will:**
   - Iterate on design together
   - Keep it simple and user-centric
   - Ship features one by one
   - Get it production-ready

---

## 12. Screenshot Reference Setup

**Create this folder structure:**

```bash
mkdir -p design-references/flask-do-screenshots
```

**Organize screenshots by feature:**
```
design-references/
├── flask-do-screenshots/
│   ├── 01-video-player.png       (Your image #1)
│   ├── 02-timeline-canvas.png    (Your image #2)
│   ├── 03-comment-details.png    (Your image #3)
│   ├── 04-tags-colors.png        (Any tag examples)
│   ├── 05-recording-modal.png    (If you have it)
│   └── 06-sharing-ui.png         (If you have it)
└── ui-notes.md                   (Your observations)
```

**I can then read images when you say:**
"Check `02-timeline-canvas.png` - I want the grid exactly like this"

---

## Ready to Start?

Tell me:
1. Should I create the folder structure for screenshots?
2. Which feature should we build first?
3. Any design preferences or changes from Flask.do?

Let's build something beautiful! 🚀
