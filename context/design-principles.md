# Collaborative Video Editing - Design Principles

## Design Philosophy: "Liquid Glass"

Our design system draws inspiration from iOS Vision Pro, Linear, and Arc Browser to create a premium, calm, and focused collaborative video editing experience that is **10x better than Frame.io** on visual quality.

### Core Values

1. **Premium & Indie** - Not corporate or stuffy
2. **Calm & Focused** - Not cluttered or busy
3. **Ethereal & Atmospheric** - Depth, glows, and spatial design
4. **Generous Spacing** - "2x more generous" than competitors
5. **Smooth & Fluid** - 60fps animations, no instant transitions

---

## I. Color System

### Background & Atmosphere

- **Deep Space Background**: `#0a0a0f` (CSS var: `--bg-space`)
  - NOT gray or lighter colors
  - Creates depth and premium feel

- **Atmospheric Dot Pattern**:
  - 1px dots on 40px grid spacing
  - Color: `rgba(255, 255, 255, 0.03)`
  - Always visible on canvas backgrounds

- **Radial Gradient Overlay**:
  - Center: `rgba(102, 126, 234, 0.05)` (CSS var: `--accent-gradient`)
  - Adds depth and focus to content areas

### Glass Elements

- **Card Backgrounds**: `rgba(18, 18, 18, 0.6)` (CSS var: `--glass-bg`)
  - Semi-transparent, NOT solid colors
  - Must work with backdrop-filter blur

- **Glass Borders**:
  - Default: `1px solid rgba(255, 255, 255, 0.06)` (CSS var: `--glass-border`)
  - Hover: `1px solid rgba(255, 255, 255, 0.1)` (CSS var: `--glass-border-hover`)
  - Focus: Gradient border with `rgba(102, 126, 234, 0.5)` (CSS var: `--accent-gradient-border`)

### Semantic Colors

- **Primary Accent**: `#667eea` - Purple/Blue gradient
- **Success**: `#10b981` - Green
- **Warning**: `#f59e0b` - Amber
- **Error**: `#ef4444` - Red
- **Info**: `#3b82f6` - Blue

**Rule**: NO hardcoded color values in code. Always use CSS custom properties.

---

## II. Frosted Glass Effects (Critical)

### Backdrop Filter (Non-Negotiable)

ALL cards, modals, and overlays MUST have:
```css
backdrop-filter: blur(20px) saturate(180%);
```

### Validation Checklist

- [ ] Glass effect is visible (semi-transparent background)
- [ ] Backdrop blur is applied and working
- [ ] Background content shows through with blur
- [ ] DevTools confirms `backdrop-filter` is active
- [ ] Works across browsers (fallback for Firefox if needed)

---

## III. Animation & Transitions

### Fundamental Rules

1. **NO instant changes** - ALL interactive elements must have transitions
2. **Minimum duration**: `0.3s` (NOT 0.15s or 0.2s)
3. **Easing**: `cubic-bezier(0.4, 0, 0.2, 1)` or custom curves
   - NEVER use `ease` or `linear`
4. **60fps performance** - Check for jank during animations

### Required Transitions

**Cards:**
- Hover: `translateY(-4px)` lift effect
- Shadow: Increase from base to elevated
- Border: Brighten from default to hover state
- Duration: `0.3s cubic-bezier(0.4, 0, 0.2, 1)`

**Buttons:**
- Background opacity increase
- Icon color to full white
- Lift: `translateY(-2px)`
- Duration: `0.3s`

**Play Button:**
- Hover: `scale(1.1)`
- Smooth scale transition
- Duration: `0.3s`

**Avatar:**
- Hover: Gradient border visible with glow
- Glow: `0 0 20px rgba(102, 126, 234, 0.4)`

**Progress Bar:**
- Expand from 1px to 4px height on hover
- Smooth height transition

**Video Controls:**
- HIDDEN by default (opacity: 0)
- Fade in on hover (0.3s transition)
- Fade out when mouse leaves

**Action Buttons:**
- Opacity 0 by default
- Opacity 1 on card hover
- Transition: `0.3s`

### CSS Variables for Transitions

```css
--transition-base: 0.3s cubic-bezier(0.4, 0, 0.2, 1);
--ease-in-out: cubic-bezier(0.4, 0, 0.2, 1);
```

---

## IV. Spacing System (4px-based)

### Scale

- `--space-1`: 4px
- `--space-2`: 8px
- `--space-3`: 12px
- `--space-4`: 16px
- `--space-5`: 20px
- `--space-6`: 24px
- `--space-8`: 32px
- `--space-10`: 40px
- `--space-12`: 48px
- `--space-16`: 64px

### Application Rules

**Card Padding:**
- Minimum: 24px (`--space-6`)
- NOT 12px or 16px (too tight)

**Section Spacing:**
- Minimum: 48px (`--space-12`)
- Generous, not tight
- "2x more generous" than competitors

**Rule**: NO hardcoded pixel values. Always use CSS variables like `var(--space-6)`.

---

## V. Typography

### Font Stack

```css
font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Inter', sans-serif;
```

**NOT**: Arial, Helvetica, or generic sans-serif as primary

### Font Sizes

- `--text-xs`: 12px
- `--text-sm`: 14px
- `--text-base`: 16px
- `--text-lg`: 18px
- `--text-xl`: 20px
- `--text-2xl`: 24px
- `--text-3xl`: 30px
- `--text-4xl`: 36px

### Line Heights

- Body text: 1.6
- Headings: 1.2

### Special Typography

**Tabular Numbers** (timestamps, time displays):
```css
font-variant-numeric: tabular-nums;
```

---

## VI. Border Radius

### Scale

- `--radius-sm`: 8px - Small elements
- `--radius-md`: 12px - Cards/inputs
- `--radius-lg`: 16px - Large cards
- `--radius-xl`: 24px - Modals
- `--radius-full`: 9999px - Pills/avatars

**Rule**: NO 4px or 6px radius (too small for this design system)

---

## VII. Shadows & Glows

### Shadows

**Cards (Default):**
```css
box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
```
NOT light shadows like `0 2px 4px rgba(0,0,0,0.1)`

**Cards (Hover):**
```css
box-shadow: 0 12px 48px rgba(0, 0, 0, 0.6);
```
With lift effect

### Glows

**Accent Glow (Interactive Elements):**
```css
box-shadow: 0 0 20px rgba(102, 126, 234, 0.4);
```

**Focus Glow:**
```css
box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.3);
```

---

## VIII. Controls & UI Chrome

### Video Player

- Controls HIDDEN by default
- Fade in on hover (0.3s transition)
- Ultra-minimal playhead: 2px width (not thick)
- Timeline: Gradient fill, minimal chrome

### Action Buttons

- Hidden unless hovering parent card
- Opacity transitions for show/hide
- NO always-visible chrome unless necessary

---

## IX. Accessibility (WCAG AA+)

### Contrast

- Text on background: Minimum 4.5:1
- Large text (18px+): Minimum 3:1
- Interactive elements: Clear focus states with glows

### Keyboard Navigation

- All interactive elements keyboard accessible
- Visible focus states (gradient border + glow)
- Tab order follows visual hierarchy

### Screen Readers

- Semantic HTML
- ARIA labels where needed
- Alt text for images/icons

---

## X. Brand Positioning Checklist

Before shipping any UI:

- [ ] Does it feel **premium/indie** (not corporate/stuffy)?
- [ ] Does it feel **calm and focused** (not cluttered)?
- [ ] Is it **10x better than Frame.io** on visual quality?
- [ ] Would a creator say **"WOW"** when first seeing it?
- [ ] Is the spacing generous (not cramped)?
- [ ] Are all animations smooth (60fps, no jank)?
- [ ] Is the glass effect visible and working?
- [ ] Are transitions minimum 0.3s (not instant)?

---

## XI. DevTools Validation

Use browser DevTools to verify:

1. **Computed Styles**:
   - Check `backdrop-filter` is applied on glass cards
   - Verify CSS custom properties are used (not hardcoded values)

2. **Transitions**:
   - All interactive elements have transition properties
   - Duration is minimum 0.3s

3. **Performance**:
   - Monitor Performance tab for 60fps during animations
   - No layout thrashing or jank

4. **Responsive**:
   - Test at 1440px (desktop), 768px (tablet), 375px (mobile)
   - No horizontal scrolling
   - Layout adapts gracefully

---

## XII. Code Quality Requirements

### CSS Variables Only

**NEVER** use hardcoded values:
- ❌ `color: #667eea;`
- ✅ `color: var(--accent-primary);`

### Design Tokens

All values must come from design tokens:
- Colors: `--bg-*`, `--accent-*`, `--glass-*`
- Spacing: `--space-*`
- Radius: `--radius-*`
- Shadows: `--shadow-*`, `--glow-*`
- Typography: `--text-*`, `--font-*`
- Transitions: `--transition-*`, `--ease-*`

### No Inline Styles

Avoid inline styles. Use utility classes or component styles.

---

## Conclusion

This design system prioritizes **visual excellence, smooth interactions, and premium feel**. Every pixel, transition, and color choice should contribute to an experience that makes creators say "WOW" and choose our platform over Frame.io.
