# Design References

This folder contains design inspiration and UI references for the Flask video collaboration platform.

---

## 📁 Folder Structure

### `flask-do-screenshots/` (15 screenshots)
Official Flask.do interface screenshots, systematically organized by feature.

### `inspiration/`
Other design inspiration (Loom, Frame.io, Notion, Figma, etc.)

### `mockups/`
Your own design mockups and modifications

---

## 🖼️ Screenshot Catalog

### Core Interface

**`01-branding-tag-filter.png`** - Branding & Tag Filtering
- Flask logo with glass bottle design
- Tag filter sidebar (Done, Important, tag filters)
- "Tag contains" dropdown with filters
- Shows comment input at bottom
- **Key Features:** Brand identity, tag filtering system

**`02-editor-basic-view.png`** - Basic Editor View
- Simple timeline with video player
- Two comment cards on canvas
- Minimal interface showing core functionality
- "Here's a Flask that my editor sent me" caption
- **Key Features:** Clean layout, basic comment placement

**`14-youtube-player-integration.png`** - YouTube Video Integration
- YouTube embedded player
- Timeline scrubber below video
- Dark minimal interface
- "Flask created successfully" notification
- **Key Features:** YouTube integration, video player controls

**`15-demo-overview-notion-loom.png`** - Product Demo Overview
- Complete interface showing Rick's video
- Multiple comment cards with tags
- "It's basically Notion plus Loom" caption
- **Key Features:** Full product demo view

---

### Timeline & Canvas

**`03-timeline-canvas-single-comment.png`** - Timeline Canvas (Single Comment)
- Dotted grid canvas background
- Single text comment card: "This looks Sick!"
- Timeline ruler at top (15s, 30s, 45s, 1m, etc.)
- Gradient comment marker on timeline
- Author: Rick, 43m ago
- **Key Features:** Canvas dots, comment positioning, timeline markers

**`04-comment-thread-connections.png`** - Comment Thread Connections
- Visual connection lines between comments
- Shows reply threading UI
- Canvas with dotted grid
- **Key Features:** Thread connections, visual relationships

**`10-complex-canvas-numbered-badges.png`** - Complex Canvas Layout
- Multiple comment types on canvas
- Numbered badges (2, 4) for organization
- Orange avatar markers
- Date labels (Aug 25)
- Timeline with colored range bars
- **Key Features:** Advanced organization, badges, visual hierarchy

**`13-timeline-multiple-comments.png`** - Timeline with Multiple Comments
- Full canvas view with many comments
- Color-coded timeline bars (blue, purple, pink)
- Multiple tags per comment (Rock it Later Day 2, Important)
- Video comment thumbnails
- **Key Features:** Dense layout, tag usage, timeline ranges

---

### Comments & Interactions

**`05-video-comment-card.png`** - Video Comment Card Design
- Text comment: "This looks Sick!" (Rick, 44m)
- Video comment with thumbnail showing person
- Text: "Intro is a bit too fast. Should try to make it darker."
- Author: Enrico, now
- Timeline markers showing comment positions
- **Key Features:** Mixed comment types, video thumbnails

**`06-reply-interface-record-button.png`** - Reply Interface
- "What should we do here for the animation?"
- Important tag (pink)
- "Add your reply.." input box
- Red Record button with screen share icon
- Curved connector lines showing thread
- **Key Features:** Reply UI, recording options, threading

**`09-video-comments-with-tags.png`** - Video Comments with Custom Tags
- Two video comment cards with thumbnails
- Custom tags: "intro description" (purple), "Fast Segment" (blue)
- Timeline with colored range bars
- Author: María, 4m and 1m
- **Key Features:** Custom tag colors, video previews

---

### Tags & Organization

**`07-tag-creation-interface.png`** - Tag Creation Interface
- Modal showing "Done" (green) and "Important" (pink) tags
- "+ Create Tag" button
- Hand cursor hovering over Important tag
- Comment card in background
- Timeline with tags visible
- **Key Features:** Tag management, color selection

**`08-sidebar-filter-panel.png`** - Sidebar Filter Panel
- **HUMANS section:** Shows Enrico (#10), Rick (#9) with avatars
- **TAGS section:** Shows Done (0 count, green), Important (pink)
- "+ Create" button for new tags
- Filter icon (funnel) at bottom
- Dotted grid canvas background
- **Key Features:** People filter, tag filter, creation tools

---

### Sharing & Permissions

**`11-sharing-permissions-modal.png`** - Sharing & Permissions Modal
- "Share this Flask" header
- "Link copied!" success message
- **Flask Permissions:**
  - "Anyone with Link can edit" (collaborate without team)
  - "Anyone with Link can view" (creator can edit)
  - "Secret" (only creator view and edit)
- "This link will open the flask on the current asset"
- Canvas visible in background
- **Key Features:** Permission levels, sharing flow, access control

---

### Complete Views

**`12-full-editor-complete-view.png`** - Full Editor (All Features)
- Video player at top (Rick's video)
- Full timeline with multiple comment ranges
- Canvas below with many comment cards
- Mix of text and video comments
- Multiple tags visible (Rock it Later Day 2, Important, Extras, Done)
- "No limits on projects, collaborators, upload sizes" caption
- **Key Features:** Complete interface, all features visible

---

## 🎨 Key Design Patterns Identified

### Visual Design
- **Background:** Pure black (#0A0A0A) with dotted grid pattern
- **Dots:** Small white dots, low opacity (rgba(255,255,255,0.05))
- **Dot Spacing:** Approximately 25-30px grid
- **Cards:** Dark gray (#1A1A1A) with rounded corners, soft shadows
- **Borders:** Subtle white borders (rgba(255,255,255,0.1))

### Timeline Design
- **Ruler:** Horizontal at top with time markers (15s, 30s, 1m, etc.)
- **Comment Markers:**
  - Small dots for point comments
  - Gradient bars for range comments
  - Color-coded by tag
- **Playhead:** White vertical line with gradient marker

### Comment Cards
- **Structure:** Header (tags) → Content → Footer (author, time)
- **Width:** Fixed ~300-320px
- **Height:** Auto-expand based on content
- **Spacing:** Generous padding (16-20px)
- **Typography:** Clean sans-serif, good contrast

### Tag System
- **Colors:** Green (Done), Pink (Important), Blue (Default), Purple (Custom)
- **Shape:** Rounded pill badges
- **Usage:** Multiple tags per comment
- **Management:** Create, filter, count

### Video Comments
- **Thumbnail:** Rounded corners, 16:9 ratio
- **Play Duration:** Overlay showing video length (0:18, 0:38)
- **Combined:** Video + text in single card

### Thread Connections
- **Lines:** Curved connectors between parent/reply
- **Visual:** Subtle gray lines
- **Hierarchy:** Clear parent-child relationships

---

## 📐 Component Specifications

### Canvas Grid
```css
background-color: #0A0A0A;
background-image: radial-gradient(circle, rgba(255,255,255,0.05) 1px, transparent 1px);
background-size: 28px 28px;
```

### Comment Card
```css
background: rgba(26, 26, 26, 0.95);
backdrop-filter: blur(10px);
border: 1px solid rgba(255, 255, 255, 0.1);
border-radius: 12px;
box-shadow: 0 20px 40px rgba(0, 0, 0, 0.4);
padding: 16px;
```

### Tag Badge
```css
padding: 6px 16px;
border-radius: 20px;
font-size: 13px;
font-weight: 500;

/* Colors */
.tag-done { background: #10B981; }
.tag-important { background: #EC4899; }
.tag-extras { background: #8B5CF6; }
.tag-default { background: #3B82F6; }
```

### Timeline Marker
```css
/* Gradient range bar */
background: linear-gradient(90deg, #3B82F6, #EC4899);
height: 6px;
border-radius: 3px;
opacity: 0.8;
```

---

## 🎯 How to Use These Screenshots

### When Building Components:

**Timeline Canvas:**
```
"Look at 03-timeline-canvas-single-comment.png
- Match the dotted grid spacing
- Use same card shadow and blur"
```

**Tag System:**
```
"Reference 07-tag-creation-interface.png
- Implement the tag creation modal
- Use exact same colors (green, pink)"
```

**Comment Cards:**
```
"Check 05-video-comment-card.png
- Build card with video thumbnail
- Match rounded corners and padding"
```

**Sharing Modal:**
```
"See 11-sharing-permissions-modal.png
- Create permission options
- Add 'Link copied!' success state"
```

### Reference Format:
When asking Claude Code for help, use this format:
```
"In design-references/flask-do-screenshots/[filename].png,
I see [specific feature]. Can you help me build this using
[technology]? I want to match [specific detail]."
```

---

## 📊 Feature Coverage

✅ **Fully Documented (in screenshots):**
- Timeline canvas with dotted grid
- Comment cards (text + video)
- Tag system and filtering
- Thread connections and replies
- Sharing and permissions
- Video player integration
- YouTube embed support
- Sidebar filters (people, tags)

❓ **Partially Shown:**
- Mobile responsive design (not visible)
- Recording modal UI (mentioned but not shown)
- Workspace/team management (not shown)
- Settings panel (not shown)

---

## 🔄 Updates

**Last Updated:** November 16, 2024
**Total Screenshots:** 15
**Organized By:** Feature category
**Naming Convention:** `##-feature-description.png`

---

## 💡 Design Insights

### What Makes Flask Unique:
1. **Canvas Approach** - Comments float on infinite grid vs rigid sidebar
2. **Visual Feedback** - Video comments with thumbnails
3. **Flexible Tagging** - User-defined organization system
4. **Timeline Integration** - Everything tied to exact timestamps
5. **Thread Visualization** - Curved lines showing connections

### Implementation Priorities:
1. **Phase 1:** Dotted canvas grid (03, 10, 13)
2. **Phase 2:** Comment card design (05, 09, 12)
3. **Phase 3:** Tag system (07, 08)
4. **Phase 4:** Thread connections (04, 06)
5. **Phase 5:** Sharing modal (11)

---

## 📚 Related Documentation

- **`/DESIGN_SYSTEM_ANALYSIS.md`** - Complete design system breakdown
- **`/SIMPLE_START_GUIDE.md`** - Implementation roadmap
- **`/TECHNICAL_ROADMAP.md`** - Full feature roadmap

---

**Ready to build!** Reference any screenshot by number or filename when implementing features.
