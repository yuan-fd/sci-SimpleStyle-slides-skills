# Anti-Patterns ("AI-Slop") & Visual Audit Checklist

These real failure modes frequently appear when LLMs generate slides unsupervised. Reject any slide exhibiting them.

---

## Top 10 AI-Slop Anti-Patterns to Eliminate

1. **Pastel Rounded Cards & Weird Boxes**
   - *Symptom*: Wrapping every bullet group in rounded `#EAF2F8` / `#FFF8DC` cards or colored left-stripe callouts.
   - *Fix*: Delete all decorative containers. Use plain borderless bullets directly on `#FFFFFF`.
2. **Meta-Labels & Bottom "Next Question / Audience Q&A" Banners**
   - *Symptom*: Tacking a light-blue framed box onto the bottom of content slides (`"Next Question:"`), or printing literal review-checklist labels like `"Audience Question:"` / `"观众常见疑问："` on slides.
   - *Fix*: Audience Q&A is an **authoring & audit mindset**, not slide text. Present the answer naturally as concrete findings or a plain borderless bold takeaway line directly on white.
3. **Muddy, Washed-Out Colors**
   - *Symptom*: Using grayish blue (`#254061`), washed-out charcoal (`#1A1A1A`), or rainbow multi-color palettes.
   - *Fix*: Use strictly pure `#000000`, `#002060`, `#0033CC`, and `#C00000`.
4. **Artificial Cross / Column Divider Lines & Photo Frames**
   - *Symptom*: Drawing thin gray vertical/horizontal lines slicing a slide into rigid quadrants, or putting gray borders around portraits and figures.
   - *Fix*: Separate columns and visuals using clean whitespace (`0.25–0.45 in` gutters).
5. **Ugly Programmer Wireframe Diagrams**
   - *Symptom*: Hand-drawing 4–6 stark empty rectangles connected by awkward bent elbow lines in Python/PowerPoint when no source figure exists.
   - *Fix*: Reuse a real paper/system figure, plot real quantitative data with serif matplotlib, or present the logic cleanly via crisp unboxed bullets / booktabs table.
6. **Overcrowded Prose Walls**
   - *Symptom*: Three-line paragraph bullets, 8+ bullets per slide, or cramming two distinct mechanisms onto one slide.
   - *Fix*: Cut bullets to 4–12 English words (15–25 Chinese chars). Split dense topics across two slides.
7. **Silent Figures & Unexplained Jargon**
   - *Symptom*: Dropping a complex chart or internal file tree (`request.json`, `publish-m4/`) on white with no explanation of what the audience should conclude.
   - *Fix*: Apply the **Self-Explained** rule — strip internal filenames and state the exact insight next to every chart.
8. **Cropping & Transparency Accidents**
   - *Symptom*: Clipped plot axis labels, missing `(a)/(b)` subcaptions, dangling severed connector arrows at crop edges, or pitch-black backgrounds from RGBA PNGs.
   - *Fix*: Always inspect cropped PNGs at 200 DPI; alpha-composite RGBA onto `(255, 255, 255)` white.
9. **Text–Figure / Text–Arrow Collisions**
   - *Symptom*: Unwrapped long URLs spilling into the adjacent column, or matplotlib annotations colliding with bars/arrows/x-tick labels.
   - *Fix*: Always verify every single rendered 200-DPI PNG visually before delivery.
10. **Lawyer-Style Meta Footnotes & Weird Unicode Symbols**
    - *Symptom*: Writing defensive footnotes like `"Primary-source links in speaker notes. Not measured here."` or sprinkling `▸`, `✦`, `🚀` everywhere.
    - *Fix*: Use concise academic citations (`Source: Author et al., Venue Year`) and plain `•` bullets only.

---

## Pre-Delivery 200-DPI Visual Audit Checklist

Before presenting any `.pptx` to the user, visually inspect every rendered `slide_XX.png` against all 8 gates:

- [ ] **Self-Explained**: Can a reader understand the slide's full takeaway without hearing a spoken explanation?
- [ ] **Reading Flow**: Is text placed **left** (horizontal split) or **top** (vertical split) before the figure?
- [ ] **Density**: Does each slide have comfortable whitespace and concise bullets (no prose walls)?
- [ ] **Audience Q&A**: Are obvious audience questions (baseline, metric definition, constraint, source) answered clearly?
- [ ] **Typography**: Uniform `Times New Roman` (English) + `仿宋` (Chinese), `Consolas` for code only?
- [ ] **Pure Colors & Zero Boxes**: Pure white background, pure 4-color palette, zero weird boxes or gray dividers?
- [ ] **Zero Collisions / Clipping**: No overflowing URLs, no clipped plot axes, no overlapping chart labels, no orphan wrap lines?
- [ ] **Clean Citations & Numbers**: Slide numbers continuous, citations academic and concise, zero unintended timestamps?
