---
name: sci-simplestyle-slides
description: >-
  Create clean, pure-white, zero-AI-slop academic and scientific presentation slides
  (PowerPoint .pptx) for IEEE/ACM conferences, tutorials, thesis defenses, and research
  group meetings. Enforces self-explained content, audience-first Q&A structure, unified
  Times New Roman + FangSong (仿宋) typography, text-left / text-top reading flow,
  restrained pure colors, simple bullets without weird boxes, and 200-DPI visual auditing.
  Use this skill whenever the user asks to design, draft, review, or generate scientific
  or academic PPTX slides in a clean minimalist professor style.
---

# Sci-SimpleStyle Academic Slides Skill

Build rigorous, pure-white scientific slide decks that look like they were crafted by an experienced research professor — never like generic AI-generated pastel card templates.

## Three Fundamental Principles (Non-Negotiable)

1. **Self-Explained (Deaf Reader = Blind Listener)**
   - A reader silently reading only the slides must gain the **exact same core understanding** as a listener hearing only the live talk.
   - Write informative, conclusion-oriented slide titles; pair every figure with concise bullets stating *what to look at* and *what it proves*. Never leave silent, unannotated figures or cryptic fragments.
2. **Balanced Detail, Controlled Density & Progressive Disclosure**
   - Every slide carries **one clear core claim + concrete supporting details** — never an unreadable wall of prose.
   - Never cram complex mechanisms onto a single overcrowded slide: **split into 2–3 sequential slides**, or use **minimal native progressive animations** (e.g., `Appear`) to reveal steps cleanly.
3. **Audience-First Q&A Mindset (Internal Thinking & Review Check)**
   - While designing and reviewing every slide, explicitly ask: *"If I were sitting in the audience looking at this slide right now, what question or skepticism would immediately pop into my head?"*
   - Weave the answer **naturally** as concrete evidence/bullets on the same slide or the next — **never** print literal meta-labels like `"Audience Question:"` or `"观众常见疑问："` onto the slide itself.

## Visual & Typography Iron Laws

Read [PRINCIPLES_AND_STYLE.md](./references/PRINCIPLES_AND_STYLE.md) for full details. Core rules:

- **Canvas**: 16:9 widescreen (`13.333 × 7.500 in`), pure white `#FFFFFF` background.
- **Unified Fonts**:
  - English / Numbers: **`Times New Roman`**
  - Chinese: **`仿宋` (`FangSong`)**
  - Code / CLI only: **`Consolas`** (monospace)
- **Restrained Pure-Color Palette** (NO muddy grays, NO rainbow palettes, NO gradients):
  - Title: Pure Deep Navy `#002060`
  - Body text: Pure Black `#000000`
  - Emphasis / Subheadings: Pure Vivid Blue `#0033CC`
  - Header divider & Warnings / Key numbers: Pure Deep Red `#C00000`
- **Default Reading Flow (Text First)**:
  - Horizontal split → **Text on the Left, Figure on the Right** (`文字在左，图在右`).
  - Vertical split → **Text on Top, Figure on Bottom** (`文字在上，图片在下`).
- **Simple Bullets — Zero Weird Boxes**:
  - Put plain, borderless textboxes and clean figures directly on white.
  - **Strictly forbidden**: pastel rounded cards, bottom `"Next Question / Key Takeaway"` tinted boxes, artificial gray cross-divider lines, decorative borders around photos/figures, ugly self-drawn wireframe flowcharts, raw internal directory trees, or weird decorative Unicode bullets (`▸`). See [ANTI_PATTERNS.md](./references/ANTI_PATTERNS.md).
- **Figure Reuse (`图片再用`)**:
  - Prefer real, crisp figures from papers, benchmarks, and experiments over reinvented box diagrams.
  - Crop cleanly at high DPI without clipping axes or subcaptions; alpha-composite RGBA transparent figures onto pure white.

## Standard 4-Step Workflow

### Step 1 — Plan & Slice
- Lock audience, narrative arc, and slice boundaries (5–15 slides per slice for long decks).
- For multi-session projects, maintain a lightweight `MEMORY.md` tracking locked facts, slide ranges, and figure usage to prevent cross-slice image duplication.

### Step 2 — Draft & Review Per-Slide Markdown First
- Before generating any `.pptx`, draft `slides.md` for the current slice specifying for each slide:
  1. **Title & Core Takeaway** (self-explained claim)
  2. **Layout Recipe** (from [LAYOUT_RECIPES.md](./references/LAYOUT_RECIPES.md): default `Text-Left / Figure-Right` or `Text-Top / Figure-Bottom`)
  3. **Exact Bullets** (3–5 short bullets, 4–12 English words or 15–25 Chinese chars each)
  4. **Figure Source & Citation** (verified asset path or clean matplotlib chart)
  5. **Audience Q&A Check** (*"What will the audience ask here, and how is it answered?"*)
- Present `slides.md` to the user for approval (unless the user explicitly asks to build directly).

### Step 3 — Build PPTX with Unified Scripts
- Prepare clean high-DPI figures using [scripts/asset_tools.py](./scripts/asset_tools.py) (PDF cropping, white-background RGBA compositing, collision-free serif matplotlib styling).
- Build the deck using [scripts/slide_kit.py](./scripts/slide_kit.py) (enforces pure palette, dual-script `Times New Roman + 仿宋` XML font bindings, clean booktabs tables, aspect-ratio-locked image fitting, and optional minimal `Appear` animations — see [ANIMATION_GUIDE.md](./references/ANIMATION_GUIDE.md)).
- Reference [examples/demo_deck.py](./examples/demo_deck.py) for clean idiomatic usage.

### Step 4 — Mandatory 200-DPI Visual Audit
- Render every slide to 200-DPI PNGs via:
  ```bash
  python skills/sci-simplestyle-slides/scripts/render_preview.py <deck.pptx> <preview_dir>
  ```
- **Visually inspect EVERY SINGLE rendered PNG** before declaring completion. Check for:
  - Text overflow, line-wrap orphans, or text colliding with figures/columns
  - Clipped plot axes, severed connector lines, or black backgrounds from RGBA transparency
  - Overcrowded slides (if dense, split into two slides!)
  - Any accidental AI-slop boxes, divider lines, or inconsistent fonts/colors
- Fix every visual defect and re-verify the re-rendered PNGs before delivering the `.pptx`.

## Reference Index

- [PRINCIPLES_AND_STYLE.md](./references/PRINCIPLES_AND_STYLE.md) — Three principles, typography, pure palette, and reading-flow rules
- [LAYOUT_RECIPES.md](./references/LAYOUT_RECIPES.md) — Six clean coordinate-tested pure-white slide layouts
- [ANTI_PATTERNS.md](./references/ANTI_PATTERNS.md) — Concrete AI-slop failures to avoid and pre-delivery audit checklist
- [ANIMATION_GUIDE.md](./references/ANIMATION_GUIDE.md) — When to split slides vs. when to use simple progressive `Appear` animations
