# CipherQC — Design System

A shared design system for the dashboard and landing page. Calm, dense, trustworthy security console aesthetic.

## Tokens

Defined in `dashboard/src/styles/tokens.css` as CSS custom properties and mirrored in Tailwind config.

### Colours

#### Semantic

| Token | Light | Dark | Usage |
|-------|-------|------|-------|
| `--color-bg-primary` | `#ffffff` | `#0f172a` | Main background |
| `--color-bg-secondary` | `#f8fafc` | `#1e293b` | Cards, panels |
| `--color-bg-tertiary` | `#f1f5f9` | `#334155` | Hover states |
| `--color-text-primary` | `#0f172a` | `#f8fafc` | Body text |
| `--color-text-secondary` | `#475569` | `#94a3b8` | Muted text |
| `--color-text-tertiary` | `#64748b` | `#64748b` | Disabled |
| `--color-border` | `#e2e8f0` | `#334155` | Dividers |

#### Status

| Token | Hex | Usage |
|-------|-----|-------|
| `--color-safe` | `#14b8a6` (teal-500) | Quantum-safe, fixed, passing |
| `--color-warning` | `#f97316` (orange-500) | Needs attention, plan required |
| `--color-critical` | `#ef4444` (red-500) | Critical severity only |
| `--color-high` | `#f59e0b` (amber-500) | High severity |
| `--color-medium` | `#eab308` (yellow-500) | Medium severity |
| `--color-low` | `#22c55e` (green-500) | Low severity |

**Accessibility note:** Status colours differ in lightness, not just hue. Every status also has a text label or icon.

#### Accent

| Token | Hex | Usage |
|-------|-----|-------|
| `--color-accent` | `#0ea5e9` (sky-500) | Interactive elements |
| `--color-accent-hover` | `#0284c7` (sky-600) | Hover state |

### Typography

| Token | Value | Usage |
|-------|-------|-------|
| `--font-sans` | Inter, system-ui, sans-serif | UI text |
| `--font-mono` | JetBrains Mono, monospace | Code, paths |

#### Scale

| Token | Size | Line height | Usage |
|-------|------|-------------|-------|
| `--text-xs` | 12px | 16px | Chips, badges |
| `--text-sm` | 13px | 18px | Secondary text |
| `--text-base` | 14px | 20px | Body text |
| `--text-lg` | 16px | 24px | Emphasis |
| `--text-xl` | 20px | 28px | Section headers |
| `--text-2xl` | 26px | 32px | Page titles |
| `--text-3xl` | 34px | 40px | Hero text |

### Spacing

| Token | Value |
|-------|-------|
| `--space-1` | 4px |
| `--space-2` | 8px |
| `--space-3` | 12px |
| `--space-4` | 16px |
| `--space-5` | 20px |
| `--space-6` | 24px |
| `--space-8` | 32px |
| `--space-10` | 40px |
| `--space-12` | 48px |
| `--space-16` | 64px |

### Radius

| Token | Value | Usage |
|-------|-------|-------|
| `--radius-sm` | 4px | Chips, badges |
| `--radius-md` | 6px | Buttons, inputs |
| `--radius-lg` | 8px | Cards, panels |
| `--radius-xl` | 12px | Modals |

### Elevation (shadows)

| Token | Value | Usage |
|-------|-------|-------|
| `--shadow-sm` | `0 1px 2px rgba(0,0,0,0.05)` | Subtle lift |
| `--shadow-md` | `0 4px 6px -1px rgba(0,0,0,0.1)` | Cards |
| `--shadow-lg` | `0 10px 15px -3px rgba(0,0,0,0.1)` | Dropdowns |
| `--shadow-xl` | `0 20px 25px -5px rgba(0,0,0,0.1)` | Modals |

### Motion

| Token | Value | Usage |
|-------|-------|-------|
| `--duration-fast` | 100ms | Hover states |
| `--duration-normal` | 200ms | Transitions |
| `--duration-slow` | 300ms | Panel slides |
| `--easing-default` | `cubic-bezier(0.4, 0, 0.2, 1)` | Most transitions |

---

## Components

Built on shadcn/ui with customizations.

### App shell

- Side navigation (collapsible)
- Top bar with org switcher, profile menu
- Main content area with breadcrumbs
- Command palette (⌘K)

### KPI card

- Large metric value
- Label below
- Optional trend indicator (↑/↓ with percentage)
- Optional sparkline

### Severity chip

| Severity | Background | Text | Icon |
|----------|------------|------|------|
| Critical | `--color-critical` | white | ⚠️ |
| High | `--color-high` | black | — |
| Medium | `--color-medium` | black | — |
| Low | `--color-low` | white | — |

### Status chip

| Status | Background | Text |
|--------|------------|------|
| Quantum-safe | `--color-safe` | white |
| Needs plan | `--color-warning` | black |
| In progress | `--color-accent` | white |
| Open | `--color-bg-tertiary` | primary |

### Data table

- Sticky header
- Sortable columns (click header)
- Filterable (search + dropdowns)
- Row selection with checkboxes
- Pagination
- Empty state when no data

### Finding detail panel

- Slide-out panel from right
- Code snippet with syntax highlighting
- Risk score breakdown
- Policy violation details
- "Generate fix PR" button
- Timeline of status changes

### Code diff viewer

- Side-by-side or unified view
- Syntax highlighting
- Line numbers
- Addition/deletion highlighting

### Progress stepper

For fix status flow:
1. Open → 2. Fix drafted → 3. Tests passed → 4. In review → 5. Merged

### Policy profile switcher

Dropdown with profiles:
- NIST IR 8547
- CNSA 2.0 (future)
- EU Roadmap (future)
- India DST

Shows active profile and deadline.

### Deadline countdown

- Days remaining to policy deadline
- Colour shifts: green (>90 days) → yellow (30-90) → orange (7-30) → red (<7)

### Empty states

- Illustration (subtle, monochrome)
- Headline
- Description
- Primary action button

### Toasts

- Success (green)
- Error (red)
- Warning (orange)
- Info (blue)
- Auto-dismiss after 5s
- Manual dismiss (×)

### Command palette

- ⌘K to open
- Search repos, findings, actions
- Recent searches
- Keyboard navigation

---

## Data visualization

### Rules

- Bar and line charts only (MVP)
- One accent colour per series
- Label values directly on chart
- No 3D effects
- No gradients
- No pie charts
- Accessible colours (differ in lightness)

### Chart colours

```css
--chart-1: #0ea5e9; /* sky-500, primary series */
--chart-2: #14b8a6; /* teal-500, safe/fixed */
--chart-3: #f97316; /* orange-500, warning */
--chart-4: #ef4444; /* red-500, critical */
--chart-5: #8b5cf6; /* violet-500, auxiliary */
```

---

## Accessibility

### Requirements

- WCAG 2.1 AA compliance
- Colour contrast ≥ 4.5:1 for text, ≥ 3:1 for large text
- Focus rings visible on all interactive elements
- Skip-to-content link
- Keyboard navigation for all actions
- Touch targets ≥ 44px × 44px
- Screen reader labels for icons
- Reduced motion support via `prefers-reduced-motion`

### Testing

- axe-core in CI (zero serious violations)
- Manual keyboard navigation testing
- VoiceOver/NVDA spot checks

---

## File structure

```
dashboard/src/
  styles/
    tokens.css      # CSS custom properties
    globals.css     # Base styles, Tailwind imports
  components/
    ui/             # shadcn/ui components
    kpi-card.tsx
    severity-chip.tsx
    status-chip.tsx
    finding-panel.tsx
    diff-viewer.tsx
    ...
```

---

## Branding

**Product name:** CipherQC

**Tagline:** Find quantum-vulnerable crypto. Ship tested fixes.

**"Developed by CipherQC" placement:**
- Side nav: subtle text under logo (12px, secondary color)
- PDF report footer: "Generated by CipherQC"
- SARIF output: `tool.driver.name: "CipherQC"`
- PR body: "Generated by [CipherQC](https://cipherqc.dev)"
- MCP tool descriptions: "CipherQC post-quantum crypto scanner"

**Logo:** TBD (placeholder: "CipherQC" in Inter SemiBold)

---

*Last updated: 2026-12-08*
