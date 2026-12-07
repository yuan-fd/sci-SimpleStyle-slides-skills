# Layout Recipes (16:9 Pure-White Academic Slides)

Canvas: `13.333 × 7.500 in` (`SLIDE_W × SLIDE_H`).
Standard Header: Title at `y = 0.14–0.72 in`, red divider rule (`#C00000`, `1.85 pt`) at `y = 0.78 in`, `x = 0.45–12.88 in`.
Standard Citation: `y = 6.72 in` (`11.5 pt` italic `#404040`).
Standard Footer: `y = 7.06 in` (left talk title `10.5 pt`, right slide number `11.5 pt` bold `#002060`).

---

## Recipe A — Cover Slide
- Pure white background, zero clutter/logos unless requested.
- Centered title (`34–38 pt` Bold `#002060`) + optional subtitle (`24–28 pt` Bold `#002060`) at `y = 1.85–3.45 in`.
- Full-width crisp red divider (`#C00000`, `2.5 pt`) at `y = 3.70 in`.
- Below divider (`y = 4.10–6.40 in`): presenter name (`26–28 pt` Bold `#000000`), affiliation (`20 pt`), email (`#0033CC`), venue/date (`17 pt` italic `#000000`). Optional scannable QR code on the left (`2.1 × 2.1 in`).

## Recipe B — Text Left, Figure Right (Default Horizontal Split)
*Best for standard tall/square figures, plots, architecture diagrams, and experimental heatmaps.*
- **Left Text Column**: `x = 0.50 in`, `y = 1.05 in`, `w = 5.35 in`, `h = 5.45 in`.
  - Pure blue subheading (`19 pt` Bold `#0033CC`) + 3–5 concise bullets (`16–16.5 pt` `#000000`, bold `#002060` lead-ins).
- **Right Figure Zone**: `x = 6.10 in`, `y = 1.02 in`, `max_w = 6.78 in`, `max_h = 5.48 in` via `add_picture_fit(...)`.
- Whitespace gutter (`0.25 in`) separates text and figure — **NO vertical divider line**.

## Recipe C — Text Top, Figure Bottom (Default Vertical Split)
*Best for wide panoramic figures (aspect ratio ≥ 2.2:1): multi-panel plots, end-to-end pipelines, multi-model bar charts.*
- **Top Text Band**: `y = 0.96–2.68 in` (either 1 full-width concise bullet block or 2 balanced side-by-side columns: Left `x = 0.50, w = 5.95`, Right `x = 6.85, w = 6.00`, each with 2 crisp bullets `15.5–16 pt`).
- **Bottom Figure Zone**: `x = 0.45 in`, `y = 2.80 in`, `max_w = 12.43 in`, `max_h = 3.78 in` via `add_picture_fit(...)`.
- Readers absorb the core claim first at the top, then drop their eyes straight onto the wide visual evidence below.

## Recipe D — Academic Booktabs Table + Single-Line Takeaway
*Best for multi-method comparisons, benchmark matrices, or structured trade-off tables.*
- Optional 1-line subtitle (`16.5 pt` Bold `#0033CC`) at `y = 0.96 in`.
- **Booktabs Table**: `x = 0.55 in`, `y = 1.42 in`, total width `12.23 in`:
  - Top rule (`1.5 pt` `#002060`), header row (`15.5 pt` Bold `#0033CC`), mid rule (`1.0 pt` `#000000`), data rows (`14.5–15 pt` `#000000`, key numbers in bold `#C00000` or `#0033CC`), optional summary separator (`0.8 pt`), bottom rule (`1.5 pt` `#002060`).
  - **ZERO vertical borders, ZERO zebra/pastel cell fills.**
- **Bottom Takeaway**: Plain borderless bold sentence (`17.5–18 pt`) directly on white at `y = 5.85–6.45 in`.

## Recipe E — Clean Two-Column Synthesis (No Boxes, No Divider Lines)
*Best for contrasting two paradigms (e.g., Baseline vs. Proposed, Problem vs. Solution, Execution vs. Verification).*
- Left Column: `x = 0.55 in`, `y = 1.05 in`, `w = 5.85 in`, `h = 4.60 in` (Pure blue heading `#0033CC`, 3–4 bullets).
- Right Column: `x = 6.85 in`, `y = 1.05 in`, `w = 5.95 in`, `h = 4.60 in` (Pure blue or red heading, 3–4 bullets).
- Optional bottom unboxed principle/takeaway line at `y = 5.85 in`.

## Recipe F — Recurring Agenda & Section Divider
- **Agenda Slide**: Two clean columns directly on white (no vertical line). Highlight active section in `#0033CC` Bold; keep active sub-bullets `#000000`; dim inactive items to `#999999`. Avoid hardcoded minute timestamps unless explicitly requested.
- **Section Divider**: Clean red top rule at `y = 0.78 in`, section title (`36 pt` Bold `#002060`) at `y = 2.80 in`, optional crisp subtitle (`21 pt` `#404040`), footer.
