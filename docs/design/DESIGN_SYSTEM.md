# Flask.do Design System

## Overview
This design system captures the aesthetic and interaction patterns of Flask.do for our video collaboration platform.

## Color Palette

### Brand Colors
- **Blue**: `#3B82F6` - Primary actions, links
- **Purple**: `#8B5CF6` - Secondary accents
- **Pink**: `#EC4899` - Highlights, important markers
- **Orange**: `#F97316` - Warnings, emphasis
- **Green**: `#10B981` - Success states, "Done" tags
- **Teal**: `#14B8A6` - Alternative accents

### Dark Theme
- **Background**: `#000000` - Pure black
- **Surface**: `#0A0A0A` - Slightly elevated surfaces
- **Elevated**: `#111111` - Cards, modals
- **Border**: `#1F1F1F` - Subtle borders
- **Hover**: `#1A1A1A` - Hover states

### Gradients
All gradients use 135deg angle for consistency:
- `gradient-flask`: Pink → Orange → Green → Blue (full spectrum)
- `gradient-blue-purple`: Blue → Purple
- `gradient-pink-orange`: Pink → Orange
- `gradient-green-teal`: Green → Teal

## Typography

### Font Family
```css
font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif
```

### Font Smoothing
- `-webkit-font-smoothing: antialiased`
- `-moz-osx-font-smoothing: grayscale`

## Shadows

### Card Shadows
- `flask-sm`: Subtle depth for tags and small elements
- `flask-md`: Standard cards
- `flask-lg`: Prominent cards, modals
- `flask-xl`: Overlays, major UI elements
- `flask-card`: Default card shadow
- `flask-card-hover`: Enhanced depth on hover

### Glow Effects
- `flask-glow-blue`: Blue glow for active elements
- `flask-glow-pink`: Pink glow for important markers
- `flask-glow-purple`: Purple glow for creative tools

## Border Radius

- `flask` (12px): Standard elements
- `flask-lg` (16px): Cards
- `flask-xl` (20px): Modals
- `flask-2xl` (24px): Large containers

## Animations

### Keyframes
1. **fade-in**: Gentle vertical entrance (10px)
2. **fade-in-scale**: Scale from 95% to 100%
3. **slide-in-right**: Horizontal entrance (20px from right)
4. **slide-in-left**: Horizontal entrance (20px from left)
5. **pulse-glow**: Pulsing glow effect
6. **recording-pulse**: Recording indicator animation
7. **playhead-bounce**: Playhead movement
8. **marker-appear**: Timeline marker entrance
9. **comment-connect**: SVG line drawing animation

### Timing
- Standard transitions: `200ms cubic-bezier(0.4, 0, 0.2, 1)`
- Card hovers: `300ms`
- Fade-ins: `300ms ease-out`
- Slides: `300ms ease-out`

## Component Classes

### Buttons
```html
<!-- Primary -->
<button class="flask-btn-primary">Action</button>

<!-- Secondary -->
<button class="flask-btn-secondary">Cancel</button>
```

### Cards
```html
<div class="flask-card">
  <!-- Content -->
</div>
```

### Inputs
```html
<input class="flask-input" placeholder="Enter text..." />
<textarea class="flask-textarea" rows="4"></textarea>
```

### Avatars
```html
<div class="flask-avatar">
  <!-- User initial -->
</div>
```

### Tags
```html
<span class="tag-pill" style="background-color: #10B981">
  Done
</span>
```

### Floating Action Buttons
```html
<button class="fab bg-red-600 hover:bg-red-700">
  <svg>...</svg>
</button>
```

## Special Effects

### Dot Grid Background
```html
<div class="canvas-dot-grid">
  <!-- Canvas content -->
</div>
```

### Gradient Borders
```html
<div class="gradient-border">
  <!-- Content -->
</div>
```

### Hover Glows
```html
<div class="hover-glow-blue">...</div>
<div class="hover-glow-pink">...</div>
<div class="hover-glow-purple">...</div>
```

## Timeline Components

### Timeline Marker
```html
<div class="timeline-marker" style="left: 25%">
  <div class="timeline-marker-dot" style="background-color: #3B82F6"></div>
</div>
```

### Playhead
```html
<div class="playhead bg-red-500" style="left: 50%">
  <div class="playhead-handle bg-red-500"></div>
</div>
```

## Usage Guidelines

### When to use gradients
- Timeline markers for visual variety
- User avatars for personality
- Accent elements (not overuse)

### When to use shadows
- All interactive elements (cards, buttons)
- Hover states for depth feedback
- Overlays and modals for separation

### Animation principles
- Entrance animations for new content
- Hover animations for interactivity feedback
- Keep durations under 400ms for responsiveness
- Use ease-out for natural feeling

## Responsive Considerations

### Mobile
- Touch targets minimum 44x44px
- Reduce shadow intensity
- Simplify animations (prefers-reduced-motion)

### Desktop
- Full animation suite
- Hover states with depth
- Cursor interactions

## Accessibility

### Color Contrast
All text meets WCAG AA standards:
- White on black: 21:1
- White on gray-800: 12:1
- White on gray-700: 8:1

### Focus States
All interactive elements have visible focus rings:
```css
focus:ring-3 focus:ring-flask-blue/15
```

### Reduced Motion
Respect user preferences:
```css
@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
```

## Implementation Checklist

- [x] Tailwind config extended with Flask.do colors
- [x] Custom component classes defined
- [x] Animation keyframes created
- [x] Shadow utilities added
- [x] Gradient presets configured
- [x] Dot grid background utility
- [x] Global styles updated
- [ ] Apply to FlaskEditorView
- [ ] Apply to comment cards
- [ ] Apply to timeline
- [ ] Apply to video player
- [ ] Apply to modals
