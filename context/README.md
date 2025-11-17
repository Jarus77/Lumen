# Design System & Review Workflow

This directory contains the design system documentation and guidelines for the collaborative video editing application. Our "Liquid Glass" design philosophy ensures a premium, calm, and focused user experience.

## Design Documentation

### Active Design Files

- **[design-principles.md](./design-principles.md)** - Comprehensive design principles for the "Liquid Glass" design system
  - Core philosophy and values
  - Color system and glass effects
  - Animation and transition standards
  - Spacing, typography, and layout guidelines
  - Accessibility requirements
  - Brand positioning checklist

- **[style-guide.md](./style-guide.md)** - Quick reference implementation guide
  - CSS custom properties (design tokens)
  - Component patterns and examples
  - Layout utilities
  - Animation patterns
  - Common mistakes to avoid
  - Performance tips

- **[design-principles-example.md](./design-principles-example.md)** - Generic SaaS design checklist template (reference only)

## Design Review System

This project uses Claude Code's automated design review system to maintain world-class UI/UX standards.

### How to Use

**1. Agent-Based Review (`@design-review`)**
- Invoke the design review agent directly: "Hey @design-review, please review the dashboard page"
- Agent will navigate to the live preview, test interactions, and validate against design principles
- Provides comprehensive report with screenshots and categorized findings

**2. Slash Command (`/design-review`)**
- Use `/design-review` to automatically review all git changes on current branch
- Reviews code diff and tests live environment
- Reports on design system compliance and visual quality

**3. Continuous Validation**
- After making UI changes, always verify against `/context/design-principles.md`
- Check glass effects, transitions, spacing, and animations
- Ensure no hardcoded values (use CSS custom properties)

### Implementation Features

- **Live Environment Testing**: Uses Playwright MCP to interact with actual UI in real-time
- **Design System Validation**: Checks for "Liquid Glass" compliance (glass effects, 0.3s transitions, generous spacing)
- **Multi-Phase Review**: Covers interactions, responsiveness, visual polish, accessibility, robustness, and code health
- **CLAUDE.md Integration**: Design guidelines are referenced automatically by Claude Code
- **Structured Feedback**: Issues categorized as Blocker, High-Priority, Medium-Priority, or Nitpick

### Core Principles

Our design system prioritizes:
1. **Premium & Indie** - Not corporate or stuffy
2. **Calm & Focused** - Not cluttered or busy
3. **10x Better than Frame.io** - Visual excellence as a competitive advantage
4. **Generous Spacing** - "2x more generous" than competitors
5. **Smooth 60fps Animations** - No instant transitions

### Resources

- **Agent Configuration**: `/.claude/agents/design-review-agent.md` (active agent)
- **Slash Command**: `/.claude/commands/design-review.md` (active command)
- **CLAUDE.md Integration**: Design review section added to main project instructions
- **Video Tutorial**: [Patrick Ellis' Design Review Workflow](https://www.youtube.com/watch?v=xOO8Wt_i72s)