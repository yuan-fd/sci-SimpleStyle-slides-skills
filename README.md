# Sci-SimpleStyle Slides Skill

**An Agent Skill and Python PPTX toolkit for building pure-white, zero-AI-slop academic and scientific presentation slides.**

Most AI slide generators default to pastel rounded cards, cluttered gradients, decorative icons, and vague one-liners — styles that immediately stand out (in the wrong way) at IEEE/ACM conferences, tutorials, thesis defenses, and research group meetings.

**`sci-SimpleStyle-slides-skills`** distills practical academic presentation discipline into a reusable Agent Skill (compatible with **Antigravity**, **Claude Code**, **Codex**, and **Cursor**) paired with a clean `python-pptx` toolkit and a 200-DPI visual audit renderer.

---

## Visual Showcase

Every slide below is generated directly from code using [`examples/demo_deck.py`](skills/sci-simplestyle-slides/examples/demo_deck.py) and audited at 200 DPI via [`scripts/render_preview.py`](skills/sci-simplestyle-slides/scripts/render_preview.py) — zero manual PowerPoint tweaking.

### 1. Text Left, Figure Right (Default Horizontal Reading Flow)
*Leads with a conclusion-oriented title and concise unboxed bullets on the left; backs the claim with a crisp serif figure on the right.*

![Text Left Figure Right](docs/previews/02_text_left_figure_right.png)

### 2. Text Top, Figure Bottom (Default Vertical Reading Flow)
*Ideal for wide multi-panel charts and system pipelines: sets up the takeaway at the top, then drops the reader's eye straight onto the visual proof below.*

![Text Top Figure Bottom](docs/previews/03_text_top_figure_bottom.png)

### 3. Academic Booktabs Three-Line Table & Pure-White Cover
*Zero cell borders, zero zebra fills — pure typography and restrained red/blue highlights carry the entire visual hierarchy.*

<table>
  <tr>
    <td width="50%">
      <img src="docs/previews/04_booktabs_table.png" alt="Academic Booktabs Three-Line Table" />
      <p align="center"><em>Academic Three-Line Table + Single-Line Takeaway</em></p>
    </td>
    <td width="50%">
      <img src="docs/previews/01_cover.png" alt="Pure-White Academic Cover" />
      <p align="center"><em>Pure-White Cover (Zero Clutter)</em></p>
    </td>
  </tr>
</table>

### 4. Native Bilingual Support (中文仿宋 + English Times New Roman)
*Binds both `<a:latin typeface="Times New Roman"/>` and `<a:ea typeface="仿宋"/>` on every text run so mixed Chinese/English slides look uniform in PowerPoint and WPS.*

![Bilingual Chinese English Slide](docs/previews/05_bilingual_zh_en.png)

---

## Design Philosophy

### Three Fundamental Principles

1. **Self-Explained (Deaf Reader = Blind Listener)**
   > A reader silently reading only the slides should gain the **exact same insight** as a listener hearing only the live talk.
   - Use assertion titles that state the takeaway rather than vague labels like *"Results"* or *"Method"*.
   - Never drop an unannotated chart onto a slide — pair every figure with concise bullets pointing out *what to look at* and *what it proves*.

2. **Balanced Detail, Controlled Density & Progressive Disclosure**
   - Every slide delivers **one clear core point** plus **concrete supporting evidence**, while preserving comfortable whitespace.
   - Avoid overcrowded slides: split complex mechanisms across 2–3 sequential slides, or use minimal native `Appear` animations (`add_click_appear`) instead of cramming static callouts.

3. **Audience-First Q&A Mindset**
   - While authoring every slide, ask: *"If I were in the audience looking at this slide right now, what question would immediately come to mind?"*
   - Answer that question directly (metrics, baselines, constraints, or trade-offs) on the same slide or immediately on the next.

---

## Core Visual & Typography Standards

| Dimension | Standard |
| :--- | :--- |
| **Canvas** | 16:9 widescreen (`13.333 × 7.500 in`), pure white `#FFFFFF` |
| **Typography** | English & numbers: **`Times New Roman`**; Chinese: **`仿宋` (`FangSong`)**; Code/CLI only: **`Consolas`** |
| **Color Palette** | Pure Navy `#002060` (titles) · Pure Black `#000000` (body) · Pure Blue `#0033CC` (emphasis) · Pure Red `#C00000` (divider & key warnings) |
| **Reading Flow** | Horizontal split → **Text Left, Figure Right** (`文字在左，图在右`); Vertical split → **Text Top, Figure Bottom** (`文字在上，图片在下`) |
| **Containers** | **Simple bullets directly on white** — no pastel cards, no bottom takeaway banners, no gray cross-divider lines, no photo frames, no crude code-drawn wireframes |
| **Figures** | Reuse real paper/benchmark figures (`图片再用`) at high DPI; preserve full axes/subcaptions; composite RGBA transparent PNGs onto pure white |

For the complete rulebook and anti-pattern catalog, see:
- [`PRINCIPLES_AND_STYLE.md`](skills/sci-simplestyle-slides/references/PRINCIPLES_AND_STYLE.md)
- [`LAYOUT_RECIPES.md`](skills/sci-simplestyle-slides/references/LAYOUT_RECIPES.md)
- [`ANTI_PATTERNS.md`](skills/sci-simplestyle-slides/references/ANTI_PATTERNS.md)
- [`ANIMATION_GUIDE.md`](skills/sci-simplestyle-slides/references/ANIMATION_GUIDE.md)

---

## Standard 4-Step Workflow

When activated, an AI agent follows a disciplined, auditable production loop:

1. **Plan & Slice** — Lock audience, narrative arc, and slice boundaries (5–15 slides per slice) with a lightweight `MEMORY.md` to prevent cross-slide figure duplication.
2. **Draft & Review Per-Slide Markdown** — Specify title, layout recipe, short bullets, figure source, and an explicit **Audience Q&A check** before writing PPTX code.
3. **Build with Unified Toolkit** — Prepare clean figures via `asset_tools.py` and generate `.pptx` via `slide_kit.py` (never ad-hoc per-slide styling).
4. **Mandatory 200-DPI Visual Audit** — Render every slide to 200-DPI PNG via `render_preview.py` and visually inspect every image to catch text collisions, clipped axes, or overcrowded layouts before delivery.

---

## Quick Start & Installation

### Option 1: Install as a Global Skill (Antigravity / Claude Code / Codex)

```bash
git clone https://github.com/yuan-fd/sci-SimpleStyle-slides-skills.git

# For Antigravity (global discovery):
mkdir -p ~/.gemini/config/skills
cp -r sci-SimpleStyle-slides-skills/skills/sci-simplestyle-slides ~/.gemini/config/skills/

# Or per-project workspace (Antigravity / Codex / Claude Code):
mkdir -p <your-project>/.agents/skills
cp -r sci-SimpleStyle-slides-skills/skills/sci-simplestyle-slides <your-project>/.agents/skills/
```

Once installed, simply ask your agent to create, review, or refactor academic/scientific slides using `sci-simplestyle-slides`.

### Option 2: Run the Demo Showcase Locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 1. Build the 5-slide showcase PPTX
python skills/sci-simplestyle-slides/examples/demo_deck.py

# 2. Render 200-DPI PNG previews (no LibreOffice required)
python skills/sci-simplestyle-slides/scripts/render_preview.py \
  skills/sci-simplestyle-slides/examples/out/demo_deck.pptx \
  skills/sci-simplestyle-slides/examples/out/preview
```

---

## Repository Structure

```text
sci-SimpleStyle-slides-skills/
├── README.md
├── LICENSE
├── requirements.txt
├── docs/
│   └── previews/                          # 200-DPI visual showcase PNGs
└── skills/
    └── sci-simplestyle-slides/
        ├── SKILL.md                       # Agent Skill entry point (progressive disclosure)
        ├── references/
        │   ├── PRINCIPLES_AND_STYLE.md    # Three principles, typography, colors, reading flow
        │   ├── LAYOUT_RECIPES.md          # 6 coordinate-tested pure-white slide layouts
        │   ├── ANTI_PATTERNS.md           # Top 10 AI-slop failures & visual audit checklist
        │   └── ANIMATION_GUIDE.md         # Slide-splitting rules & minimal native Appear helper
        ├── scripts/
        │   ├── slide_kit.py               # Reusable 16:9 PPTX builder (EN+ZH fonts, booktabs, animations)
        │   ├── asset_tools.py             # High-DPI PDF cropper, white-composite & serif matplotlib helper
        │   └── render_preview.py          # Cross-platform 200-DPI local PPTX preview renderer
        └── examples/
            └── demo_deck.py               # Self-contained 5-slide visual showcase builder
```

---

## License

Released under the [MIT License](LICENSE).
