# 🎨 Video Collaboration Platform - Complete Product Specification

> **For Claude Code**: This document describes the complete vision, design, and technical specifications for building a next-generation video collaboration platform. Use this as the source of truth for all development decisions.

---

## 📋 Table of Contents

1. [Project Vision](#project-vision)
2. [Design Philosophy](#design-philosophy)
3. [Competitive Context](#competitive-context)
4. [Current Technical Foundation](#current-technical-foundation)
5. [Design System Specifications](#design-system-specifications)
6. [Component Specifications](#component-specifications)
7. [Feature Specifications](#feature-specifications)
8. [User Experience Flow](#user-experience-flow)
9. [Technical Architecture](#technical-architecture)
10. [Implementation Priorities](#implementation-priorities)
11. [Success Metrics](#success-metrics)

---

## 🎯 Project Vision

### **The Big Idea**

We're building the most beautiful and intuitive video collaboration platform for creators, not enterprises. Think of it as **"Frame.io meets Figma meets Linear"** - professional-grade collaboration with stunning design and spatial thinking.

### **Core Differentiators**

1. **Spatial Canvas** - Comments exist in 2D space, not just a linear list
2. **Liquid Glass Design** - Beautiful, calm, minimal interface that feels premium
3. **Creator-First** - Built for YouTube creators, indie filmmakers, and agencies, not Hollywood studios
4. **AI-Powered** - Smart features using computer vision and ML (future)
5. **Delightful UX** - Every interaction should feel magical

### **Target Users**

**Primary:**
- YouTube creators (51M channels globally)
- Content creation agencies
- Indie filmmakers and small production studios
- Video marketing teams

**Secondary:**
- Film schools and educational institutions
- Corporate video teams
- Podcast producers with video content

### **Why This Will Win**

Frame.io (acquired by Adobe for $1.275B) has critical weaknesses:
- **2.0/5 Trustpilot rating** - Users are unhappy
- **Terrible customer support** - "Worst I've ever encountered"
- **V3→V4 migration disaster** - Features removed, forced upgrade
- **Confusing pricing** - Surprise charges, nickel-and-diming
- **No spatial thinking** - Linear comments only
- **Broken mobile app** - 40% upload failure rate
- **Enterprise-first** - Not built for creators

We're building the tool creators actually want.

---

## 🎨 Design Philosophy

### **Visual Style: "Liquid Glass"**

Inspired by: iOS Vision Pro UI, Linear, Arc Browser, Raycast

**Core Principles:**

1. **Ethereal Minimalism**
   - Deep space background (#0a0a0f)
   - Frosted glass cards with backdrop-filter
   - Subtle glows and gradients
   - Generous white space

2. **Calm & Focused**
   - Reduce cognitive load
   - One thing at a time
   - Progressive disclosure
   - Hide complexity

3. **Fluid Interactions**
   - Everything animated with ease curves
   - Hover states that lift elements
   - Smooth transitions (0.3s cubic-bezier)
   - Momentum and physics

4. **Delightful Details**
   - Micro-interactions everywhere
   - Gradient borders on focus
   - Subtle particle effects
   - Haptic-style feedback

5. **Professional Yet Approachable**
   - Not corporate/stuffy (Frame.io)
   - Not consumer/toy (Loom)
   - Perfect middle ground

### **Design Keywords**

- Minimal
- Elegant  
- Spacious
- Smooth
- Atmospheric
- Contemporary
- Premium
- Calm
- Focused
- Delightful

### **What Makes It Different**

| Aspect | Frame.io | Our Platform |
|--------|----------|--------------|
| Background | Gray (#1F2937) | Deep space (#0a0a0f) |
| Cards | Solid dark | Frosted glass |
| Borders | 1px gray | Gradient shimmer |
| Shadows | Heavy (30px) | Soft glow |
| Animations | Minimal | Everywhere |
| Spacing | Tight | Generous (2x) |
| Controls | Always visible | Fade in on hover |
| Feel | Corporate | Premium/Indie |

---

## 📊 Competitive Context

### **Frame.io Analysis**

**Strengths:**
- Market leader (1M+ users)
- Adobe backing
- Enterprise features
- Deep NLE integrations

**Critical Weaknesses (Our Opportunities):**
1. User satisfaction crisis (2.0/5 rating)
2. Customer support nightmare
3. No spatial collaboration
4. Broken mobile experience
5. Confusing pricing
6. Adobe corporate baggage
7. No AI features

**Our Strategy:**
- Don't compete on enterprise (yet)
- Own the creator market (bigger anyway)
- Build AI moat (defensible)
- Be 10x better on UX
- Use spatial canvas as wedge

### **Market Position**

```
High Price
    │
    │   ┌─────────────┐
    │   │  Frame.io   │  ← Enterprise
    │   │  (Adobe)    │
    │   └─────────────┘
    │
Mid │     ★★★★★★★★★★★★  
Price│    ★  OUR PLATFORM ★  ← THE GAP!
    │     ★★★★★★★★★★★★
    │              
Low │                    ┌──────────┐
Price│                    │  Loom    │ ← Consumer
    └────────────────────┴──────────┴──────
         Complex              Simple
              Features
```

**The Sweet Spot:**
- Professional features (not consumer-grade)
- Creator-friendly pricing (not enterprise-only)
- Beautiful UX (not cluttered)
- Indie positioning (not corporate)

---

## 🏗️ Current Technical Foundation

### **What Already Exists**

**Tech Stack:**
- Frontend: Vue 3 (Composition API), Vite, TailwindCSS
- Backend: Flask (Python), Socket.IO, SQLAlchemy
- Database: SQLite (will migrate to PostgreSQL)
- Real-time: Socket.IO for WebSocket connections

**Features Already Implemented:**
✅ User authentication (JWT)
✅ Video upload & playback
✅ Text and video comments
✅ Timestamped comments on timeline
✅ Draggable canvas positioning
✅ Tagging system with colors
✅ Real-time collaboration (Socket.IO)
✅ User presence indicators
✅ Threaded replies with connection lines
✅ Undo/redo system
✅ Activity feed with notifications
✅ Bulk actions (multi-select)
✅ Keyboard shortcuts
✅ Settings panel
✅ Toast notifications
✅ Accessibility (WCAG AA)

**Current File Structure:**
```
frontend/src/
├── components/
│   ├── Activity/ActivityFeed.vue
│   ├── Comments/CommentCard.vue
│   ├── Presence/PresenceIndicator.vue
│   ├── Settings/SettingsPanel.vue
│   ├── Share/ShareModal.vue
│   ├── Tags/TagFilter.vue
│   ├── Timeline/
│   │   ├── DraggableCanvasTimeline.vue
│   │   └── TimelineRuler.vue
│   ├── VideoPlayer/
│   │   ├── VideoPlayer.vue
│   │   └── VideoRecorder.vue
│   └── Toast/ToastNotification.vue
├── stores/
│   ├── auth.js
│   └── flask.js
└── views/
    ├── DashboardView.vue
    ├── FlaskEditorView.vue
    └── LoginView.vue
```

### **What Needs Transformation**

**Critical Changes:**
1. ❌ **Complete visual redesign** - Current TailwindCSS is too standard
2. ❌ **Video player overhaul** - Make controls elegant and minimal
3. ❌ **Comment cards redesign** - Add frosted glass effect
4. ❌ **Canvas background** - Change to atmospheric dot pattern
5. ❌ **Timeline reimagined** - Ultra-minimal with smooth interactions
6. ❌ **Animations everywhere** - Add micro-interactions
7. ❌ **Typography upgrade** - Use better font stack
8. ❌ **Spacing increase** - Everything needs more breathing room
9. ❌ **Landing page** - Marketing site with beautiful hero
10. ❌ **Onboarding flow** - First-time user experience

---

## 🎨 Design System Specifications

### **Color Palette**

```css
/* === BACKGROUNDS === */
--bg-space: #0a0a0f;              /* Main app background */
--bg-canvas: #0d0d0d;             /* Canvas area (slightly lighter) */
--bg-elevated-1: rgba(18, 18, 18, 0.6);  /* Cards level 1 */
--bg-elevated-2: rgba(22, 22, 22, 0.7);  /* Cards level 2 (hover) */
--bg-elevated-3: rgba(26, 26, 26, 0.8);  /* Modals */

/* === GLASS EFFECT === */
--glass-blur: blur(20px) saturate(180%);
--glass-border: rgba(255, 255, 255, 0.06);
--glass-border-hover: rgba(255, 255, 255, 0.1);
--glass-border-focus: rgba(102, 126, 234, 0.5);

/* === TEXT === */
--text-primary: rgba(255, 255, 255, 0.95);
--text-secondary: rgba(255, 255, 255, 0.7);
--text-tertiary: rgba(255, 255, 255, 0.5);
--text-disabled: rgba(255, 255, 255, 0.3);

/* === ACCENTS === */
--accent-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
--accent-primary: #667eea;
--accent-glow: rgba(102, 126, 234, 0.4);

/* === STATUS COLORS === */
--success: #6ee7b7;
--error: #fca5a5;
--warning: #fbbf24;
--info: #7dd3fc;
--done: #6ee7b7;
--important: #fca5a5;
--extras: #c4b5fd;

/* === GRADIENTS === */
--gradient-aurora: linear-gradient(135deg, #667eea, #764ba2, #f093fb);
--gradient-sunset: linear-gradient(135deg, #fbbf24, #f97316);
--gradient-ocean: linear-gradient(135deg, #06b6d4, #3b82f6);
--gradient-forest: linear-gradient(135deg, #10b981, #059669);
```

### **Typography**

```css
/* === FONT FAMILIES === */
--font-sans: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 
             'Inter', 'Segoe UI', 'Helvetica Neue', sans-serif;
--font-mono: 'SF Mono', Monaco, 'Cascadia Code', 'Courier New', monospace;

/* === FONT SIZES === */
--text-xs: 0.75rem;      /* 12px - Tags, timestamps */
--text-sm: 0.875rem;     /* 14px - Secondary text */
--text-base: 1rem;       /* 16px - Body text */
--text-lg: 1.125rem;     /* 18px - Card titles */
--text-xl: 1.25rem;      /* 20px - Section headers */
--text-2xl: 1.5rem;      /* 24px - Page titles */
--text-3xl: 1.875rem;    /* 30px - Hero text */

/* === FONT WEIGHTS === */
--font-normal: 400;
--font-medium: 500;      /* Most UI text */
--font-semibold: 600;    /* Headers */
--font-bold: 700;        /* Strong emphasis */

/* === LINE HEIGHTS === */
--leading-tight: 1.2;    /* Headings */
--leading-normal: 1.6;   /* Body text */
--leading-relaxed: 1.75; /* Long-form */
```

### **Spacing System**

```css
/* === BASE UNIT: 4px === */
--space-0: 0;
--space-1: 0.25rem;   /* 4px */
--space-2: 0.5rem;    /* 8px */
--space-3: 0.75rem;   /* 12px */
--space-4: 1rem;      /* 16px */
--space-5: 1.25rem;   /* 20px */
--space-6: 1.5rem;    /* 24px */
--space-8: 2rem;      /* 32px */
--space-10: 2.5rem;   /* 40px */
--space-12: 3rem;     /* 48px */
--space-16: 4rem;     /* 64px */
--space-20: 5rem;     /* 80px */

/* === COMMON PATTERNS === */
/* Card padding: --space-6 (24px) */
/* Card gap: --space-4 (16px) */
/* Section spacing: --space-12 (48px) */
/* Button padding: --space-3 --space-6 (12px 24px) */
```

### **Border Radius**

```css
--radius-sm: 8px;      /* Small elements */
--radius-md: 12px;     /* Cards, inputs */
--radius-lg: 16px;     /* Large cards, modals */
--radius-xl: 24px;     /* Hero sections */
--radius-2xl: 32px;    /* Feature cards */
--radius-full: 9999px; /* Pills, avatars */
```

### **Shadows & Glows**

```css
/* === SHADOWS === */
--shadow-xs: 0 1px 2px rgba(0, 0, 0, 0.3);
--shadow-sm: 0 2px 8px rgba(0, 0, 0, 0.4);
--shadow-md: 0 8px 32px rgba(0, 0, 0, 0.5);
--shadow-lg: 0 12px 48px rgba(0, 0, 0, 0.6);
--shadow-xl: 0 20px 64px rgba(0, 0, 0, 0.8);

/* === GLOWS === */
--glow-primary: 0 0 20px rgba(102, 126, 234, 0.4);
--glow-success: 0 0 20px rgba(110, 231, 183, 0.4);
--glow-error: 0 0 20px rgba(252, 165, 165, 0.4);
```

### **Animations**

```css
/* === TIMING FUNCTIONS === */
--ease-in-out: cubic-bezier(0.4, 0, 0.2, 1);
--ease-out: cubic-bezier(0.0, 0, 0.2, 1);
--ease-in: cubic-bezier(0.4, 0, 1, 1);
--ease-bounce: cubic-bezier(0.68, -0.55, 0.265, 1.55);

/* === DURATIONS === */
--transition-fast: 0.15s;
--transition-base: 0.3s;
--transition-slow: 0.5s;
--transition-slower: 0.8s;

/* === STANDARD TRANSITIONS === */
/* All interactive elements: all var(--transition-base) var(--ease-in-out) */
```

### **Z-Index Scale**

```css
--z-base: 0;
--z-canvas: 1;
--z-timeline: 10;
--z-comments: 20;
--z-header: 30;
--z-dropdown: 1000;
--z-modal-backdrop: 1200;
--z-modal: 1300;
--z-tooltip: 1500;
--z-toast: 2000;
```

---

## 🧩 Component Specifications

### **1. Video Player**

**Reference Screenshots:**
- `/Users/surajprasad/Desktop/collaborative_video_editing/flask-reengineering/design-references/flask-do-screenshots/video-player-main.png`
- `/Users/surajprasad/Desktop/collaborative_video_editing/flask-reengineering/design-references/flask-do-screenshots/video-controls.png`

**Visual Specifications:**

```
┌─────────────────────────────────────────┐
│                                         │
│                                         │
│          [VIDEO CONTENT]                │
│      (Full-bleed, no borders)           │
│                                         │
│                                         │
└─────────────────────────────────────────┘
         ↑ Controls HIDDEN by default
    (Fade in on hover with 0.3s transition)
```

**Key Requirements:**

1. **No Visible Controls by Default**
   - Clean, distraction-free video
   - No chrome/borders
   - No visible UI elements

2. **Hover Interaction**
   - Controls fade in smoothly (0.3s)
   - Large center play button (80px diameter)
   - Bottom gradient bar with controls

3. **Progress Bar (Ultra-Minimal)**
   - 1px height by default
   - Expands to 4px on hover
   - Gradient fill: `--accent-gradient`
   - Scrubber dot appears only on hover (14px circle)
   - Smooth transition on all changes

4. **Control Bar (Bottom Gradient)**
   - Background: `linear-gradient(to top, rgba(0,0,0,0.8), transparent)`
   - Height: 80px
   - Padding: 24px
   - Contains: Time display + Control buttons

5. **Center Play Button**
   - 80px × 80px circle
   - Frosted glass background: `rgba(255, 255, 255, 0.1)`
   - Backdrop-filter: `blur(20px)`
   - Border: `2px solid rgba(255, 255, 255, 0.2)`
   - Icon: 24px white play triangle
   - Hover: Scale to 1.1, increase opacity

6. **Control Buttons**
   - Size: 36px × 36px
   - Background: `rgba(255, 255, 255, 0.1)`
   - Border-radius: 8px
   - Color: White with 0.7 opacity
   - Hover: Full white, background to 0.2 opacity, lift 2px
   - Buttons: Rewind 10s, Forward 10s, Fullscreen

7. **Time Display**
   - Font: Tabular nums, 14px, medium weight
   - Color: White
   - Format: "00:00 / 00:00"
   - Always visible when controls shown

**Keyboard Shortcuts:**
- `Space`: Play/Pause
- `K`: Pause
- `←/→`: Seek ±5 seconds
- `J/L`: Seek ±10 seconds  
- `F`: Fullscreen
- `0-9`: Jump to 0-90% of video
- `M`: Mute/Unmute

**States:**
- Playing: No center button
- Paused: Show center play button
- Buffering: Show loading spinner (subtle)
- Error: Show error message with retry

**Accessibility:**
- All controls keyboard accessible
- ARIA labels on all buttons
- Focus visible states
- Screen reader announces playback state

---

### **2. Comment Card**

**Reference Screenshots:**
- `/Users/surajprasad/Desktop/collaborative_video_editing/flask-reengineering/design-references/flask-do-screenshots/comment-card.png`
- `/Users/surajprasad/Desktop/collaborative_video_editing/flask-reengineering/design-references/flask-do-screenshots/comment-with-tags.png`

**Visual Specifications:**

```
┌──────────────────────────────────────┐
│  ○ Alex Chen      just now         × │
│  ───────────────────────────────     │
│                                      │
│  This transition feels too abrupt.   │
│  Can we add a 0.5s fade?            │
│                                      │
│  ● Important  ● Transitions          │
│                                      │
│  [Reply] [Edit]                      │
└──────────────────────────────────────┘
    ↑ Frosted glass with subtle shadow
```

**Key Requirements:**

1. **Card Container**
   - Width: 320px (fixed)
   - Position: Absolute on canvas
   - Background: `rgba(18, 18, 18, 0.6)`
   - Backdrop-filter: `blur(20px) saturate(180%)`
   - Border: `1px solid rgba(255, 255, 255, 0.06)`
   - Border-radius: 16px
   - Padding: 20px
   - Shadow: `0 8px 32px rgba(0, 0, 0, 0.4)`
   - Cursor: grab (when not interacting with content)

2. **Hover State**
   - Background: `rgba(22, 22, 22, 0.7)`
   - Border: `1px solid rgba(255, 255, 255, 0.1)`
   - Transform: `translateY(-4px)`
   - Shadow: `0 12px 48px rgba(0, 0, 0, 0.6)`
   - Transition: All 0.3s ease

3. **Active/Selected State**
   - Border: `1px solid rgba(102, 126, 234, 0.5)`
   - Box-shadow: `0 0 0 2px rgba(102, 126, 234, 0.2)`
   - Glow effect on avatar

4. **Header Section**
   - Display: flex, align-items: center, gap: 12px
   - Avatar: 36px circle with 2px gradient border
   - Name: 14px, semibold, white 95% opacity
   - Time: 12px, white 50% opacity, right-aligned
   - Action buttons: Fade in on card hover

5. **Avatar**
   - Size: 36px × 36px circle
   - Border: 2px solid transparent
   - On hover: Gradient border visible with blur glow
   - Gradient: `--accent-gradient`

6. **Content Section**
   - Margin-top: 12px
   - Font-size: 15px (0.9375rem)
   - Line-height: 1.6
   - Color: `rgba(255, 255, 255, 0.85)`
   - Max-height: 300px (scrollable if longer)

7. **Tags Section**
   - Display: flex, flex-wrap, gap: 8px
   - Margin-top: 12px

8. **Tag Pills**
   - Padding: 6px 12px
   - Border-radius: 999px (full rounded)
   - Font-size: 12px, medium weight
   - Background: Tag color at 15% opacity
   - Border: 1px solid tag color at 30% opacity
   - Text color: Full tag color
   - Hover: Background to 25% opacity, lift 1px
   - Transition: All 0.2s ease

9. **Action Buttons (Fade In)**
   - Size: 32px × 32px
   - Background: Transparent (hover: `rgba(255, 255, 255, 0.1)`)
   - Border-radius: 8px
   - Icon: 16px, white 60% opacity
   - Hover: Icon to full white
   - Buttons: Edit, Delete, Reply
   - Position: Top-right corner
   - Opacity: 0 default, 1 on card hover
   - Transition: opacity 0.2s ease

10. **Reply Thread Connection Line**
    - SVG path connecting to parent comment
    - Stroke: `rgba(255, 255, 255, 0.1)`
    - Stroke-width: 2px
    - Bezier curve (not straight line)
    - Updates position on drag

11. **Video Preview (if video comment)**
    - Aspect ratio: 16:9
    - Border-radius: 8px
    - Margin-top: 12px
    - Play button overlay
    - Thumbnail with timestamp

**Drag Behavior:**
- Cursor changes to grabbing
- Slight scale (0.98) while dragging
- Shadow increases
- Snaps to grid (optional, 20px grid)
- Smooth position updates (debounced)
- Syncs position to other users via Socket.IO

**Keyboard Navigation:**
- `Enter`: Jump to timestamp in video
- `R`: Reply to comment
- `E`: Edit comment
- `Delete`: Delete comment
- `T`: Open tag menu
- `Escape`: Deselect/close menus

---

### **3. Canvas Background**

**Reference Screenshots:**
- `/Users/surajprasad/Desktop/collaborative_video_editing/flask-reengineering/design-references/flask-do-screenshots/canvas-view.png`

**Visual Specifications:**

```
· · · · · · · · · · · · · · · · · · ·
 · · · · · · · · · · · · · · · · · ·
· · · · · · · · · · · · · · · · · · ·
 · · · · · · · · · · · · · · · · · ·
· · · · · · · · · · · · · · · · · · ·
      (Subtle dot pattern)
```

**Key Requirements:**

1. **Base Background**
   - Color: `#0a0a0f` (deep space)
   - Radial gradient overlay (subtle):
     ```css
     radial-gradient(
       circle at 50% 50%,
       rgba(102, 126, 234, 0.05) 0%,
       transparent 50%
     )
     ```

2. **Dot Pattern**
   - SVG pattern, not CSS background-image
   - Dot size: 1px (0.5px circle radius)
   - Spacing: 40px × 40px grid
   - Color: `rgba(255, 255, 255, 0.03)`
   - Pattern scales with zoom

3. **Grid Lines (Optional, can be toggled)**
   - Major grid every 200px
   - Minor grid every 40px
   - Line color: `rgba(255, 255, 255, 0.02)`
   - Line width: 1px

4. **Pan & Zoom**
   - Middle-mouse or Space+drag to pan
   - Scroll wheel to zoom (0.25x to 3x)
   - Smooth momentum on pan
   - Zoom towards cursor position
   - Visual zoom indicator (top-right corner)

5. **Minimap**
   - Position: Bottom-right corner
   - Size: 200px × 150px
   - Background: `rgba(18, 18, 18, 0.8)` with backdrop-filter
   - Border: `1px solid rgba(255, 255, 255, 0.1)`
   - Border-radius: 12px
   - Shows all comments as small dots
   - Shows viewport rectangle
   - Can drag viewport rectangle to pan

6. **Zoom Controls**
   - Position: Top-right corner
   - Buttons: Zoom In (+), Zoom Out (-), Fit All (⊞), Reset (100%)
   - Same glass style as other UI
   - Show current zoom percentage
   - Keyboard: Cmd/Ctrl + Plus/Minus

7. **Cursor Styles**
   - Default: Auto
   - Pan mode: Grab
   - Panning: Grabbing
   - Over comment: Auto
   - Drawing mode: Crosshair

8. **Performance**
   - Use CSS transforms for smooth 60fps
   - Virtualize comments (only render visible ones)
   - Throttle pan/zoom updates
   - Hardware acceleration with `will-change: transform`

---

### **4. Timeline Ruler**

**Reference Screenshots:**
- `/Users/surajprasad/Desktop/collaborative_video_editing/flask-reengineering/design-references/flask-do-screenshots/timeline-view.png`

**Visual Specifications:**

```
────────●─────────────────────────────────
  15s        30s        45s        1m00s
       ▓▓▓    ▓▓     ▓▓▓▓    ▓
     (Comment ranges as gradient bars)
```

**Key Requirements:**

1. **Timeline Container**
   - Height: 60px
   - Background: `rgba(18, 18, 18, 0.8)`
   - Backdrop-filter: `blur(20px)`
   - Border-top: `1px solid rgba(255, 255, 255, 0.06)`
   - Position: Fixed at top of canvas area

2. **Time Markers**
   - Font-size: 12px
   - Color: `rgba(255, 255, 255, 0.5)`
   - Font-variant-numeric: tabular-nums
   - Spacing: Every 15 seconds for videos < 5min
   - Spacing: Every 30 seconds for videos 5-20min
   - Spacing: Every 1 minute for videos > 20min
   - Major markers (minutes): Slightly taller line

3. **Playhead**
   - Width: 2px
   - Color: `--accent-primary` (#667eea)
   - Height: 100% of timeline
   - Smooth movement (60fps)
   - Glow effect: `box-shadow: 0 0 8px var(--accent-glow)`
   - Draggable to seek

4. **Comment Ranges**
   - Height: 4px
   - Position: Bottom of timeline
   - Background: Gradient based on tags
   - Border-radius: 2px
   - Opacity: 0.8
   - Hover: Opacity 1, Height 6px
   - Click: Seek to comment, highlight on canvas
   - Multiple comments at same time: Stack vertically

5. **Progress Bar**
   - Height: 2px
   - Position: Bottom of timeline
   - Background: `rgba(255, 255, 255, 0.1)`
   - Filled: `--accent-gradient`
   - Shows video buffer as well (lighter color)

6. **Hover State**
   - Show thumbnail preview above cursor
   - Show timestamp below cursor
   - Highlight nearest comment range
   - Dim other comment ranges

7. **Interactions**
   - Click anywhere: Seek to that time
   - Drag playhead: Scrub video
   - Click comment range: Jump to comment + highlight
   - Hover: Show preview thumbnail

8. **Zoom Timeline**
   - Zoom in: Show more detail (5s intervals)
   - Zoom out: Less detail (1min intervals)
   - Keyboard: Cmd/Ctrl + Scroll on timeline
   - Smooth scale transition

---

### **5. Tag Management**

**Reference Screenshots:**
- `/Users/surajprasad/Desktop/collaborative_video_editing/flask-reengineering/design-references/flask-do-screenshots/tags-modal.png`

**Visual Specifications:**

**Key Requirements:**

1. **Tag Pill Design**
   - Height: 28px
   - Padding: 6px 12px
   - Border-radius: 999px
   - Font-size: 12px, medium weight
   - Background: Color at 15% opacity
   - Border: 1px solid color at 30% opacity
   - Text: Full color
   - Close button (×): Appears on hover

2. **Tag Colors**
   - Default palette: 12 colors
   - Custom color picker available
   - Color should have good contrast on dark background
   - Min contrast ratio: 4.5:1

3. **Tag Management Modal**
   - Size: 480px × 600px
   - Glass background
   - Grid layout for existing tags
   - Color picker for new tags
   - Delete confirmation for used tags

4. **Tag Filter**
   - Position: Top of canvas area
   - Mode toggle: ANY (OR) vs ALL (AND)
   - Multi-select dropdown
   - Shows count of visible comments
   - Clear all button

5. **Bulk Tag Assignment**
   - Select multiple comments
   - Assign tag to all at once
   - Show progress indicator
   - Undo support

---

### **6. Activity Feed**

**Reference Screenshots:**
- `/Users/surajprasad/Desktop/collaborative_video_editing/flask-reengineering/design-references/flask-do-screenshots/activity-feed.png`

**Visual Specifications:**

**Key Requirements:**

1. **Bell Icon (Header)**
   - Position: Top-right header
   - Size: 24px icon
   - Badge: Red dot if unread
   - Badge count: Show 1-9, then "9+"
   - Animation: Subtle bounce on new activity

2. **Activity Panel**
   - Position: Right sidebar or dropdown
   - Width: 360px
   - Max height: 600px
   - Scrollable
   - Glass background

3. **Activity Item**
   - Height: Auto (min 60px)
   - Padding: 12px
   - Border-bottom: `1px solid rgba(255, 255, 255, 0.04)`
   - Hover: Background slightly lighter
   - Click: Jump to related comment/timestamp

4. **Activity Types with Icons:**
   - 💬 Comment added
   - 💭 Reply added
   - 🏷️ Tag assigned
   - ✏️ Comment edited
   - 🗑️ Comment deleted
   - 👁️ User viewed
   - 🔄 Undo/redo action

5. **Unread Indicator**
   - Blue left border (3px)
   - Slightly lighter background
   - Bold text

6. **Time Formatting**
   - "just now" (< 1 minute)
   - "5m ago" (< 1 hour)
   - "2h ago" (< 24 hours)
   - "3d ago" (< 7 days)
   - "2w ago" (< 4 weeks)
   - Full date after that

7. **Actions**
   - Mark all as read
   - Clear all (confirmation required)
   - Settings (toggle notification types)

---

### **7. User Presence**

**Reference Screenshots:**
- `/Users/surajprasad/Desktop/collaborative_video_editing/flask-reengineering/design-references/flask-do-screenshots/presence-indicators.png`

**Key Requirements:**

1. **Active Users List**
   - Position: Top-left of canvas
   - Horizontal avatar stack
   - Max visible: 5 avatars, then "+N more"
   - Overlap: -8px

2. **Avatar Stack**
   - Size: 32px × 32px
   - Border: 2px solid background color
   - Status dot: 8px, bottom-right corner
   - Colors: Green (active), Yellow (idle), Gray (away)

3. **Remote Cursors**
   - Show on canvas for other users
   - Size: 16px × 16px cursor icon
   - User color from avatar
   - Label with name (8px below cursor)
   - Smooth interpolation between positions
   - Hide after 3 seconds of no movement

4. **Typing Indicators**
   - Show "User is typing..." below comment box
   - Animated dots (...)
   - Fade in/out smoothly
   - Multiple users: "User1, User2 are typing..."

5. **Join/Leave Toasts**
   - "Alex joined" (subtle, bottom-right)
   - Auto-dismiss after 3 seconds
   - Don't show if more than 10 active users


## 🌊 User Experience Flow

### **First-Time User Onboarding**

**Goal:** Get user to first "WOW" moment in < 90 seconds

**Flow:**

1. **Landing Page**
   - Hero: "Beautiful video collaboration for creators"
   - Video demo (30 seconds, auto-play muted)
   - CTA: "Try it free" (no credit card)
   - Social proof: "Used by 10K+ creators"

2. **Sign Up** (30 seconds)
   - Email + Password OR
   - Google OAuth (preferred)
   - No email verification required (yet)
   - Auto-generate display name

3. **Welcome Modal** (Optional, can skip)
   - "Welcome to [Platform Name]!"
   - 3 key features with GIFs:
     * Spatial canvas
     * Real-time collaboration  
     * Smart tagging
   - Skip or Next buttons

4. **Create First Project** (60 seconds)
   - Empty state with large upload area
   - "Drop video here or click to browse"
   - Accept: File upload OR YouTube URL
   - Show progress bar
   - Auto-play video when ready

5. **Interactive Tutorial** (90 seconds)
   - Tooltip 1: "Click timeline to add comment"
   - Tooltip 2: "Drag comment anywhere"
   - Tooltip 3: "Add tags for organization"
   - Tooltip 4: "Share link to collaborate"
   - Can dismiss or complete

6. **First Comment Success**
   - Confetti animation 🎉
   - "You're all set! Invite your team"
   - Share button highlighted

**Total Time to First Value: < 3 minutes**

---

### **Core User Flows**

**Flow 1: Add Comment**
```
1. User clicks timeline at 0:45
   → Video pauses at 0:45
   → Comment box appears on canvas
   
2. User types "Love this transition!"
   → Comment auto-saves on blur
   → Comment card appears with timestamp
   
3. User drags comment to top-right
   → Position syncs to server
   → Other users see update in real-time
```

**Flow 2: Tag Comment**
```
1. User clicks tag icon on comment
   → Tag picker dropdown appears
   
2. User selects "Important" and "Color"
   → Tags instantly appear on comment
   → Comment visible in tag filter
   
3. User filters by "Important"
   → Canvas shows only important comments
   → Count shows "3 of 12 comments"
```

**Flow 3: Reply to Comment**
```
1. User clicks "Reply" on comment
   → Reply box appears below parent
   → Video seeks to parent timestamp
   
2. User types reply
   → Reply auto-saves
   → Connection line draws between comments
   
3. User drags reply comment
   → Connection line follows (bezier curve)
   → Line stays connected during drag
```

**Flow 4: Real-Time Collaboration**
```
1. User A adds comment
   → Socket.IO broadcasts to all users
   → User B sees comment appear (fade in)
   → Activity feed shows "User A commented"
   
2. User B hovers over canvas
   → User A sees User B's cursor
   → Cursor has User B's name and color
   
3. User B starts typing
   → User A sees "User B is typing..."
   → Typing indicator below comment box
```

---

## 🏗️ Technical Architecture

### **Frontend Architecture**

**Framework: Vue 3 (Composition API)**

**State Management: Pinia**
```javascript
// stores/project.js
export const useProjectStore = defineStore('project', {
  state: () => ({
    currentProject: null,
    comments: [],
    tags: [],
    activeUsers: [],
    canvasState: {
      zoom: 1,
      panX: 0,
      panY: 0
    }
  }),
  
  actions: {
    async loadProject(id),
    async createComment(data),
    updateCommentPosition(id, x, y),
    // ... etc
  }
})
```

**Real-Time: Socket.IO Client**
```javascript
// Socket events
socket.on('comment:created', (comment) => {
  projectStore.addComment(comment)
  showToast('New comment from ' + comment.user.name)
})

socket.on('user:joined', (user) => {
  projectStore.addActiveUser(user)
})

socket.on('cursor:move', ({ userId, x, y }) => {
  projectStore.updateUserCursor(userId, x, y)
})
```

**Component Structure:**
```
App.vue
├── HeaderNav.vue
├── AuthView.vue (if not logged in)
└── MainApp.vue (if logged in)
    ├── DashboardView.vue
    │   ├── ProjectGrid.vue
    │   ├── ProjectCard.vue
    │   └── CreateProjectModal.vue
    │
    └── EditorView.vue
        ├── VideoPlayer.vue
        ├── TimelineRuler.vue
        ├── CanvasArea.vue
        │   ├── CommentCard.vue (multiple)
        │   ├── ConnectionLine.vue (multiple)
        │   └── RemoteCursor.vue (multiple)
        ├── Sidebar.vue
        │   ├── TagFilter.vue
        │   ├── CommentList.vue
        │   └── ActivityFeed.vue
        ├── Header.vue
        │   ├── PresenceIndicator.vue
        │   ├── ShareButton.vue
        │   └── SettingsMenu.vue
        └── Modals/
            ├── TagManagementModal.vue
            ├── ShareModal.vue
            └── SettingsModal.vue
```

---

### **Backend Architecture**

**Framework: Flask (Python)**

**Database: SQLAlchemy ORM**

**Key Models:**
```python
class User(db.Model):
    id, email, password_hash, display_name, avatar_url
    
class Project(db.Model):
    id, title, description, video_url, 
    created_by, created_at, share_token
    
class Comment(db.Model):
    id, project_id, user_id, parent_id,
    text, timestamp, comment_type, video_url,
    canvas_x, canvas_y, created_at
    
class Tag(db.Model):
    id, project_id, name, color, created_by
    
class CommentTag(db.Model):
    id, comment_id, tag_id
```

**API Endpoints:**
```
Auth:
POST   /api/register
POST   /api/login
POST   /api/logout
GET    /api/me

Projects:
GET    /api/projects
POST   /api/projects
GET    /api/projects/:id
PUT    /api/projects/:id
DELETE /api/projects/:id

Comments:
GET    /api/projects/:id/comments
POST   /api/projects/:id/comments
PUT    /api/comments/:id
DELETE /api/comments/:id
PUT    /api/comments/:id/position

Tags:
GET    /api/projects/:id/tags
POST   /api/projects/:id/tags
DELETE /api/tags/:id
POST   /api/comments/:id/tags/:tagId
DELETE /api/comments/:id/tags/:tagId

Share:
POST   /api/projects/:id/share
GET    /api/share/:token
```

**Socket.IO Events:**
```python
@socketio.on('join_project')
def handle_join(data):
    join_room(data['project_id'])
    emit('user_joined', user_data, room=data['project_id'])

@socketio.on('comment_created')
def handle_comment(data):
    emit('comment_created', data, room=data['project_id'])

@socketio.on('cursor_move')
def handle_cursor(data):
    emit('cursor_moved', data, room=data['project_id'])
```

---

### **File Storage**

**Current: Local filesystem**
```
/uploads/
  ├── videos/
  │   ├── {project_id}/
  │   │   └── video.mp4
  └── video-comments/
      ├── {comment_id}.webm
```

**Future: Cloud storage (S3/GCS)**
- Use signed URLs for uploads
- CDN for video delivery
- Thumbnails generation

---

### **Performance Optimizations**

**Frontend:**
1. Virtual scrolling for comment list
2. Debounce canvas drag updates (100ms)
3. Throttle cursor position broadcasts (50ms)
4. Lazy load video thumbnails
5. Code splitting by route
6. Image optimization (WebP)
7. Preload critical assets

**Backend:**
1. Database indexing on foreign keys
2. Paginate API responses
3. Cache frequently accessed data (Redis)
4. Compress API responses (gzip)
5. Rate limiting on endpoints
6. Connection pooling for database

**Real-Time:**
1. Redis adapter for Socket.IO (multi-server)
2. Room-based event broadcasting
3. Disconnect cleanup (remove stale users)
4. Throttle high-frequency events

---

## 🚀 Implementation Priorities

### **Sprint 1: Visual Foundation** (Week 1)

**Goal:** Transform the visual design

**Tasks:**
1. ✅ Create design-system.css with all tokens
2. ✅ Update App.vue with new background
3. ✅ Redesign VideoPlayer.vue (minimal controls)
4. ✅ Redesign CommentCard.vue (frosted glass)
5. ✅ Update canvas background (dot pattern)
6. ✅ Test on multiple screen sizes

**Deliverable:** App looks stunning, basic functionality works

---

### **Sprint 2: Interactions** (Week 2)

**Goal:** Make everything feel alive

**Tasks:**
1. ✅ Add micro-animations to all buttons
2. ✅ Implement smooth hover states
3. ✅ Add progress bar transitions
4. ✅ Improve drag-and-drop feel
5. ✅ Add loading states with skeletons
6. ✅ Polish all transitions

**Deliverable:** Every interaction is delightful

---

### **Sprint 3: Components** (Week 3)

**Goal:** Perfect the core components

**Tasks:**
1. ✅ Redesign Timeline with ultra-minimal style
2. ✅ Add minimap to canvas
3. ✅ Add zoom controls
4. ✅ Improve tag pills design
5. ✅ Polish activity feed
6. ✅ Add presence indicators polish

**Deliverable:** All major components beautiful and functional

---

### **Sprint 4: Onboarding** (Week 4)

**Goal:** Perfect first-time experience

**Tasks:**
1. ✅ Create landing page
2. ✅ Build welcome flow
3. ✅ Add interactive tutorial
4. ✅ Empty states with illustrations
5. ✅ Share modal redesign
6. ✅ Success animations

**Deliverable:** New users get to "wow" in < 90 seconds

---

### **Sprint 5: Polish & Test** (Week 5)

**Goal:** Fix bugs, optimize, ship

**Tasks:**
1. ✅ User testing with 10 people
2. ✅ Fix all critical bugs
3. ✅ Performance optimization
4. ✅ Accessibility audit
5. ✅ Cross-browser testing
6. ✅ Mobile responsive

**Deliverable:** Production-ready MVP

---

## 📏 Success Metrics

### **Product Metrics**

**Engagement:**
- Time to first comment: < 30 seconds
- Comments per project: > 5
- Daily active users: Track trend
- Session length: > 10 minutes
- Return rate: > 40% week 2

**Collaboration:**
- Projects with 2+ collaborators: > 30%
- Real-time collaboration sessions: Track
- Comments per session: > 3
- Reply rate: > 20% of comments

**Retention:**
- Day 1 retention: > 40%
- Week 1 retention: > 25%
- Month 1 retention: > 15%
- Churned users: < 60% month 1

### **Design Metrics**

**User Feedback:**
- "Easy to use" rating: > 4.5/5
- "Beautiful design" rating: > 4.7/5
- "Better than Frame.io": > 70% agree
- Net Promoter Score: > 50

**Performance:**
- Page load time: < 2 seconds
- Time to interactive: < 3 seconds
- Video player lag: < 100ms
- Canvas drag smoothness: 60fps

### **Business Metrics**

**Growth:**
- Sign-ups per week: Track trend
- Organic traffic: Track trend
- Social shares: Track trend
- Press mentions: Track count

**Conversion:**
- Trial to paid: > 10% (when paid plans launch)
- Invited users who sign up: > 50%
- Shared links viewed: Track trend

---

## 🎯 Design Principles (Summary)

**When Making Any Design Decision, Ask:**

1. **Is it minimal?** - Remove everything unnecessary
2. **Is it delightful?** - Add joy through micro-interactions
3. **Is it calm?** - Reduce cognitive load, one thing at a time
4. **Is it smooth?** - Animate everything, feel premium
5. **Is it spatial?** - Use the canvas, not just lists
6. **Is it creator-focused?** - Built for creators, not studios
7. **Is it 10x better than Frame.io?** - If not, keep iterating

**Golden Rules:**

- ✨ Glass everything (frosted glass effect on all cards)
- 🌊 Animate everything (0.3s transitions minimum)
- 💫 Add glow on hover (subtle accent glow)
- 🎨 Gradient borders on focus (never solid colors)
- 🧘 More spacing always (when in doubt, add 8px more)
- 🎭 Hide complexity (progressive disclosure)
- ⚡ Fast feedback (every action gets immediate response)

---

## 📚 Reference Screenshots

All design references are located at:
`/Users/surajprasad/Desktop/collaborative_video_editing/flask-reengineering/design-references/flask-do-screenshots/`

**Key Screenshots:**
1. `video-player-main.png` - Main video player view
2. `video-controls.png` - Video player controls detail
3. `comment-card.png` - Comment card design
4. `comment-with-tags.png` - Comment with tags
5. `canvas-view.png` - Overall canvas layout
6. `timeline-view.png` - Timeline with markers
7. `tags-modal.png` - Tag management modal
8. `activity-feed.png` - Activity feed sidebar
9. `presence-indicators.png` - User presence UI
10. `share-modal.png` - Share/collaboration modal

**Use these screenshots as the source of truth for:**
- Color palette
- Spacing and layout
- Component proportions
- Typography sizes
- Shadow depths
- Border radius values
- Animation styles

---

## 🔄 Iterative Development Process

**For Every Component:**

1. **Study Reference** - Look at screenshot, note every detail
2. **Design in Code** - Build with design tokens
3. **Add Interactions** - Hover, focus, active states
4. **Animate** - Smooth transitions everywhere
5. **Test** - Try on different screens, check accessibility
6. **Polish** - Adjust spacing, shadows, timing
7. **Review** - Does it match the reference? Is it 10x better than Frame.io?

**Quality Checklist:**
- [ ] Uses design system tokens (no hardcoded values)
- [ ] Has smooth transitions (all 0.3s minimum)
- [ ] Hover states lift elements
- [ ] Focus states have gradient glow
- [ ] Spacing feels generous
- [ ] Works on mobile (responsive)
- [ ] Keyboard accessible
- [ ] Screen reader friendly
- [ ] Looks stunning 🎨

---

## 💡 Final Notes for Claude Code

**This is not just a video collaboration tool.**

This is a statement that **beautiful, creator-focused products can compete with billion-dollar corporate solutions.**

Every pixel matters. Every animation matters. Every interaction matters.

We're not building "good enough" - we're building something that makes people say "WOW" when they first use it.

**The bar is high:** Frame.io was acquired for $1.275 billion. We need to be not just better, but **10x better** on design and user experience.

**When in doubt:**
- Make it more minimal
- Add more animation
- Increase spacing
- Make it feel premium

**Remember:** Creators don't want enterprise software. They want tools that inspire them and make their work easier and more joyful.

**Let's build that tool. 🚀✨**

---

**Document Version:** 1.0  
**Last Updated:** 2025-11-17  
**Status:** Ready for Implementation

**Questions?** Refer back to this document. It's the source of truth for all product and design decisions.