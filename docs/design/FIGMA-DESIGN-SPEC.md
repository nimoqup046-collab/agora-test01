# Agora - Figma Design Specifications

> **Version:** 1.0.0
> **Created:** 2026-03-26
> **Designer:** Agora AI Team
> **Status:** Ready for Prototype

---

## 📐 Design System Foundation

### Color Palette

```css
/* Primary Colors */
--bg-primary: #0D0E12;        /* Deep Space Black */
--bg-secondary: #16181C;      /* Secondary Background */
--bg-tertiary: #1E2126;       /* Card/Container */

/* Accent Colors */
--accent-cyan: #00D9FF;       /* Programming Module */
--accent-purple: #A78BFA;     /* Research Module */
--accent-amber: #FBBF24;      /* Reasoning Module */
--accent-emerald: #34D399;    /* AGI Evolution Module */
--accent-rose: #FB7185;       /* Creation Module */

/* Text Colors */
--text-primary: #F4F4F5;      /* Primary Text */
--text-secondary: #A1A1AA;    /* Secondary Text */
--text-tertiary: #71717A;     /* Tertiary Text */

/* Border & Effects */
--border-subtle: rgba(255,255,255,0.08);
--glow-cyan: rgba(0, 217, 255, 0.15);
--glow-purple: rgba(167, 139, 250, 0.15);
```

### Typography

```css
/* Font Families */
--font-mono: 'JetBrains Mono', 'Fira Code', monospace;
--font-sans: 'Inter', system-ui, sans-serif;
--font-cn: 'PingFang SC', 'Microsoft YaHei', sans-serif;

/* Type Scale */
--text-xs: 0.75rem;    /* 12px */
--text-sm: 0.875rem;   /* 14px */
--text-base: 1rem;     /* 16px */
--text-lg: 1.125rem;   /* 18px */
--text-xl: 1.25rem;    /* 20px */
--text-2xl: 1.5rem;    /* 24px */
--text-3xl: 1.875rem;  /* 30px */
--text-4xl: 2.25rem;   /* 36px */
```

### Spacing System

```css
--spacing-1: 0.25rem;  /* 4px */
--spacing-2: 0.5rem;   /* 8px */
--spacing-3: 0.75rem;  /* 12px */
--spacing-4: 1rem;     /* 16px */
--spacing-5: 1.25rem;  /* 20px */
--spacing-6: 1.5rem;   /* 24px */
--spacing-8: 2rem;     /* 32px */
--spacing-10: 2.5rem;  /* 40px */
--spacing-12: 3rem;    /* 48px */
--spacing-16: 4rem;    /* 64px */
```

### Border Radius

```css
--radius-sm: 4px;
--radius-md: 8px;
--radius-lg: 12px;
--radius-xl: 16px;
--radius-2xl: 24px;
--radius-full: 9999px;
```

---

## 🎨 Main Screen Layout

### Canvas Specifications
- **Width:** 1440px (Desktop default)
- **Height:** 900px (Minimum)
- **Background:** `--bg-primary (#0D0E12)`

### Layout Structure
```
┌─────────────────────────────────────────────────────┐
│                    Header (64px)                     │
├─────────────────────────────────────────────────────┤
│                                                       │
│              Main Content (736px)                    │
│                                                       │
│          ┌─────────────────────────┐                 │
│          │                         │                 │
│          │      AGORA LOGO         │                 │
│          │   (120px × 120px)       │                 │
│          │                         │                 │
│          └─────────────────────────┘                 │
│                                                       │
│    ┌────┐  ┌────┐  ┌────┐  ┌────┐  ┌────┐          │
│    │ 📝 │  │ 🔬 │  │ 🧠 │  │ 🧬 │  │ 🎨 │          │
│    │编程│  │科研│  │推理│  │进化│  │创作│          │
│    └────┘  └────┘  └────┘  └────┘  └────┘          │
│     32×32   32×32   32×32   32×32   32×32          │
│                                                       │
└─────────────────────────────────────────────────────┘
```

---

## 🖼️ Pixel Icons Design

### Icon Grid
- **Grid Size:** 32×32px
- **Pixel Size:** 4px per pixel unit
- **Style:** 8-bit pixel art

### Icon 1: Programming (💻)
```
████
█  █
█  █
████
█  █
```
- **Color:** `--accent-cyan (#00D9FF)`
- **Background:** Transparent
- **Export:** SVG + PNG @2x (64×64)

### Icon 2: Research (🔬)
```
 ██
█  █
█ ██ █
█  █
 ██
```
- **Color:** `--accent-purple (#A78BFA)`
- **Background:** Transparent
- **Export:** SVG + PNG @2x (64×64)

### Icon 3: Reasoning (🧠)
```
 ███
██ ██
█   █
█   █
 ██
```
- **Color:** `--accent-amber (#FBBF24)`
- **Background:** Transparent
- **Export:** SVG + PNG @2x (64×64)

### Icon 4: Evolution (🧬)
```
██  ██
 ██ ██
██████
 ██ ██
██  ██
```
- **Color:** `--accent-emerald (#34D399)`
- **Background:** Transparent
- **Export:** SVG + PNG @2x (64×64)

### Icon 5: Creation (🎨)
```
 ████
█    █
█ ██ █
█    █
 █████
```
- **Color:** `--accent-rose (#FB7185)`
- **Background:** Transparent
- **Export:** SVG + PNG @2x (64×64)

---

## 📱 Module 1: Programming Interface

### Layout
```
┌─────────────────────────────────────────────────────────────┐
│◀ Programming                                    🔔 ⚙️      │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌─────────────┐  ┌───────────────────────────────────────┐ │
│  │  Sessions   │  │            Workspace                  │ │
│  │  (280px)    │  │           (Calc Width)               │ │
│  ├─────────────┤  │                                       │ │
│  │🟢 Arena 1   │  │  ┌─────────────────────────────────┐  │ │
│  │🟡 Optimize  │  │  │  Code Editor                     │  │ │
│  │🟢 Debug    │  │  │  ┌─────────────────────────┐    │  │ │
│  │             │  │  │  │ def swarm_optimize():  │    │  │ │
│  │[+ New]     │  │  │  │     agents = [...]       │    │  │ │
│  └─────────────┘  │  │  └─────────────────────────┘    │  │ │
│                   │  └─────────────────────────────────┘  │ │
│  ┌─────────────┐  │                                       │ │
│  │ Agent Stats │  │  ┌─────────────────────────────────┐  │ │
│  │ ●●●○○       │  │  │  Terminal Output                 │  │ │
│  │ 3/5 Active  │  │  │  > Running tests... ✓            │  │ │
│  └─────────────┘  │  │  > Optimization complete          │  │ │
│                   │  └─────────────────────────────────┘  │ │
│                   │                                       │ │
│                   └───────────────────────────────────────┘ │
│                                                               │
│  [🚀 Run] [🔍 Analyze] [📊 Perf] [💾 Save]                   │
└─────────────────────────────────────────────────────────────┘
```

### Component Specifications

#### Sidebar (280px)
- **Background:** `--bg-secondary`
- **Border:** 1px solid `--border-subtle` (right)
- **Padding:** `--spacing-4` (16px)

#### Session Item (48px height)
- **Background:** Transparent
- **Hover:** `--bg-tertiary`
- **Active:** `--bg-tertiary` + border-left: 2px solid `--accent-cyan`
- **Status Dot:** 8px circle
  - 🟢 Online: `--accent-emerald`
  - 🟡 Busy: `--accent-amber`
  - 🔴 Offline: `--accent-rose`

#### Code Editor
- **Background:** `--bg-tertiary`
- **Font:** `--font-mono`, 14px
- **Line Height:** 1.6
- **Padding:** `--spacing-4`
- **Border Radius:** `--radius-md`

#### Terminal Output
- **Background:** `#000000`
- **Font:** `--font-mono`, 13px
- **Color:** `--accent-emerald`
- **Padding:** `--spacing-4`
- **Min Height:** 200px
- **Border Radius:** `--radius-md`

---

## 📚 Module 2: Research Interface

### Layout
```
┌─────────────────────────────────────────────────────────────┐
│◀ Research                                       🔍 📤      │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Knowledge Graph View                [Graph|List]    │    │
│  │  (Height: 400px)                                    │    │
│  │                                                       │    │
│  │        ┌─────┐                                      │    │
│  │        │ AI  │──────┐                               │    │
│  │        └─────┘      │                               │    │
│  │                      ▼                               │    │
│  │               ┌───────────┐                          │    │
│  │        ┌─────│  Deep L   │─────┐                   │    │
│  │        │     └───────────┘     │                   │    │
│  │        ▼                       ▼                    │    │
│  │   ┌─────────┐            ┌─────────┐               │    │
│  │   │  NLP    │            │  RL     │               │    │
│  │   └─────────┘            └─────────┘               │    │
│  │                                                       │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                               │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐                │
│  │ 📚 Papers │  │ 💡 Notes │  │ 🔬 Labs  │                │
│  │   234    │  │   56     │  │   12     │                │
│  └──────────┘  └──────────┘  └──────────┘                │
│                                                               │
│  Recent Additions:                                           │
│  • Transformer Analysis                    [2h ago]         │
│  • RL in AGI Applications                   [Yesterday]      │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

### Component Specifications

#### Knowledge Graph Canvas
- **Height:** 400px
- **Background:** `--bg-secondary`
- **Node Style:**
  - Radius: `--radius-lg`
  - Border: 2px solid `--accent-purple`
  - Font: `--font-sans`, 14px, `--text-primary`
  - Shadow: 0 4px 12px `--glow-purple`

#### Knowledge Card (240px width)
- **Background:** `--bg-tertiary`
- **Border Radius:** `--radius-lg`
- **Padding:** `--spacing-4`
- **Icon:** 32px
- **Count:** 24px, Bold, `--accent-purple`

---

## 🧠 Module 3: Reasoning Interface

### Layout
```
┌─────────────────────────────────────────────────────────────┐
│◀ Reasoning                                      🧠 📋      │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Build Reasoning Chain                              │    │
│  │                                                       │    │
│  │  Input Question:                                     │    │
│  │  ┌─────────────────────────────────────────────┐     │    │
│  │  │ How to optimize swarm algorithm convergence? │     │    │
│  │  └─────────────────────────────────────────────┘     │    │
│  │                                                       │    │
│  │  ┌─────────────────────────────────────────────┐     │    │
│  │  │ Reasoning Steps:                            │     │    │
│  │  │                                             │     │    │
│  │  │ 1. 🎯 Problem Decomposition                 │     │    │
│  │  │    • Convergence factors                    │     │    │
│  │  │    • Current bottlenecks                    │     │    │
│  │  │                                             │     │    │
│  │  │ 2. 🔍 Knowledge Retrieval                   │     │    │
│  │  │    ✓ Found 23 related papers                │     │    │
│  │  │    ✓ Extracted 5 optimization strategies    │     │    │
│  │  │                                             │     │    │
│  │  │ 3. 💡 Logical Inference                     │     │    │
│  │  │    ▶ In progress... (multi-agent reasoning) │     │    │
│  │  │                                             │     │    │
│  │  └─────────────────────────────────────────────┘     │    │
│  │                                                       │    │
│  │  [▶ Start] [💾 Save Chain] [📊 Export]                │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

---

## 🧬 Module 4: Evolution Interface

### Layout
```
┌─────────────────────────────────────────────────────────────┐
│◀ AGI Evolution                                 🧬 ⚡      │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Agent Evolution Monitor                            │    │
│  │                                                       │    │
│  │  Generation: Gen 47                                  │    │
│  │  ┌─────────────────────────────────────────┐         │    │
│  │  │  Fitness Evolution Curve                │         │    │
│  │  │                                          │         │    │
│  │  │     ╱╲    ╱╲                              │         │    │
│  │  │    ╱  ╲  ╱  ╲                            │         │    │
│  │  │   ╱    ╲╱    ╲                           │         │    │
│  │  │  ╱            ╲                          │         │    │
│  │  │ ╱              ╲                         │         │    │
│  │  └──────────────────────────────────────────┘         │    │
│  │                                                       │    │
│  │  Current Population:                                 │    │
│  │  ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐        │    │
│  │  │Agent A  │ │Agent B  │ │Agent C  │ │Agent D  │        │    │
│  │  │ 94.3%  │ │ 87.2%  │ │ 91.8%  │ │ 89.5%  │        │    │
│  │  │ ✓Elite │ │        │ │        │ │        │        │    │
│  │  └────────┘ └────────┘ └────────┘ └────────┘        │    │
│  │                                                       │    │
│  │  Evolution Parameters:                               │    │
│  │  • Mutation Rate: 0.05    • Crossover Rate: 0.7     │    │
│  │  • Population: 50         • Elite Retention: 10%    │    │
│  │                                                       │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

---

## 🎨 Module 5: Creation Interface

### Layout
```
┌─────────────────────────────────────────────────────────────┐
│◀ Creation                                       ✨ 🎨      │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Creation Studio                                    │    │
│  │                                                       │    │
│  │  Creation Type:                                      │    │
│  │  [📝 Text] [🎨 Image] [🎵 Audio] [🎬 Video] [💻 Code]   │    │
│  │                                                       │    │
│  │  Prompt:                                             │    │
│  │  ┌─────────────────────────────────────────────┐     │    │
│  │  │ An AI assistant thinking in a late-night    │     │    │
│  │  │ laboratory...                                │     │    │
│  │  └─────────────────────────────────────────────┘     │    │
│  │                                                       │    │
│  │  Style Presets:                                      │    │
│  │  [Sci-Fi] [Cyberpunk] [Minimal] [Pixel Art] [Watercolor]│    │
│  │                                                       │    │
│  │  ┌─────────────────────────────────────────────┐     │    │
│  │  │                                             │     │    │
│  │  │          [ Generation Preview ]            │     │    │
│  │  │                                             │     │    │
│  │  │                                             │     │    │
│  │  └─────────────────────────────────────────────┘     │    │
│  │                                                       │    │
│  │  AI Collaboration:                                    │    │
│  │  💡 Suggestion: Add more lighting details             │    │
│  │  🔄 Variants: Generated 3 different styles            │    │
│  │                                                       │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

---

## ⚡ Animation Specifications

### Page Transition
```css
.module-transition {
  opacity: 0;
  transform: translateY(20px) scale(0.95);
  transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
}

.module-transition.active {
  opacity: 1;
  transform: translateY(0) scale(1);
}
```

### Pixel Icon Hover
```css
.pixel-icon {
  transition: all 0.3s ease;
  filter: drop-shadow(0 0 8px currentColor);
}

.pixel-icon:hover {
  transform: translateY(-8px);
  filter: drop-shadow(0 0 16px currentColor);
}
```

### Breathing Glow
```css
@keyframes pulse-glow {
  0%, 100% {
    box-shadow: 0 0 8px var(--glow-color);
  }
  50% {
    box-shadow: 0 0 20px var(--glow-color);
  }
}
```

---

## 📱 Responsive Breakpoints

| Breakpoint | Width | Layout Changes |
|------------|-------|----------------|
| Desktop | > 1440px | Full layout, max-width 1400px |
| Laptop | 1024-1440px | Compact spacing |
| Tablet | 768-1024px | Stack sidebar, hide non-essential |
| Mobile | < 768px | Single column, bottom nav |

---

## 🎯 Figma Implementation Checklist

### Main Screen
- [ ] Create 1440×900 frame
- [ ] Set up color styles
- [ ] Create text styles
- [ ] Design Agora logo (120×120)
- [ ] Create 5 pixel icons (32×32)
- [ ] Layout main content (736px)

### Module Screens
- [ ] Programming module interface
- [ ] Research module interface
- [ ] Reasoning module interface
- [ ] Evolution module interface
- [ ] Creation module interface

### Components
- [ ] Sidebar component
- [ ] Session list item
- [ ] Code editor component
- [ ] Terminal output
- [ ] Knowledge graph node
- [ ] Knowledge card
- [ ] Button variants
- [ ] Input fields

### Interactions
- [ ] Page transition prototype
- [ ] Icon hover states
- [ ] Button click feedback
- [ ] Responsive variants

### Deliverables
- [ ] Main screen design
- [ ] 5 module screens
- [ ] Component library
- [ ] Interactive prototype
- [ ] Design system documentation
- [ ] Asset export (icons, logos)

---

## 📦 Asset Export List

### Icons
```
icons/
├── logo.png (120×120, 256×256)
├── logo@2x.png (240×240, 512×512)
├── programming.svg (64×64)
├── research.svg (64×64)
├── reasoning.svg (64×64)
├── evolution.svg (64×64)
└── creation.svg (64×64)
```

### Screenshots
```
screenshots/
├── main-screen.png (1440×900)
├── programming-module.png (1440×900)
├── research-module.png (1440×900)
├── reasoning-module.png (1440×900)
├── evolution-module.png (1440×900)
└── creation-module.png (1440×900)
```

---

**Next Steps:**
1. Open Figma
2. Create new project "Agora"
3. Set up design system (colors, typography)
4. Create main screen frame
5. Design 5 module screens
6. Build component library
7. Create interactive prototype
8. Share with team for review

**Design References:**
- Linear: https://linear.design/
- Raycast: https://raycast.com/
- Vercel: https://vercel.com/design
- Pixel Art: https://pixilart.com/

---

*This specification provides everything needed to create a comprehensive Figma prototype for Agora.*
