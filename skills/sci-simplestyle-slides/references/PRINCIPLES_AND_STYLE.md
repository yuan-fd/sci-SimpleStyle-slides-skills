# Principles & Visual Style Specification

This specification distills real-world academic presentation standards (inspired by IEEE/ACM top-venue tutorials and professor-grade research talks) into concrete, enforceable design rules.

---

## 1. Content & Narrative Principles

### Principle 1: Self-Explained (Deaf Reader = Blind Listener)
- A slide deck must stand completely on its own when read offline without narration.
- **Test**: Cover the speaker notes and read only the slide. Can a researcher understand *the problem, the evidence, and the conclusion* in 15–20 seconds?
- **How to achieve it**:
  - Use assertion/insight titles (`"Structured Queries Cut Token Usage by 6.9%–82.2%"`) instead of vague labels (`"Results"`).
  - Always interpret charts with 2–4 crisp bullets pointing to the key trend, outlier, or trade-off.
  - Include concise academic citations (`Source: Author et al., Venue Year (Fig. X)`) at the bottom-left above the footer — never lawyer-style meta-disclaimers.

### Principle 2: Balanced Detail, Controlled Density & Progressive Pacing
- Every slide needs **both** a sharp core takeaway **and** concrete supporting evidence (numbers, equations, or diagrams) — neither empty slogans nor dense prose walls.
- **Density Guardrails**:
  - Aim for **3–5 bullets per content region**, each **4–12 English words** or **15–25 Chinese characters** (1–2 lines max).
  - Keep generous pure-white breathing room (~30–40% whitespace).
  - If a topic requires >6 bullets or >2 distinct mechanisms, **split it across 2–3 focused slides**.
  - When walking through a multi-step mechanism on a single slide, use **simple native progressive reveals (`Appear`)** rather than cramming static callout boxes.

### Principle 3: Audience-First Q&A Design
- Slides exist to resolve the audience's mental questions in real time, not to mirror the author's internal implementation diary.
- Before finalizing any slide, run the **Audience Q&A Check**:
  1. *What obvious question will a skeptical reviewer/attendee ask while looking at this slide?*
  2. *Did I answer it directly on this slide (with a key metric, constraint, or comparison) or immediately on the next slide?*
  3. *Did I leak internal engineering jargon (local JSON filenames, internal branch names, prep labels) that the audience neither knows nor cares about?* If yes, strip it.

---

## 2. Typography (Strictly Unified)

| Content Type | Required Font | PPTX XML Binding | Typical Size |
| :--- | :--- | :--- | :--- |
| **English / Latin / Numbers** | `Times New Roman` | `<a:latin typeface="Times New Roman"/>` | Title `28 pt` Bold; Subhead `18–20 pt` Bold; Body `15.5–17 pt` |
| **Chinese / CJK** | `仿宋` (`FangSong`) | `<a:ea typeface="仿宋"/>` | Title `28 pt` Bold; Subhead `18–20 pt` Bold; Body `15.5–17 pt` |
| **Code / CLI / Snippets** | `Consolas` | `<a:latin typeface="Consolas"/>` | `12–13.5 pt` on dark `#1E1E1E` block |
| **Citations & Footer** | `Times New Roman` / `仿宋` | Same as body | `10.5–11.5 pt` |

- Never mix sans-serif titles with serif body text, or mix multiple Chinese fonts (`微软雅黑` + `宋体` + `黑体`) on the same deck.
- Always set both `<a:latin>` and `<a:ea>` on every text run so bilingual slides render cleanly in Microsoft PowerPoint and WPS across Windows and macOS.

---

## 3. Restrained Pure-Color Palette

Never use muddy/desaturated slate blues (`#254061`) or washed-out charcoal (`#1A1A1A`) — they look blurry on lecture projectors. Stick strictly to **four pure, high-contrast colors on pure white**:

| Role | Hex | Usage |
| :--- | :--- | :--- |
| **Canvas Background** | `#FFFFFF` | Every slide, every figure background (composite RGBA onto white!) |
| **Title / Primary Navy** | `#002060` | Slide headers, bold lead-in phrases, booktabs top/bottom rules |
| **Body Text** | `#000000` | All standard body bullets and table cells |
| **Highlight / Subheading Blue** | `#0033CC` | Column headings, positive metrics, hyperlinks, active agenda item |
| **Accent / Warning Red** | `#C00000` | Top header horizontal rule (`1.85 pt`), critical bottlenecks, key headline numbers |
| **Footer / Inactive Only** | `#404040` / `#999999` | Tiny footer/citation (`#404040`) and dimmed non-active Agenda items (`#999999`) |

---

## 4. Reading Flow & Layout Discipline

Human eyes scan left-to-right and top-to-bottom. Establish the conceptual anchor **first**, then show the visual proof:

1. **Horizontal Split (Default)**: **Text on the Left, Figure on the Right** (`文字在左，图在右`).
   - Left (`x = 0.50–5.85 in`): subheading + 3–5 concise bullets framing the claim.
   - Right (`x = 6.15–12.88 in`): crisp figure supporting the claim.
2. **Vertical Split (Default for Wide Figures)**: **Text on Top, Figure on Bottom** (`文字在上，图片在下`).
   - Top (`y = 0.96–2.65 in`): 1–2 crisp columns of concise takeaways setting up what to look for.
   - Bottom (`y = 2.80–6.55 in`): wide panoramic workflow, multi-panel plot, or architecture figure.
3. **Zero Weird Boxes — Simple Bullets Only**:
   - Place textboxes and figures directly on white using whitespace for separation.
   - Do **not** wrap bullet lists in boxes, cards, tinted backgrounds, or side stripes.
   - Use clean academic **booktabs three-line tables** (top rule, mid rule, bottom rule; zero vertical lines; zero cell shading) for quantitative comparisons.

---

## 5. Figure Reuse & Visual Hygiene (`图片再用`)

- **Prefer real figures**: Reuse high-resolution diagrams, layouts, and experimental plots from papers, textbooks, or actual runs instead of drawing crude PowerPoint box-and-arrow diagrams.
- **No accidental duplication**: Track used figures across slides. Reusing a figure is welcome when intentionally progressing from an overview to a zoomed-in stage/component — avoid mindlessly pasting the exact same unannotated figure 10 slides apart.
- **Zero cropping defects**: Always preserve full axis labels, tick marks, legends, and `(a)/(b)` subcaptions; trim stray dashed lines or outer slide frames from source captures.
- **Transparent PNG safety**: Always alpha-composite RGBA PNGs onto pure white `(255, 255, 255)` before saving/inserting to avoid pitch-black backgrounds.
