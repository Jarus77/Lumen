# Collaborative Video Editing - Style Guide

This style guide provides quick reference for implementing the Liquid Glass design system.

---

## Quick Reference: CSS Custom Properties

### Colors

```css
/* Backgrounds */
--bg-space: #0a0a0f;
--bg-glass: rgba(18, 18, 18, 0.6);
--bg-card: rgba(18, 18, 18, 0.6);

/* Borders */
--glass-border: rgba(255, 255, 255, 0.06);
--glass-border-hover: rgba(255, 255, 255, 0.1);
--accent-border: rgba(102, 126, 234, 0.5);

/* Gradients */
--accent-gradient: radial-gradient(circle at center, rgba(102, 126, 234, 0.05) 0%, transparent 70%);
--accent-gradient-border: linear-gradient(135deg, rgba(102, 126, 234, 0.5), rgba(167, 139, 250, 0.5));

/* Semantic Colors */
--accent-primary: #667eea;
--accent-purple: #a78bfa;
--success: #10b981;
--warning: #f59e0b;
--error: #ef4444;
--info: #3b82f6;

/* Text Colors */
--text-primary: rgba(255, 255, 255, 0.95);
--text-secondary: rgba(255, 255, 255, 0.7);
--text-tertiary: rgba(255, 255, 255, 0.5);
--text-muted: rgba(255, 255, 255, 0.3);

/* Dot Pattern */
--dot-pattern: radial-gradient(circle, rgba(255, 255, 255, 0.03) 1px, transparent 1px);
--dot-size: 40px 40px;
```

### Spacing

```css
--space-1: 4px;
--space-2: 8px;
--space-3: 12px;
--space-4: 16px;
--space-5: 20px;
--space-6: 24px;
--space-8: 32px;
--space-10: 40px;
--space-12: 48px;
--space-16: 64px;
--space-20: 80px;
--space-24: 96px;
```

### Border Radius

```css
--radius-sm: 8px;
--radius-md: 12px;
--radius-lg: 16px;
--radius-xl: 24px;
--radius-full: 9999px;
```

### Shadows

```css
--shadow-card: 0 8px 32px rgba(0, 0, 0, 0.4);
--shadow-card-hover: 0 12px 48px rgba(0, 0, 0, 0.6);
--shadow-lg: 0 20px 60px rgba(0, 0, 0, 0.5);

--glow-accent: 0 0 20px rgba(102, 126, 234, 0.4);
--glow-focus: 0 0 0 3px rgba(102, 126, 234, 0.3);
```

### Typography

```css
/* Font Families */
--font-sans: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Inter', sans-serif;
--font-mono: 'SF Mono', 'Monaco', 'Cascadia Code', monospace;

/* Font Sizes */
--text-xs: 12px;
--text-sm: 14px;
--text-base: 16px;
--text-lg: 18px;
--text-xl: 20px;
--text-2xl: 24px;
--text-3xl: 30px;
--text-4xl: 36px;

/* Font Weights */
--font-normal: 400;
--font-medium: 500;
--font-semibold: 600;
--font-bold: 700;

/* Line Heights */
--leading-tight: 1.2;
--leading-normal: 1.5;
--leading-relaxed: 1.6;
```

### Transitions

```css
--transition-base: 0.3s cubic-bezier(0.4, 0, 0.2, 1);
--transition-slow: 0.5s cubic-bezier(0.4, 0, 0.2, 1);
--transition-fast: 0.2s cubic-bezier(0.4, 0, 0.2, 1);

--ease-in-out: cubic-bezier(0.4, 0, 0.2, 1);
--ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);
```

---

## Component Patterns

### Glass Card

```css
.glass-card {
  background: var(--bg-glass);
  backdrop-filter: blur(20px) saturate(180%);
  border: 1px solid var(--glass-border);
  border-radius: var(--radius-lg);
  padding: var(--space-6);
  box-shadow: var(--shadow-card);
  transition: all var(--transition-base);
}

.glass-card:hover {
  transform: translateY(-4px);
  border-color: var(--glass-border-hover);
  box-shadow: var(--shadow-card-hover);
}
```

### Button Primary

```css
.btn-primary {
  background: linear-gradient(135deg, var(--accent-primary), var(--accent-purple));
  color: var(--text-primary);
  border: none;
  border-radius: var(--radius-md);
  padding: var(--space-3) var(--space-6);
  font-size: var(--text-base);
  font-weight: var(--font-medium);
  transition: all var(--transition-base);
  cursor: pointer;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: var(--glow-accent);
  opacity: 0.9;
}

.btn-primary:focus {
  outline: none;
  box-shadow: var(--glow-focus);
}
```

### Button Secondary (Glass)

```css
.btn-secondary {
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(10px);
  color: var(--text-primary);
  border: 1px solid var(--glass-border);
  border-radius: var(--radius-md);
  padding: var(--space-3) var(--space-6);
  font-size: var(--text-base);
  font-weight: var(--font-medium);
  transition: all var(--transition-base);
  cursor: pointer;
}

.btn-secondary:hover {
  background: rgba(255, 255, 255, 0.1);
  border-color: var(--glass-border-hover);
  transform: translateY(-2px);
}
```

### Input Field

```css
.input {
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(10px);
  border: 1px solid var(--glass-border);
  border-radius: var(--radius-md);
  padding: var(--space-3) var(--space-4);
  color: var(--text-primary);
  font-size: var(--text-base);
  font-family: var(--font-sans);
  transition: all var(--transition-base);
  width: 100%;
}

.input::placeholder {
  color: var(--text-muted);
}

.input:focus {
  outline: none;
  border-color: var(--accent-border);
  box-shadow: var(--glow-focus);
  background: rgba(255, 255, 255, 0.08);
}
```

### Video Card

```css
.video-card {
  background: var(--bg-glass);
  backdrop-filter: blur(20px) saturate(180%);
  border: 1px solid var(--glass-border);
  border-radius: var(--radius-lg);
  padding: 0;
  overflow: hidden;
  box-shadow: var(--shadow-card);
  transition: all var(--transition-base);
  position: relative;
}

.video-card:hover {
  transform: translateY(-4px);
  border-color: var(--glass-border-hover);
  box-shadow: var(--shadow-card-hover);
}

.video-card:hover .video-controls {
  opacity: 1;
}

.video-card:hover .video-actions {
  opacity: 1;
}

.video-controls {
  opacity: 0;
  transition: opacity var(--transition-base);
}

.video-actions {
  position: absolute;
  top: var(--space-4);
  right: var(--space-4);
  opacity: 0;
  transition: opacity var(--transition-base);
}
```

### Modal/Dialog

```css
.modal {
  background: var(--bg-glass);
  backdrop-filter: blur(40px) saturate(180%);
  border: 1px solid var(--glass-border);
  border-radius: var(--radius-xl);
  padding: var(--space-8);
  box-shadow: var(--shadow-lg);
  max-width: 600px;
  width: 90%;
}

.modal-backdrop {
  background: rgba(0, 0, 0, 0.7);
  backdrop-filter: blur(4px);
}
```

### Progress Bar

```css
.progress {
  height: 2px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: var(--radius-full);
  overflow: hidden;
  transition: height var(--transition-base);
}

.progress:hover {
  height: 4px;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, var(--accent-primary), var(--accent-purple));
  border-radius: var(--radius-full);
  transition: width var(--transition-base);
}
```

### Avatar

```css
.avatar {
  width: 40px;
  height: 40px;
  border-radius: var(--radius-full);
  border: 2px solid var(--glass-border);
  overflow: hidden;
  transition: all var(--transition-base);
}

.avatar:hover {
  border-color: transparent;
  box-shadow: 0 0 0 2px var(--accent-primary), var(--glow-accent);
}
```

### Badge/Tag

```css
.badge {
  display: inline-flex;
  align-items: center;
  gap: var(--space-2);
  padding: var(--space-1) var(--space-3);
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border: 1px solid var(--glass-border);
  border-radius: var(--radius-full);
  font-size: var(--text-sm);
  font-weight: var(--font-medium);
  color: var(--text-secondary);
}

.badge-success {
  background: rgba(16, 185, 129, 0.2);
  border-color: var(--success);
  color: var(--success);
}

.badge-warning {
  background: rgba(245, 158, 11, 0.2);
  border-color: var(--warning);
  color: var(--warning);
}

.badge-error {
  background: rgba(239, 68, 68, 0.2);
  border-color: var(--error);
  color: var(--error);
}
```

---

## Layout Patterns

### Page Container

```css
.page-container {
  min-height: 100vh;
  background: var(--bg-space);
  background-image: var(--dot-pattern);
  background-size: var(--dot-size);
  position: relative;
}

.page-container::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: var(--accent-gradient);
  pointer-events: none;
}
```

### Grid Layout

```css
.grid {
  display: grid;
  gap: var(--space-6);
}

.grid-2 {
  grid-template-columns: repeat(2, 1fr);
}

.grid-3 {
  grid-template-columns: repeat(3, 1fr);
}

.grid-4 {
  grid-template-columns: repeat(4, 1fr);
}

/* Responsive */
@media (max-width: 768px) {
  .grid-2,
  .grid-3,
  .grid-4 {
    grid-template-columns: 1fr;
  }
}
```

### Section Spacing

```css
.section {
  padding: var(--space-12) 0;
}

.section-lg {
  padding: var(--space-16) 0;
}

.container {
  max-width: 1440px;
  margin: 0 auto;
  padding: 0 var(--space-6);
}
```

---

## Animation Utilities

### Hover Lift

```css
.hover-lift {
  transition: transform var(--transition-base);
}

.hover-lift:hover {
  transform: translateY(-4px);
}
```

### Fade In

```css
@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.fade-in {
  animation: fadeIn var(--transition-base) var(--ease-in-out);
}
```

### Scale In

```css
@keyframes scaleIn {
  from {
    opacity: 0;
    transform: scale(0.95);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

.scale-in {
  animation: scaleIn var(--transition-base) var(--ease-in-out);
}
```

---

## Responsive Breakpoints

```css
/* Mobile First */
@media (min-width: 640px) { /* sm */ }
@media (min-width: 768px) { /* md */ }
@media (min-width: 1024px) { /* lg */ }
@media (min-width: 1280px) { /* xl */ }
@media (min-width: 1536px) { /* 2xl */ }
```

---

## Accessibility Utilities

### Focus Visible

```css
.focus-visible:focus-visible {
  outline: none;
  box-shadow: var(--glow-focus);
  border-color: var(--accent-border);
}
```

### Screen Reader Only

```css
.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border-width: 0;
}
```

---

## Common Mistakes to Avoid

### ❌ DON'T:

```css
/* Hardcoded colors */
background: #667eea;

/* Too-fast transitions */
transition: 0.15s;

/* Linear easing */
transition: 0.3s linear;

/* Solid backgrounds on glass elements */
background: rgb(18, 18, 18);

/* Small border radius */
border-radius: 4px;

/* Tight spacing */
padding: 12px;
```

### ✅ DO:

```css
/* Use CSS variables */
background: var(--accent-primary);

/* Proper transition duration */
transition: var(--transition-base);

/* Custom easing */
transition: 0.3s var(--ease-in-out);

/* Semi-transparent backgrounds */
background: var(--bg-glass);
backdrop-filter: blur(20px) saturate(180%);

/* Appropriate border radius */
border-radius: var(--radius-lg);

/* Generous spacing */
padding: var(--space-6);
```

---

## Performance Tips

1. **Use `will-change` sparingly** for frequently animated elements
2. **Avoid animating** `width`, `height`, `top`, `left` - use `transform` instead
3. **Limit backdrop-filter** usage to necessary elements (can be GPU-intensive)
4. **Use `transform: translateZ(0)` to force GPU acceleration** if needed
5. **Debounce scroll/resize handlers**

---

## Browser Compatibility Notes

### Backdrop Filter

- **Chrome/Edge**: Full support
- **Safari**: Full support
- **Firefox**: Requires flag (provide fallback)

**Fallback:**
```css
@supports not (backdrop-filter: blur(20px)) {
  .glass-card {
    background: rgba(18, 18, 18, 0.95);
  }
}
```

---

## Design Checklist for Every Component

- [ ] Uses CSS custom properties (no hardcoded values)
- [ ] Has backdrop-filter on glass elements
- [ ] Transitions are minimum 0.3s
- [ ] Uses custom easing (not linear/ease)
- [ ] Spacing follows 4px grid system
- [ ] Border radius from defined scale
- [ ] Shadows are deep (not light)
- [ ] Hover states have lift effect
- [ ] Focus states have glow
- [ ] Accessible keyboard navigation
- [ ] Works at all breakpoints
- [ ] 60fps animations (no jank)
- [ ] Feels premium and calm
