# Slide Splitting & Minimal Native Animation Guide

Aligned with **Principle 2**: never overload a single slide with dense mechanisms or multi-stage comparisons. Choose between **splitting slides** (default) and **simple progressive `Appear` animations** (when visual continuity on one diagram matters).

---

## 1. Default First Choice: Split Into Sequential Slides

Splitting is almost always cleaner, safer across PDF/Zoom/projector setups, and easier for offline readers (**Self-Explained**):

- **Overview → Zoom-In**: Slide 1 presents the full architecture or pipeline (`Text Top / Figure Bottom`); Slides 2–3 zoom into individual subsystems or empirical evaluations.
- **Problem → Mechanism → Result**: Give each logical step its own breathing room rather than squeezing all three onto one cluttered page.
- **Rule of Thumb**: If a slide needs more than 5 bullets or explains more than 1 core mechanism, **split it**.

---

## 2. When to Use Simple Animations

Use minimal animations **only** when the audience benefits from seeing elements build sequentially on the **same spatial anchor**:

- Stepping through 3–4 bullets alongside one persistent complex figure (`Click 1 → Point 1`, `Click 2 → Point 2`, ...).
- Revealing a key quantitative takeaway or comparison after presenting the setup.
- Progressive multi-layer figure overlay (e.g., showing Base Figure → Click to reveal Highlight/Overlay PNG at identical coordinates).

### Animation Discipline
- **Allowed effect**: **`Appear`** (instant clean reveal) or very subtle `Fade` (`≤ 0.25 s`).
- **Strictly forbidden**: Bounce, Fly-In, Swivel, Zoom, Wipe-from-corner, sound effects, or multi-step exit/re-entry choreography.
- **Self-Explained Compatibility**: Every animated slide must still look **100% clean, non-overlapping, and readable in its final static state** (so exporting to PDF or reading offline preserves full clarity!). Never stack opaque replacement images that hide earlier critical text unless exporting separate static slides.

---

## 3. Using `add_click_appear(...)` in `scripts/slide_kit.py`

`scripts/slide_kit.py` provides a clean OpenXML helper:

```python
from slide_kit import add_click_appear

# Build shapes normally (all visible in static PDF/preview), then attach on-click Appear order:
add_click_appear(slide, [shape_step1, shape_step2, shape_takeaway])
```

This writes standard PowerPoint `<p:timing>` XML (`presetID="1"`, `presetClass="entr"`, `onClick`) so each listed shape appears cleanly on click in PowerPoint/WPS while rendering cleanly in static PDF/PNG previews.
