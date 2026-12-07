"""Cross-platform 200-DPI PPTX visual preview renderer (`sci-simplestyle-slides`).

No LibreOffice required. Automatically resolves Times New Roman / NimbusRoman (Latin),
FangSong / Noto Serif CJK SC (Chinese), and Consolas / DejaVuSansMono (code), with
mixed Chinese + English line wrapping for rapid visual auditing.
"""

from __future__ import annotations

import io
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN

DPI = 200  # 2667 x 1500 px for 16:9 slides

LATIN_CANDIDATES = {
    "reg": [
        "/usr/share/fonts/truetype/msttcorefonts/Times_New_Roman.ttf",
        "/usr/share/fonts/urw-base35/NimbusRoman-Regular.otf",
        "/usr/share/fonts/liberation-serif/LiberationSerif-Regular.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
        "/usr/share/fonts/dejavu/DejaVuSerif.ttf",
        "/System/Library/Fonts/Supplemental/Times New Roman.ttf",
        "C:/Windows/Fonts/times.ttf",
    ],
    "bold": [
        "/usr/share/fonts/truetype/msttcorefonts/Times_New_Roman_Bold.ttf",
        "/usr/share/fonts/urw-base35/NimbusRoman-Bold.otf",
        "/usr/share/fonts/liberation-serif/LiberationSerif-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
        "/usr/share/fonts/dejavu/DejaVuSerif-Bold.ttf",
        "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf",
        "C:/Windows/Fonts/timesbd.ttf",
    ],
    "ital": [
        "/usr/share/fonts/truetype/msttcorefonts/Times_New_Roman_Italic.ttf",
        "/usr/share/fonts/urw-base35/NimbusRoman-Italic.otf",
        "/usr/share/fonts/liberation-serif/LiberationSerif-Italic.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
        "/System/Library/Fonts/Supplemental/Times New Roman Italic.ttf",
        "C:/Windows/Fonts/timesi.ttf",
    ],
    "bi": [
        "/usr/share/fonts/truetype/msttcorefonts/Times_New_Roman_Bold_Italic.ttf",
        "/usr/share/fonts/urw-base35/NimbusRoman-BoldItalic.otf",
        "/usr/share/fonts/liberation-serif/LiberationSerif-BoldItalic.ttf",
        "/System/Library/Fonts/Supplemental/Times New Roman Bold Italic.ttf",
        "C:/Windows/Fonts/timesbi.ttf",
    ],
}

CJK_CANDIDATES = {
    "reg": [
        "C:/Windows/Fonts/simfang.ttf",
        "/System/Library/Fonts/Supplemental/Songti.ttc",
        "/usr/share/fonts/google-noto-cjk/NotoSerifCJK-Regular.ttc",
        "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc",
        "/usr/share/fonts/google-noto-cjk/NotoSansCJK-Regular.ttc",
    ],
    "bold": [
        "C:/Windows/Fonts/simfang.ttf",
        "/usr/share/fonts/google-noto-cjk/NotoSerifCJK-Bold.ttc",
        "/usr/share/fonts/google-noto-cjk/NotoSerifCJK-SemiBold.ttc",
        "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc",
        "/usr/share/fonts/google-noto-cjk/NotoSansCJK-Bold.ttc",
    ],
}

MONO_CANDIDATES = {
    "reg": [
        "C:/Windows/Fonts/consola.ttf",
        "/usr/share/fonts/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/System/Library/Fonts/Menlo.ttc",
    ],
    "bold": [
        "C:/Windows/Fonts/consolab.ttf",
        "/usr/share/fonts/dejavu/DejaVuSansMono-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
    ],
}


def _first_existing(paths: list[str]) -> str | None:
    for p in paths:
        if Path(p).exists():
            return p
    return None


def _is_cjk_char(ch: str) -> bool:
    code = ord(ch)
    return (
        0x4E00 <= code <= 0x9FFF
        or 0x3400 <= code <= 0x4DBF
        or 0x3000 <= code <= 0x303F
        or 0xFF00 <= code <= 0xFFEF
        or 0x2018 <= code <= 0x2027
    )


def _has_cjk(text: str) -> bool:
    return any(_is_cjk_char(c) for c in text)


_FONT_CACHE: dict[tuple, ImageFont.FreeTypeFont] = {}


def get_font(pt: float, *, bold: bool = False, italic: bool = False, font_name: str = "Times New Roman", cjk: bool = False):
    px = max(8, int(round(pt * DPI / 72.0)))
    is_mono = bool(font_name and any(k in font_name.lower() for k in ("consolas", "courier", "mono")))
    key = (px, bold, italic, is_mono, cjk)
    if key in _FONT_CACHE:
        return _FONT_CACHE[key]

    path = None
    if is_mono:
        path = _first_existing(MONO_CANDIDATES["bold" if bold else "reg"]) or _first_existing(MONO_CANDIDATES["reg"])
    elif cjk:
        path = _first_existing(CJK_CANDIDATES["bold" if bold else "reg"]) or _first_existing(CJK_CANDIDATES["reg"])
    else:
        style = "bi" if (bold and italic) else ("bold" if bold else ("ital" if italic else "reg"))
        path = _first_existing(LATIN_CANDIDATES[style]) or _first_existing(LATIN_CANDIDATES["reg"])

    fnt = ImageFont.truetype(path, px) if path else ImageFont.load_default()
    _FONT_CACHE[key] = fnt
    return fnt


def to_px(emu: int) -> int:
    return int(round(emu / 914400.0 * DPI))


def rgb_tuple(color_obj, default=(0, 0, 0)):
    try:
        if color_obj and color_obj.type == 1 and color_obj.rgb is not None:
            r = color_obj.rgb
            return (r[0], r[1], r[2])
    except Exception:
        pass
    return default


def _text_w(draw: ImageDraw.ImageDraw, s: str, font) -> int:
    if not s:
        return 0
    bb = draw.textbbox((0, 0), s, font=font)
    return bb[2] - bb[0]


def _tokenize_mixed(text: str) -> list[tuple[str, bool]]:
    """Split text into wrappable tokens: individual CJK chars (cjk=True) and Latin words (cjk=False)."""
    out: list[tuple[str, bool]] = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == "\n":
            out.append(("\n", False))
            i += 1
        elif _is_cjk_char(ch):
            out.append((ch, True))
            i += 1
        else:
            j = i
            while j < n and text[j] != "\n" and not _is_cjk_char(text[j]):
                if text[j] == " ":
                    j += 1
                    break
                j += 1
            out.append((text[i:j], False))
            i = j
    return out


def render_pptx(pptx_path: Path, out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    prs = Presentation(str(pptx_path))
    W = to_px(prs.slide_width)
    H = to_px(prs.slide_height)

    outputs: list[Path] = []
    for idx, slide in enumerate(prs.slides, 1):
        im = Image.new("RGB", (W, H), (255, 255, 255))
        draw = ImageDraw.Draw(im)

        for sh in slide.shapes:
            x0, y0 = to_px(sh.left), to_px(sh.top)
            w, h = to_px(sh.width), to_px(sh.height)
            x1, y1 = x0 + w, y0 + h

            if sh.shape_type == MSO_SHAPE_TYPE.PICTURE:
                pic = Image.open(io.BytesIO(sh.image.blob)).convert("RGBA")
                pic = pic.resize((max(1, w), max(1, h)), Image.Resampling.LANCZOS)
                im.paste(pic, (x0, y0), pic)
                continue

            if sh.shape_type == MSO_SHAPE_TYPE.LINE:
                col = rgb_tuple(sh.line.color, (192, 0, 0))
                lw = max(1, int(round((sh.line.width or 12700) / 12700.0 * DPI / 72.0)))
                draw.line([(x0, y0), (x1, y1)], fill=col, width=lw)
                continue

            if sh.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE:
                fill_col = None
                try:
                    if sh.fill.type == 1:
                        fill_col = rgb_tuple(sh.fill.fore_color, None)
                except Exception:
                    pass
                line_col = None
                lw = 1
                try:
                    if sh.line.fill.type == 1:
                        line_col = rgb_tuple(sh.line.color, None)
                        lw = max(1, int(round((sh.line.width or 12700) / 12700.0 * DPI / 72.0)))
                except Exception:
                    pass
                draw.rectangle([x0, y0, x1, y1], fill=fill_col, outline=line_col, width=lw)

            if sh.has_text_frame:
                tf = sh.text_frame
                ml = to_px(tf.margin_left or 0)
                mr = to_px(tf.margin_right or 0)
                mt = to_px(tf.margin_top or 0)
                avail_w = max(20, w - ml - mr)

                lines = []
                for p in tf.paragraphs:
                    if not p.runs:
                        continue
                    sb = p.space_before.pt if p.space_before else 0.0
                    if sb > 0 and lines:
                        lines.append(("__GAP__", None, 0, sb))

                    pPr = p._p.find("{http://schemas.openxmlformats.org/drawingml/2006/main}pPr")
                    indent_px = 0
                    bullet_prefix = None
                    if pPr is not None:
                        bu = pPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}buChar")
                        if bu is not None:
                            bullet_prefix = bu.get("char", "•") + " "
                            marL = int(pPr.get("marL", str(int(0.24 * 914400))))
                            indent_px = max(int(0.18 * DPI), to_px(marL))

                    tokens = []
                    if bullet_prefix:
                        r0 = p.runs[0]
                        pt0 = r0.font.size.pt if r0.font.size else 16.5
                        f0 = get_font(pt0, bold=True, font_name=r0.font.name or "Times New Roman", cjk=False)
                        tokens.append((bullet_prefix, f0, rgb_tuple(r0.font.color), pt0, False))

                    for r in p.runs:
                        pt = r.font.size.pt if r.font.size else 16.5
                        fname = r.font.name or "Times New Roman"
                        col = rgb_tuple(r.font.color)
                        ul = bool(r.font.underline)
                        for tok_str, is_cjk in _tokenize_mixed(r.text):
                            if tok_str == "\n":
                                tokens.append(("\n", None, col, pt, ul))
                            else:
                                fnt = get_font(pt, bold=bool(r.font.bold), italic=bool(r.font.italic), font_name=fname, cjk=is_cjk)
                                tokens.append((tok_str, fnt, col, pt, ul))

                    cur_segs = []
                    cur_w = 0
                    max_pt = 12.0
                    first_line_of_p = True
                    first_indent = max(0, indent_px - int(0.18 * DPI)) if bullet_prefix else 0
                    for tok, fnt, col, pt, ul in tokens:
                        if tok == "\n":
                            lines.append((cur_segs, p.alignment, first_indent if first_line_of_p else indent_px, max_pt))
                            cur_segs = []
                            cur_w = 0
                            max_pt = pt
                            first_line_of_p = False
                            continue
                        tw = _text_w(draw, tok, fnt)
                        line_limit = avail_w - (first_indent if first_line_of_p else indent_px)
                        if cur_segs and cur_w + tw > line_limit:
                            lines.append((cur_segs, p.alignment, first_indent if first_line_of_p else indent_px, max_pt))
                            t_clean = tok.lstrip() if not _has_cjk(tok) else tok
                            cur_segs = [(t_clean, fnt, col, ul)]
                            cur_w = _text_w(draw, t_clean, fnt)
                            max_pt = pt
                            first_line_of_p = False
                        else:
                            cur_segs.append((tok, fnt, col, ul))
                            cur_w += tw
                            max_pt = max(max_pt, pt)
                    if cur_segs:
                        lines.append((cur_segs, p.alignment, first_indent if first_line_of_p else indent_px, max_pt))
                    gap_pt = p.space_after.pt if p.space_after else 3.0
                    lines.append(("__GAP__", None, 0, gap_pt))

                total_h = sum(
                    int(item[3] * DPI / 72.0) if item[0] == "__GAP__" else int(item[3] * 1.28 * DPI / 72.0)
                    for item in lines
                )
                cur_y = y0 + mt
                if tf.vertical_anchor == MSO_ANCHOR.MIDDLE:
                    cur_y = y0 + max(mt, (h - total_h) // 2)
                elif tf.vertical_anchor == MSO_ANCHOR.BOTTOM:
                    cur_y = y0 + max(mt, h - total_h - mt)

                for item in lines:
                    if item[0] == "__GAP__":
                        cur_y += int(item[3] * DPI / 72.0)
                        continue
                    segs, align, ind_px, max_pt = item
                    line_w = sum(_text_w(draw, s, f) for s, f, _, _ in segs)
                    if align == PP_ALIGN.CENTER:
                        tx = x0 + ml + max(0, (avail_w - line_w) // 2)
                    elif align == PP_ALIGN.RIGHT:
                        tx = x1 - mr - line_w
                    else:
                        tx = x0 + ml + ind_px
                    baseline_y = cur_y + int(max_pt * 0.96 * DPI / 72.0)
                    for s, f, c, ul in segs:
                        draw.text((tx, baseline_y), s, font=f, fill=c, anchor="ls")
                        sw = _text_w(draw, s, f)
                        if ul and s.strip():
                            uy = baseline_y + max(2, int(max_pt * 0.10 * DPI / 72.0))
                            draw.line([(tx, uy), (tx + sw, uy)], fill=c, width=1)
                        tx += sw
                    cur_y += int(max_pt * 1.28 * DPI / 72.0)

        out_png = out_dir / f"slide_{idx:02d}.png"
        im.save(out_png)
        outputs.append(out_png)
    return outputs


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python render_preview.py <input.pptx> <output_dir>")
        sys.exit(1)
    outs = render_pptx(Path(sys.argv[1]), Path(sys.argv[2]))
    for o in outs:
        print("Rendered:", o)
