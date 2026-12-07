"""Reusable 16:9 Academic Minimalist PPTX Builder Kit (`sci-simplestyle-slides`).

Enforces:
- 16:9 widescreen (13.333 x 7.500 in), pure white (#FFFFFF) canvas
- Unified dual-script typography: Times New Roman (Latin) + 仿宋 / FangSong (Chinese), Consolas (code only)
- Restrained pure colors: #002060 (navy), #000000 (black), #0033CC (vivid blue), #C00000 (deep red)
- Simple unboxed bullets, clean academic booktabs tables, aspect-ratio-safe image placement
- Optional minimal PowerPoint native on-click Appear animations
"""

from __future__ import annotations

from pathlib import Path
from typing import Sequence

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

# Canvas dimensions (16:9 widescreen)
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.500)

# Unified Fonts
FONT_LATIN = "Times New Roman"
FONT_CJK = "仿宋"
FONT_CODE = "Consolas"

# Restrained Pure-Color Palette (NO muddy slate/charcoal!)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BLACK = RGBColor(0x00, 0x00, 0x00)
DARK_BLUE = RGBColor(0x00, 0x20, 0x60)      # Pure Deep Navy (titles, lead-ins, table rules)
BRIGHT_BLUE = RGBColor(0x00, 0x33, 0xCC)    # Pure Vivid Blue (subheadings, highlights, links)
ACCENT_RED = RGBColor(0xC0, 0x00, 0x00)     # Pure Deep Red (header divider, warnings, key metrics)
MUTED_GRAY = RGBColor(0x40, 0x40, 0x40)     # Crisp dark gray (tiny footer & citations only)
DIM_GRAY = RGBColor(0x99, 0x99, 0x99)       # Inactive items on recurring Agenda slides only

# Functional code block colors (the ONLY dark fill permitted)
CODE_BG = RGBColor(0x1E, 0x1E, 0x1E)
CODE_TEXT = RGBColor(0xEA, 0xEA, 0xEA)
CODE_COMMENT = RGBColor(0x9C, 0xDC, 0xFE)


def new_presentation() -> Presentation:
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    return prs


def add_blank_slide(prs: Presentation):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = WHITE
    return slide


def add_hline(
    slide,
    x: float,
    y: float,
    w: float,
    color: RGBColor = ACCENT_RED,
    width_pt: float = 1.85,
):
    line = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT,
        Inches(x),
        Inches(y),
        Inches(x + w),
        Inches(y),
    )
    line.line.color.rgb = color
    line.line.width = Pt(width_pt)
    return line


def _set_run_fonts(run, latin_font: str = FONT_LATIN, ea_font: str = FONT_CJK):
    """Explicitly bind both <a:latin> and <a:ea> so PowerPoint/WPS render EN + ZH uniformly."""
    run.font.name = latin_font
    rPr = run._r.get_or_add_rPr()
    for tag, typeface in (("a:latin", latin_font), ("a:ea", ea_font), ("a:cs", latin_font)):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set("typeface", typeface)


def add_textbox(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    *,
    margin: float = 0.04,
    v_anchor: MSO_ANCHOR = MSO_ANCHOR.TOP,
):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(margin)
    tf.margin_right = Inches(margin)
    tf.margin_top = Inches(margin)
    tf.margin_bottom = Inches(margin)
    tf.vertical_anchor = v_anchor
    return tb


def _set_bullet_char(paragraph, char: str = "•", indent_in: float = 0.24):
    pPr = paragraph._p.get_or_add_pPr()
    pPr.set("marL", str(int(Inches(indent_in))))
    pPr.set("indent", str(-int(Inches(0.18))))
    for tag in ("a:buNone", "a:buChar", "a:buAutoNum"):
        for child in pPr.findall(qn(tag)):
            pPr.remove(child)
    buChar = etree.SubElement(pPr, qn("a:buChar"))
    buChar.set("char", char)


def add_rich_paragraph(
    tf,
    runs: Sequence[tuple[str, dict]],
    *,
    first: bool = False,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    space_before: float = 0.0,
    space_after: float = 4.0,
    line_spacing: float | None = None,
    bullet: str | None = None,
    indent_in: float = 0.26,
):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.alignment = align
    p.space_before = Pt(space_before)
    p.space_after = Pt(space_after)
    if line_spacing is not None:
        p.line_spacing = line_spacing
    if bullet is not None:
        _set_bullet_char(p, char=bullet, indent_in=indent_in)
    for text, style in runs:
        r = p.add_run()
        r.text = text
        latin = style.get("font", FONT_LATIN)
        ea = style.get("ea_font", FONT_CODE if latin == FONT_CODE else FONT_CJK)
        _set_run_fonts(r, latin_font=latin, ea_font=ea)
        r.font.size = Pt(style.get("size", 16.5))
        r.font.bold = style.get("bold", False)
        r.font.italic = style.get("italic", False)
        r.font.underline = style.get("underline", False)
        r.font.color.rgb = style.get("color", BLACK)
        if "url" in style:
            r.hyperlink.address = style["url"]
    return p


def add_header(slide, title: str, font_size: float = 28.0):
    tb = add_textbox(slide, 0.45, 0.14, 12.43, 0.58, margin=0.02, v_anchor=MSO_ANCHOR.BOTTOM)
    add_rich_paragraph(
        tb.text_frame,
        [(title, {"size": font_size, "bold": True, "color": DARK_BLUE})],
        first=True,
        align=PP_ALIGN.LEFT,
        space_after=0,
    )
    add_hline(slide, 0.45, 0.78, 12.43, color=ACCENT_RED, width_pt=1.85)
    return tb


def add_footer(slide, slide_num: int, footer_text: str = ""):
    if footer_text:
        tb_l = add_textbox(slide, 0.45, 7.06, 11.4, 0.32, margin=0.0)
        add_rich_paragraph(
            tb_l.text_frame,
            [(footer_text, {"size": 10.5, "color": MUTED_GRAY})],
            first=True,
            align=PP_ALIGN.LEFT,
            space_after=0,
        )
    tb_n = add_textbox(slide, 12.10, 7.05, 0.78, 0.32, margin=0.0)
    add_rich_paragraph(
        tb_n.text_frame,
        [(str(slide_num), {"size": 11.5, "bold": True, "color": DARK_BLUE})],
        first=True,
        align=PP_ALIGN.RIGHT,
        space_after=0,
    )


def add_citation(slide, text: str, y: float = 6.72):
    tb = add_textbox(slide, 0.45, y, 12.43, 0.28, margin=0.01)
    add_rich_paragraph(
        tb.text_frame,
        [(text, {"size": 11.5, "italic": True, "color": MUTED_GRAY})],
        first=True,
        space_after=0,
    )
    return tb


def add_bullets_col(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    heading: str | None,
    items: Sequence[Sequence[tuple[str, dict]]],
    *,
    heading_color: RGBColor = BRIGHT_BLUE,
    heading_size: float = 19.0,
    bullet_space: float = 10.0,
    line_spacing: float = 1.18,
    takeaway: Sequence[tuple[str, dict]] | None = None,
):
    """Place a plain borderless heading + simple bullet list directly on white."""
    tb = add_textbox(slide, x, y, w, h, margin=0.04)
    tf = tb.text_frame
    first = True
    if heading:
        add_rich_paragraph(
            tf,
            [(heading, {"size": heading_size, "bold": True, "color": heading_color})],
            first=True,
            space_after=10,
        )
        first = False
    for runs in items:
        add_rich_paragraph(
            tf,
            runs,
            first=first,
            space_after=bullet_space,
            line_spacing=line_spacing,
            bullet="•",
            indent_in=0.26,
        )
        first = False
    if takeaway:
        add_rich_paragraph(
            tf,
            takeaway,
            space_before=12,
            space_after=0,
            line_spacing=1.18,
        )
    return tb


def add_code_block(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    lines: Sequence[tuple[str, RGBColor]],
    *,
    font_size: float = 12.5,
):
    """Minimal dark monospace code block (reserved exclusively for code / CLI snippets)."""
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = CODE_BG
    shp.line.fill.background()
    shp.shadow.inherit = False

    tb = add_textbox(slide, x + 0.16, y + 0.08, w - 0.30, h - 0.16, margin=0.02, v_anchor=MSO_ANCHOR.MIDDLE)
    for i, (line, col) in enumerate(lines):
        add_rich_paragraph(
            tb.text_frame,
            [(line, {"font": FONT_CODE, "ea_font": FONT_CODE, "size": font_size, "color": col})],
            first=(i == 0),
            space_after=4,
        )
    return shp, tb


def add_booktabs_table(
    slide,
    x: float,
    y: float,
    col_widths: Sequence[float],
    headers: Sequence[str],
    rows: Sequence[Sequence[tuple[str, dict]]],
    *,
    row_h: float = 0.46,
    header_h: float = 0.44,
    bold_last_row: bool = False,
):
    """Pure-white academic three-line (booktabs) table — ZERO vertical lines, ZERO shading."""
    total_w = sum(col_widths)
    add_hline(slide, x, y, total_w, color=DARK_BLUE, width_pt=1.5)
    cx = x
    for hdr, cw in zip(headers, col_widths):
        tb = add_textbox(slide, cx + 0.04, y + 0.04, cw - 0.08, header_h - 0.06, margin=0.02, v_anchor=MSO_ANCHOR.MIDDLE)
        add_rich_paragraph(tb.text_frame, [(hdr, {"size": 15.5, "bold": True, "color": BRIGHT_BLUE})], first=True, space_after=0)
        cx += cw
    mid_y = y + header_h
    add_hline(slide, x, mid_y, total_w, color=BLACK, width_pt=1.0)

    ry = mid_y + 0.04
    for ridx, row in enumerate(rows):
        is_last = bold_last_row and ridx == len(rows) - 1
        if is_last:
            add_hline(slide, x, ry - 0.02, total_w, color=MUTED_GRAY, width_pt=0.8)
            ry += 0.04
        cx = x
        for (txt, style), cw in zip(row, col_widths):
            tb = add_textbox(slide, cx + 0.04, ry, cw - 0.08, row_h, margin=0.02, v_anchor=MSO_ANCHOR.MIDDLE)
            st = {"size": 15.0, "color": BLACK}
            if is_last:
                st["bold"] = True
                st["color"] = DARK_BLUE
            st.update(style)
            add_rich_paragraph(tb.text_frame, [(txt, st)], first=True, space_after=0, line_spacing=1.08)
            cx += cw
        ry += row_h

    add_hline(slide, x, ry + 0.04, total_w, color=DARK_BLUE, width_pt=1.5)
    return ry + 0.04


def add_picture_fit(
    slide,
    img_path: str | Path,
    x: float,
    y: float,
    max_w: float,
    max_h: float,
    *,
    align_h: str = "center",
    align_v: str = "middle",
):
    """Insert an image preserving exact aspect ratio inside (x, y, max_w, max_h)."""
    from PIL import Image

    p = Path(img_path)
    with Image.open(p) as im:
        iw, ih = im.size
    aspect = iw / ih
    if max_w / max_h > aspect:
        h = max_h
        w = h * aspect
    else:
        w = max_w
        h = w / aspect

    if align_h == "center":
        px = x + (max_w - w) / 2.0
    elif align_h == "right":
        px = x + (max_w - w)
    else:
        px = x

    if align_v == "middle":
        py = y + (max_h - h) / 2.0
    elif align_v == "bottom":
        py = y + (max_h - h)
    else:
        py = y

    return slide.shapes.add_picture(str(p), Inches(px), Inches(py), width=Inches(w), height=Inches(h))


def add_section_slide(
    prs: Presentation,
    slide_num: int,
    title: str,
    subtitle: str | None = None,
    footer_text: str = "",
):
    """Clean pure-white section divider with top red rule."""
    slide = add_blank_slide(prs)
    add_hline(slide, 0.45, 0.78, 12.43, color=ACCENT_RED, width_pt=1.85)
    tb = add_textbox(slide, 0.90, 2.75, 11.50, 2.20, margin=0.05)
    add_rich_paragraph(
        tb.text_frame,
        [(title, {"size": 36, "bold": True, "color": DARK_BLUE})],
        first=True,
        space_after=12,
    )
    if subtitle:
        add_rich_paragraph(
            tb.text_frame,
            [(subtitle, {"size": 21, "color": MUTED_GRAY})],
            space_after=0,
        )
    add_footer(slide, slide_num, footer_text=footer_text)
    return slide


def make_qr_png(url: str, out_path: str | Path) -> Path:
    import qrcode

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=12,
        border=2,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(out)
    return out


def add_click_appear(slide, shapes: Sequence) -> None:
    """Attach simple PowerPoint native on-click Appear animations to shapes in order.

    Static PDF/PNG exports still display all shapes cleanly (Self-Explained compatible).
    """
    if not shapes:
        return

    P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"

    def p_el(tag: str, attrib: dict | None = None):
        return etree.Element(f"{{{P_NS}}}{tag}", attrib or {})

    # Remove existing timing block if present
    for old in slide._element.findall(f"{{{P_NS}}}timing"):
        slide._element.remove(old)

    timing = p_el("timing")
    tnLst = etree.SubElement(timing, f"{{{P_NS}}}tnLst")
    par_root = etree.SubElement(tnLst, f"{{{P_NS}}}par")
    cTn_root = etree.SubElement(par_root, f"{{{P_NS}}}cTn", {"id": "1", "dur": "indefinite", "restart": "never", "nodeType": "tmRoot"})
    child_root = etree.SubElement(cTn_root, f"{{{P_NS}}}childTnLst")

    seq = etree.SubElement(child_root, f"{{{P_NS}}}seq", {"concurrent": "1", "nextAc": "seek"})
    cTn_seq = etree.SubElement(seq, f"{{{P_NS}}}cTn", {"id": "2", "dur": "indefinite", "nodeType": "mainSeq"})
    child_seq = etree.SubElement(cTn_seq, f"{{{P_NS}}}childTnLst")

    nid = 3
    for shp in shapes:
        spid = str(shp.shape_id)
        par_click = etree.SubElement(child_seq, f"{{{P_NS}}}par")
        cTn_click = etree.SubElement(par_click, f"{{{P_NS}}}cTn", {"id": str(nid), "fill": "hold"})
        nid += 1
        st_click = etree.SubElement(cTn_click, f"{{{P_NS}}}stCondLst")
        etree.SubElement(st_click, f"{{{P_NS}}}cond", {"delay": "indefinite"})
        child_click = etree.SubElement(cTn_click, f"{{{P_NS}}}childTnLst")

        par_step = etree.SubElement(child_click, f"{{{P_NS}}}par")
        cTn_step = etree.SubElement(par_step, f"{{{P_NS}}}cTn", {"id": str(nid), "fill": "hold"})
        nid += 1
        st_step = etree.SubElement(cTn_step, f"{{{P_NS}}}stCondLst")
        etree.SubElement(st_step, f"{{{P_NS}}}cond", {"delay": "0"})
        child_step = etree.SubElement(cTn_step, f"{{{P_NS}}}childTnLst")

        par_eff = etree.SubElement(child_step, f"{{{P_NS}}}par")
        cTn_eff = etree.SubElement(
            par_eff,
            f"{{{P_NS}}}cTn",
            {
                "id": str(nid),
                "presetID": "1",
                "presetClass": "entr",
                "presetSubtype": "0",
                "fill": "hold",
                "nodeType": "clickEffect",
            },
        )
        nid += 1
        st_eff = etree.SubElement(cTn_eff, f"{{{P_NS}}}stCondLst")
        etree.SubElement(st_eff, f"{{{P_NS}}}cond", {"delay": "0"})
        child_eff = etree.SubElement(cTn_eff, f"{{{P_NS}}}childTnLst")

        set_el = etree.SubElement(child_eff, f"{{{P_NS}}}set")
        cBhvr = etree.SubElement(set_el, f"{{{P_NS}}}cBhvr")
        cTn_set = etree.SubElement(cBhvr, f"{{{P_NS}}}cTn", {"id": str(nid), "dur": "1", "fill": "hold"})
        nid += 1
        st_set = etree.SubElement(cTn_set, f"{{{P_NS}}}stCondLst")
        etree.SubElement(st_set, f"{{{P_NS}}}cond", {"delay": "0"})
        tgtEl = etree.SubElement(cBhvr, f"{{{P_NS}}}tgtEl")
        etree.SubElement(tgtEl, f"{{{P_NS}}}spTgt", {"spid": spid})
        attrLst = etree.SubElement(cBhvr, f"{{{P_NS}}}attrNameLst")
        attr = etree.SubElement(attrLst, f"{{{P_NS}}}attrName")
        attr.text = "style.visibility"
        to_el = etree.SubElement(set_el, f"{{{P_NS}}}to")
        etree.SubElement(to_el, f"{{{P_NS}}}strVal", {"val": "visible"})

    prevLst = etree.SubElement(seq, f"{{{P_NS}}}prevCondLst")
    c_prev = etree.SubElement(prevLst, f"{{{P_NS}}}cond", {"evt": "onPrev", "delay": "0"})
    t_prev = etree.SubElement(c_prev, f"{{{P_NS}}}tgtEl")
    etree.SubElement(t_prev, f"{{{P_NS}}}sldTgt")

    nextLst = etree.SubElement(seq, f"{{{P_NS}}}nextCondLst")
    c_next = etree.SubElement(nextLst, f"{{{P_NS}}}cond", {"evt": "onNext", "delay": "0"})
    t_next = etree.SubElement(c_next, f"{{{P_NS}}}tgtEl")
    etree.SubElement(t_next, f"{{{P_NS}}}sldTgt")

    slide._element.append(timing)
