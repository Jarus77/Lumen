# Flask UI/UX Design Specification

> Analysis based on 15 screenshots from Flask demo

## Design Language

### Color Palette
```css
/* Primary */
--background: #0A0A0A (near black)
--surface: #1A1A1A
--surface-elevated: rgba(255, 255, 255, 0.05)

/* Accent Colors */
--green-done: #4ADE80 (bright green)
--red-important: #FB7185 (coral red)
--purple-tag: #A78BFA (soft purple)
--blue-tag: #60A5FA (sky blue)

/* Text */
--text-primary: #FFFFFF
--text-secondary: rgba(255, 255, 255, 0.6)
--text-muted: rgba(255, 255, 255, 0.4)

/* Canvas */
--canvas-dots: rgba(255, 255, 255, 0.03)
--canvas-grid: rgba(255, 255, 255, 0.05)
```

### Typography
```css
/* Headings */
--font-heading: Inter, system-ui, sans-serif
--heading-lg: 18px / 600
--heading-md: 16px / 600
--heading-sm: 14px / 600

/* Body */
--font-body: Inter, system-ui, sans-serif
--body-lg: 15px / 400
--body-md: 14px / 400
--body-sm: 13px / 400

/* Mono */
--font-mono: 'JetBrains Mono', monospace
--mono: 13px / 400
```

### Spacing System
```css
/* 4px base unit */
--space-1: 4px
--space-2: 8px
--space-3: 12px
--space-4: 16px
--space-6: 24px
--space-8: 32px
--space-12: 48px
```

### Border Radius
```css
--radius-sm: 6px
--radius-md: 8px
--radius-lg: 12px
--radius-xl: 16px
--radius-full: 9999px
```

---

## Component Specifications

### 1. Video Player (Image 2, 12, 13, 15)

**Dimensions:**
- Aspect ratio: 16:9
- Max width: 1200px
- Center-aligned

**Controls:**
- Play/Pause button (center-bottom)
- Timestamp: "01:52 / 03:33"
- Speed control: "1x"
- Volume control
- Fullscreen toggle
- Custom progress bar (not native HTML5)

**Visual Details:**
- Rounded corners: 12px
- Subtle shadow: 0 20px 60px rgba(0,0,0,0.5)
- Video fades at edges when paused

---

### 2. Timeline Component (Images 3, 5, 9, 10, 13)

**Structure:**
```
[Timeline Ruler]
├── Time markers (15s, 30s, 45s, 01m, 01m:15s...)
├── Progress bar with gradient
├── Comment markers (colored bars)
└── Playhead (white vertical line)
```

**Specifications:**
- Height: 60px (ruler) + 40px (markers area)
- Time marker spacing: Every 15 seconds
- Font size: 11px, monospace
- Color: rgba(255,255,255,0.4)

**Comment Markers:**
- Width: 4px bars
- Height: 30px
- Color: Matches comment tag color
- Gradient from top: solid → fade
- Multiple comments → Stacked/offset slightly

**Progress Bar:**
- Height: 6px
- Background: rgba(255,255,255,0.1)
- Filled portion: Linear gradient (brand colors)
- Hover: Increase height to 8px

---

### 3. Comment Card (Images 2, 5, 7, 9, 12, 13)

**Layout:**
```
┌─────────────────────────────┐
│ [Avatar] Name        Time    │
│                              │
│ Comment text content here    │
│                              │
│ [Video thumbnail if exists]  │
│                              │
│ [Tag] [Tag]          [Menu]  │
└─────────────────────────────┘
```

**Dimensions:**
- Width: 320px (fixed)
- Min height: 120px
- Padding: 16px
- Border radius: 12px
- Background: rgba(255,255,255,0.05)
- Border: 1px solid rgba(255,255,255,0.08)

**Header:**
- Avatar: 32px circle
- Name: 14px, weight 500
- Time: 13px, opacity 0.5, right-aligned

**Video Thumbnail (if video reply):**
- Aspect ratio: 16:9
- Max width: 100% of card
- Border radius: 8px
- Play button overlay (center)
- Duration badge (bottom-right): "0:18"

**Tags:**
- Height: 24px
- Padding: 6px 12px
- Border radius: 9999px (pill)
- Font: 12px, weight 500
- Glow effect: box-shadow with tag color

**States:**
- Default: opacity 1
- Hover: translate-y(-2px), increase shadow
- Active/Selected: border color changes to tag color

---

### 4. Canvas Component (Images 3, 4, 6, 10)

**Background:**
- Color: #0A0A0A
- Pattern: Subtle dots (2px, 24px grid)
- Dot color: rgba(255,255,255,0.03)

**Comment Positioning:**
- Manual drag-and-drop
- Snap to invisible 12px grid
- Maintain connections when moved

**Connection Lines:**
- Style: Bezier curves
- Width: 2px
- Color: rgba(255,255,255,0.15)
- Pattern: Subtle dashed (4px on, 6px off)
- Glow: 4px blur, tag color at 20% opacity

**Layout Patterns:**
- Timeline → Canvas: Vertical flow
- Reply threads: Indent 40px, connect with curves
- Multiple timestamps: Horizontal stagger

---

### 5. Tag System (Images 1, 7, 8, 9)

**Tag Pill Design:**
```css
.tag {
  height: 28px;
  padding: 0 14px;
  border-radius: 14px;
  font-size: 13px;
  font-weight: 500;
  backdrop-filter: blur(8px);
  
  /* Glow effect */
  box-shadow: 
    0 0 20px var(--tag-color-20),
    0 0 40px var(--tag-color-10);
}
```

**Predefined Tags:**
1. **Done**: #4ADE80 (green)
2. **Important**: #FB7185 (coral red)
3. Custom tags: User-defined colors

**Tag Creation UI (Image 7):**
- Modal overlay: rgba(0,0,0,0.7)
- Panel: 360px width, center screen
- Color picker: 8 preset colors in 2 rows
- Input: "Create Tag" placeholder
- Preview: Live tag preview above input

**Tag Filter (Image 8):**
- Sidebar: 280px width
- Sections: "HUMANS" and "TAGS"
- Count badges: Right-aligned, opacity 0.5
- Filter icon: Funnel shape, top-right

---

### 6. Comment Input (Images 2, 6)

**Text Input:**
- Width: 100% of timeline
- Height: 48px (collapsed)
- Placeholder: "Leave your comment..."
- Border radius: 24px
- Background: rgba(255,255,255,0.05)
- Border: 1px solid rgba(255,255,255,0.1)

**Reply Input:**
- Width: 320px (matches comment card)
- Placeholder: "Add your reply.."
- Height: Auto-expand

**Record Button (Image 6):**
- Icon: Red circle (recording indicator)
- Text: "Record"
- Position: Bottom-left of input
- Secondary action: Screen record icon

**Actions:**
- Send button: Arrow icon, right side
- Tag button: "+ Tags" left of send
- Emoji button (optional)

---

### 7. Share Modal (Image 11)

**Structure:**
```
Share this Flask
[Link copied!] ← Toast notification

Flask Permissions
├── Anyone with Link can edit
│   └── Description text
├── Anyone with Link can view
│   └── Description text
└── Secret
    └── Description text

[This link will open the flask on the current asset]
```

**Dimensions:**
- Width: 480px
- Padding: 32px
- Border radius: 16px
- Background: rgba(20,20,20,0.95)
- Backdrop blur: 20px

**Permission Cards:**
- Height: 80px
- Border: 1px solid rgba(255,255,255,0.1)
- Border radius: 12px
- Hover: border color → white

**Link Copied Toast:**
- Position: Top-right of modal
- Background: White
- Text color: Black
- Icon: Chain link
- Animation: Slide in from right

---

### 8. Branding (Image 1)

**Logo:**
- Wordmark: "Flask" in bold sans-serif
- Icon: Stylized flask/bottle with gradient
  - Colors: Pink → Purple → Blue → Yellow
- Size: 48px height for logo area

**Favicon:**
- Simplified flask icon
- White outline on dark background

---

### 9. YouTube Integration (Image 14)

**Layout:**
- YouTube player embedded in iframe
- Flask timeline below
- YouTube controls disabled
- Custom Flask controls overlay

**Features:**
- Parse YouTube URL
- Extract video ID
- Sync timestamps with yt-player API
- Support: Public & Unlisted videos

---

### 10. Numbered Badges (Image 10)

**Purpose:**
When multiple comments exist at same timestamp

**Design:**
- Circle: 28px diameter
- Background: rgba(255,255,255,0.1)
- Border: 1px solid rgba(255,255,255,0.2)
- Number: 16px, weight 600
- Position: On timeline, stacked

**Interaction:**
- Click → Expand all comments at that timestamp
- Hover → Preview comment count

---

## Interaction Patterns

### Timeline Scrubbing
1. Click timeline → Jump to timestamp
2. Drag playhead → Smooth scrub
3. Click comment marker → Jump + expand comment
4. Hover marker → Preview comment text (tooltip)

### Adding Comments
1. **Option A:** Pause video → Type in input → Auto-timestamp
2. **Option B:** Click timeline position → Comment anchored there
3. Tag selection → Inline dropdown below input

### Canvas Navigation
1. Drag background → Pan entire canvas
2. Scroll → Zoom in/out (keep centered)
3. Double-click comment → Focus + jump to timestamp
4. Drag comment → Reposition (maintains connections)

### Tag Filtering
1. Click tag in filter → Show only those comments
2. Click multiple → OR logic (show any match)
3. Click "X" on active filter → Remove filter
4. "Clear all" link → Reset filters

---

## Responsive Breakpoints

```css
/* Desktop (default) */
@media (min-width: 1200px) {
  /* Video: 60%, Canvas: 40% side-by-side */
}

/* Tablet */
@media (max-width: 1199px) {
  /* Video: 100%, Canvas below */
}

/* Mobile */
@media (max-width: 768px) {
  /* Stack all vertically */
  /* Timeline becomes scrollable */
  /* Comment cards: 100% width */
}
```

---

## Animation Guidelines

### Transitions
```css
/* Standard easing */
--ease-out: cubic-bezier(0.33, 1, 0.68, 1);
--ease-in-out: cubic-bezier(0.65, 0, 0.35, 1);

/* Durations */
--duration-fast: 150ms;
--duration-normal: 250ms;
--duration-slow: 350ms;
```

### Key Animations
1. **Comment appear:** Fade in + slide up (250ms)
2. **Tag glow:** Pulse glow on hover (150ms)
3. **Timeline marker:** Scale + glow on hover
4. **Modal:** Fade in backdrop + scale up content
5. **Canvas pan:** Smooth transform with momentum

---

## Accessibility

### Keyboard Shortcuts
- `Space`: Play/Pause
- `Left/Right`: -5s / +5s
- `J/K/L`: Rewind / Pause / Forward
- `C`: Add comment at current time
- `F`: Toggle fullscreen
- `T`: Focus tag input
- `/`: Focus search/filter

### ARIA Labels
- Timeline: `role="slider"` with `aria-valuetext="1 minute 30 seconds"`
- Comment cards: `role="article"` with timestamp
- Tag filters: `role="checkbox"` with count

### Focus Management
- Visible focus rings (2px, brand color)
- Tab order: Video → Timeline → Comments (top to bottom)
- Modal traps focus until dismissed

---

## Performance Targets

- **First Contentful Paint:** < 1.5s
- **Time to Interactive:** < 3s
- **Timeline scrubbing:** 60fps
- **Canvas pan/zoom:** 60fps
- **Comment render:** < 16ms each
- **Video seek:** < 200ms latency

---

## Design Files Reference

For implementation, refer to these key screens:
1. **01**: Branding + Tag filter UI
2. **02**: Main editor with timeline
3. **05**: Video reply cards
4. **08**: Sidebar filter panel
5. **11**: Share modal
6. **12**: Full editor view (golden reference)