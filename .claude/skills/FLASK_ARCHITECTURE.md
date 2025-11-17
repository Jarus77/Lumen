# Flask Architecture - Visual Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     FLASK APPLICATION                       │
└─────────────────────────────────────────────────────────────┘
                              │
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
        ▼                     ▼                     ▼
┌──────────────┐    ┌──────────────┐      ┌──────────────┐
│   VIDEO      │    │   TIMELINE   │      │   CANVAS     │
│   PLAYER     │◄──►│   COMPONENT  │◄────►│   COMPONENT  │
└──────────────┘    └──────────────┘      └──────────────┘
        │                     │                     │
        │                     │                     │
        ▼                     ▼                     ▼
┌──────────────────────────────────────────────────────────┐
│                     STATE MANAGEMENT                      │
│                      (Zustand Stores)                     │
├──────────────────────────────────────────────────────────┤
│  videoStore         commentStore         tagStore         │
│  • currentTime      • comments[]         • tags[]         │
│  • duration         • addComment()       • createTag()    │
│  • isPlaying        • deleteComment()    • filterByTag()  │
└──────────────────────────────────────────────────────────┘
                              │
                              │
                              ▼
┌──────────────────────────────────────────────────────────┐
│                    PERSISTENCE LAYER                      │
├──────────────────────────────────────────────────────────┤
│  MVP: LocalStorage                                        │
│  Production: PostgreSQL + Prisma                          │
└──────────────────────────────────────────────────────────┘
```

---

## Component Hierarchy

```
App (page.tsx)
│
└─ Editor
    ├─ VideoPlayer
    │   ├─ react-player
    │   └─ Controls
    │       ├─ PlayPauseButton
    │       ├─ TimeDisplay
    │       ├─ VolumeControl
    │       └─ FullscreenButton
    │
    ├─ Timeline
    │   ├─ TimelineRuler
    │   │   └─ TimeMarkers (15s, 30s, 45s...)
    │   ├─ ProgressBar
    │   │   └─ Playhead (draggable)
    │   └─ CommentMarkers[]
    │       └─ CommentMarker (colored bars)
    │
    └─ Canvas
        ├─ CanvasBackground (dot grid)
        ├─ CommentCards[]
        │   ├─ CommentCard
        │   │   ├─ CommentHeader
        │   │   │   ├─ Avatar
        │   │   │   ├─ Name
        │   │   │   └─ Timestamp
        │   │   ├─ CommentContent
        │   │   │   ├─ Text
        │   │   │   └─ VideoThumbnail (if video reply)
        │   │   ├─ TagPills[]
        │   │   └─ CommentThread
        │   │       └─ Replies[]
        │   └─ ConnectionLines (SVG curves)
        ├─ CommentInput
        │   ├─ TextInput
        │   ├─ RecordButton (video/screen)
        │   └─ TagSelector
        └─ FilterSidebar
            ├─ UserFilter
            └─ TagFilter
```

---

## Data Flow

### 1. Adding a Comment

```
User clicks timeline at 01:30
        │
        ▼
Timeline emits timestamp event
        │
        ▼
CommentInput opens with timestamp = 90s
        │
        ▼
User types "This looks sick!"
        │
        ▼
commentStore.addComment({
  timestamp: 90,
  content: "This looks sick!",
  author: currentUser,
  tags: ["Important"]
})
        │
        ▼
Comment appears on Canvas at Y position for 90s range
        │
        ▼
CommentMarker appears on Timeline at 01:30
```

### 2. Video Playback Sync

```
Video plays
    │
    ▼
video.addEventListener('timeupdate') fires every ~250ms
    │
    ▼
videoStore.setCurrentTime(video.currentTime)
    │
    ▼
Timeline playhead moves to new position
    │
    ▼
Comments at current timestamp highlight
    │
    ▼
Canvas auto-scrolls to show current comments
```

### 3. Tag Filtering

```
User clicks "Important" tag in sidebar
        │
        ▼
tagStore.setActiveFilter(['Important'])
        │
        ▼
commentStore.getFilteredComments()
        │
        ▼
Canvas shows only comments with "Important" tag
        │
        ▼
Timeline shows only relevant markers
        │
        ▼
Counter shows "5 comments" for Important tag
```

---

## State Shape (Zustand)

### videoStore
```typescript
{
  currentTime: number,      // 45.2 seconds
  duration: number,         // 180 seconds (3 minutes)
  isPlaying: boolean,       // true/false
  volume: number,           // 0-1
  playbackRate: number      // 0.5, 1, 1.5, 2
}
```

### commentStore
```typescript
{
  comments: [
    {
      id: "uuid-1",
      timestamp: 15.5,              // 15.5 seconds into video
      content: "This looks sick!",
      author: { name: "Rick", avatar: "..." },
      type: "text" | "video" | "screen",
      videoUrl: "...",              // if video reply
      parentId: null,               // or id of parent comment
      positionX: 320,               // canvas position
      positionY: 150,
      tags: ["Important"],
      createdAt: Date
    }
  ],
  activeFilters: {
    tags: ["Important", "Done"],
    users: ["Rick"]
  }
}
```

### tagStore
```typescript
{
  tags: [
    { id: "1", name: "Done", color: "#4ADE80", isPredefined: true },
    { id: "2", name: "Important", color: "#FB7185", isPredefined: true },
    { id: "3", name: "Urgent", color: "#A78BFA", isPredefined: false }
  ]
}
```

---

## File Structure (Detailed)

```
flask-rebuild/
│
├── src/
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── page.tsx                    ← Main editor page
│   │   └── globals.css                 ← Tailwind + custom styles
│   │
│   ├── components/
│   │   │
│   │   ├── VideoPlayer/
│   │   │   ├── VideoPlayer.tsx         ← Wrapper for react-player
│   │   │   ├── Controls.tsx            ← Custom control bar
│   │   │   ├── PlayPauseButton.tsx
│   │   │   ├── TimeDisplay.tsx
│   │   │   └── VolumeControl.tsx
│   │   │
│   │   ├── Timeline/
│   │   │   ├── Timeline.tsx            ← Container
│   │   │   ├── TimelineRuler.tsx       ← Time markers
│   │   │   ├── ProgressBar.tsx         ← Seek bar
│   │   │   ├── Playhead.tsx            ← Draggable indicator
│   │   │   └── CommentMarker.tsx       ← Colored bars
│   │   │
│   │   ├── Canvas/
│   │   │   ├── Canvas.tsx              ← Container with zoom/pan
│   │   │   ├── CanvasBackground.tsx    ← Dot grid
│   │   │   ├── ConnectionLines.tsx     ← SVG curves
│   │   │   └── AutoLayout.ts           ← Position algorithm
│   │   │
│   │   ├── Comment/
│   │   │   ├── CommentCard.tsx         ← Main card component
│   │   │   ├── CommentHeader.tsx
│   │   │   ├── CommentContent.tsx
│   │   │   ├── CommentInput.tsx        ← Add new comment
│   │   │   ├── CommentThread.tsx       ← Reply threading
│   │   │   └── VideoReply.tsx          ← Video thumbnail + play
│   │   │
│   │   ├── Tag/
│   │   │   ├── TagPill.tsx             ← Individual tag display
│   │   │   ├── TagCreator.tsx          ← Modal to create tags
│   │   │   ├── TagPicker.tsx           ← Dropdown selector
│   │   │   └── TagFilter.tsx           ← Filter sidebar item
│   │   │
│   │   ├── Sidebar/
│   │   │   ├── FilterPanel.tsx         ← Right sidebar
│   │   │   ├── UserFilter.tsx
│   │   │   └── TagFilter.tsx
│   │   │
│   │   ├── Share/
│   │   │   ├── ShareModal.tsx          ← Share dialog
│   │   │   └── PermissionSelector.tsx
│   │   │
│   │   └── Editor/
│   │       └── Editor.tsx              ← Main layout container
│   │
│   ├── hooks/
│   │   ├── useVideoPlayer.ts           ← Video control logic
│   │   ├── useTimeline.ts              ← Timeline sync logic
│   │   ├── useComments.ts              ← Comment CRUD
│   │   ├── useCanvas.ts                ← Canvas zoom/pan
│   │   ├── useVideoRecorder.ts         ← MediaRecorder wrapper
│   │   └── useKeyboardShortcuts.ts     ← Global shortcuts
│   │
│   ├── store/
│   │   ├── videoStore.ts               ← Zustand store
│   │   ├── commentStore.ts             ← Zustand store
│   │   ├── tagStore.ts                 ← Zustand store
│   │   └── uiStore.ts                  ← Modal states, etc.
│   │
│   ├── lib/
│   │   ├── utils.ts                    ← Helper functions
│   │   ├── formatTime.ts               ← 90.5 → "01:30"
│   │   ├── autoLayout.ts               ← Comment positioning
│   │   └── constants.ts                ← Colors, sizes
│   │
│   └── types/
│       ├── comment.ts                  ← TypeScript interfaces
│       ├── tag.ts
│       └── video.ts
│
├── public/
│   ├── icons/
│   └── demo-video.mp4                  ← Test video
│
├── docs/
│   └── skills/                         ← Copy of flask-rebuild skills
│
├── package.json
├── tailwind.config.ts
├── tsconfig.json
└── next.config.js
```

---

## API Endpoints (Future Backend)

```
POST   /api/projects              Create new project
GET    /api/projects/:id          Get project details
POST   /api/projects/:id/assets   Upload video asset

POST   /api/comments              Add comment
GET    /api/comments?assetId=     Get all comments for asset
PUT    /api/comments/:id          Update comment
DELETE /api/comments/:id          Delete comment

POST   /api/tags                  Create tag
GET    /api/tags?projectId=       Get all tags for project

POST   /api/share                 Generate share link
GET    /api/share/:token          Access shared project

WebSocket: /ws
  - comment:add
  - comment:update
  - user:cursor
  - user:join
  - user:leave
```

---

## Technology Decisions

### Why React Player?
- ✅ Supports multiple sources (MP4, YouTube, Vimeo)
- ✅ Consistent API across formats
- ✅ Built-in error handling
- ❌ Alternative: video.js (more customizable but heavier)

### Why Zustand?
- ✅ Simpler than Redux (no boilerplate)
- ✅ TypeScript support out of the box
- ✅ No Provider wrapper needed
- ✅ DevTools integration
- ❌ Alternative: Jotai, Redux Toolkit

### Why Next.js?
- ✅ File-based routing
- ✅ API routes (if needed)
- ✅ Built-in optimization
- ✅ Easy deployment (Vercel)
- ❌ Alternative: Vite + React Router

### Why @dnd-kit?
- ✅ Modern drag-and-drop
- ✅ Accessibility built-in
- ✅ Touch support
- ✅ Better than react-dnd for new projects

---

## Performance Considerations

### Video Player
```typescript
// Throttle timeupdate to reduce re-renders
const throttledUpdate = throttle((time) => {
  setCurrentTime(time);
}, 100); // Update max 10x per second
```

### Canvas Rendering
```typescript
// Use React.memo to prevent unnecessary re-renders
export const CommentCard = React.memo(({ comment }) => {
  // Component logic
});

// Virtual scrolling for 100+ comments
const visibleComments = comments.slice(startIndex, endIndex);
```

### Timeline Scrubbing
```typescript
// Use RAF for smooth animation
const updatePlayhead = () => {
  requestAnimationFrame(() => {
    playheadRef.current.style.left = `${percentage}%`;
  });
};
```

---
