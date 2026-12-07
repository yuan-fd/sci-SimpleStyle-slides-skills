"""Academic figure & asset hygiene helpers (`sci-simplestyle-slides`).

- Alpha-composites RGBA images onto pure white (#FFFFFF) to prevent black backgrounds
- Auto-trims whitespace cleanly without clipping axes/subcaptions
- Crops figures cleanly from PDFs at 300 DPI via PyMuPDF
- Configures matplotlib for clean pure-white serif academic figures
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image

# Pure academic palette for matplotlib figures
MPL_NAVY = "#002060"
MPL_BLUE = "#0033CC"
MPL_RED = "#C00000"
MPL_GRAY = "#7F8C8D"
MPL_SLATE = "#4A6FA5"
MPL_BLACK = "#000000"


def save_white_rgb(img: Image.Image, out_path: str | Path) -> Path:
    """Alpha-composite transparent images onto pure white before saving as RGB PNG."""
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
        rgba = img.convert("RGBA")
        bg = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
        bg.alpha_composite(rgba)
        img = bg.convert("RGB")
    else:
        img = img.convert("RGB")
    img.save(out)
    return out


def trim_white(img: Image.Image, pad: int = 14, thresh: int = 248) -> Image.Image:
    """Trim uniform white borders while preserving clean padding around labels/axes."""
    rgb = img.convert("RGB")
    arr = np.array(rgb)
    mask = (arr < thresh).any(axis=2)
    ys, xs = np.where(mask)
    if len(xs) == 0:
        return rgb
    x0 = max(0, int(xs.min()) - pad)
    y0 = max(0, int(ys.min()) - pad)
    x1 = min(rgb.width, int(xs.max()) + pad + 1)
    y1 = min(rgb.height, int(ys.max()) + pad + 1)
    return rgb.crop((x0, y0, x1, y1))


def crop_pdf_region(
    pdf_path: str | Path,
    page_1idx: int,
    frac_box: tuple[float, float, float, float],
    out_path: str | Path,
    *,
    dpi: int = 300,
    pad: int = 16,
) -> Path:
    """Crop a fractional (x0, y0, x1, y1) box from a PDF page at high DPI onto pure white."""
    import pymupdf

    doc = pymupdf.open(str(pdf_path))
    page = doc[page_1idx - 1]
    r = page.rect
    clip = pymupdf.Rect(
        r.x0 + frac_box[0] * r.width,
        r.y0 + frac_box[1] * r.height,
        r.x0 + frac_box[2] * r.width,
        r.y0 + frac_box[3] * r.height,
    )
    pix = page.get_pixmap(clip=clip, dpi=dpi, alpha=False)
    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    img = trim_white(img, pad=pad)
    return save_white_rgb(img, out_path)


def configure_academic_matplotlib(cjk: bool = False) -> None:
    """Apply clean pure-white academic serif defaults to matplotlib."""
    import matplotlib.pyplot as plt

    plt.rcParams["figure.facecolor"] = "white"
    plt.rcParams["axes.facecolor"] = "white"
    plt.rcParams["axes.edgecolor"] = "#404040"
    plt.rcParams["axes.spines.top"] = False
    plt.rcParams["axes.spines.right"] = False
    plt.rcParams["axes.unicode_minus"] = False
    if cjk:
        plt.rcParams["font.family"] = "sans-serif"
        plt.rcParams["font.serif"] = [
            "FangSong",
            "STFangsong",
            "Noto Serif CJK SC",
            "Times New Roman",
            "DejaVu Serif",
        ]
        plt.rcParams["font.sans-serif"] = [
            "Noto Serif CJK SC",
            "FangSong",
            "Times New Roman",
            "DejaVu Serif",
        ]
    else:
        plt.rcParams["font.family"] = "serif"
        plt.rcParams["font.serif"] = ["Times New Roman", "Liberation Serif", "DejaVu Serif"]
