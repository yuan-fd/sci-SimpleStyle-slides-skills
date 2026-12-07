"""Minimal 5-slide showcase builder demonstrating `sci-simplestyle-slides`.

Generates clean, sanitized scientific figures and builds a 5-slide 16:9 PPTX covering:
  1. Pure-white Academic Cover
  2. Text Left, Figure Right (default horizontal flow + optional native Appear animation)
  3. Text Top, Figure Bottom (default vertical flow for wide multi-panel figures)
  4. Academic Booktabs Three-Line Table
  5. Chinese + English Bilingual Slide (仿宋 + Times New Roman)
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN

from asset_tools import (
    MPL_BLUE,
    MPL_GRAY,
    MPL_NAVY,
    MPL_RED,
    MPL_SLATE,
    configure_academic_matplotlib,
)
from slide_kit import (
    ACCENT_RED,
    BLACK,
    BRIGHT_BLUE,
    DARK_BLUE,
    add_blank_slide,
    add_booktabs_table,
    add_bullets_col,
    add_citation,
    add_click_appear,
    add_footer,
    add_header,
    add_hline,
    add_picture_fit,
    add_rich_paragraph,
    add_textbox,
    new_presentation,
)

OUT_DIR = Path(__file__).resolve().parent / "out"
ASSETS_DIR = OUT_DIR / "assets"
FOOTER_EN = "Sci-SimpleStyle Slides — Minimalist Scientific Presentation Example"
FOOTER_ZH = "Sci-SimpleStyle Slides · 学术极简风格中英双语示例"


def make_demo_figures() -> dict[str, Path]:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    paths: dict[str, Path] = {}

    # Figure 1: Runtime & Speedup Scaling (for Slide 2 — Text Left, Figure Right)
    configure_academic_matplotlib(cjk=False)
    fig, ax = plt.subplots(figsize=(6.3, 4.3), dpi=300)
    sizes = np.array([10, 50, 200, 1000, 5000])
    t_base = np.array([0.8, 4.9, 26.5, 188.0, 1420.0])
    t_heur = np.array([0.7, 3.6, 16.2, 94.0, 610.0])
    t_ours = np.array([0.6, 2.2, 7.4, 31.5, 148.0])

    ax.plot(sizes, t_base, marker="o", lw=2.0, color=MPL_GRAY, linestyle="--", label="Conventional Solver")
    ax.plot(sizes, t_heur, marker="s", lw=2.0, color=MPL_BLUE, label="Surrogate-Guided Search")
    ax.plot(sizes, t_ours, marker="^", lw=2.4, color=MPL_RED, label="Adaptive Coupling (Ours)")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Problem Scale (thousands of variables)", fontsize=11.5, fontweight="bold", color=MPL_NAVY)
    ax.set_ylabel("Wall-Clock Runtime (s)", fontsize=11.5, fontweight="bold", color=MPL_NAVY)
    ax.set_title("Runtime Scaling Across Problem Sizes", fontsize=12.5, fontweight="bold", color=MPL_NAVY, pad=10)
    ax.annotate(
        "9.6× speedup\nat 5M vars",
        xy=(5000, 148.0),
        xytext=(1200, 4.5),
        fontsize=10.5,
        fontweight="bold",
        color=MPL_RED,
        arrowprops={"arrowstyle": "->", "color": MPL_RED, "lw": 1.4},
    )
    ax.grid(True, which="major", linestyle=":", alpha=0.45)
    ax.legend(frameon=False, fontsize=10, loc="upper left")
    plt.tight_layout()
    p1 = ASSETS_DIR / "fig1_scaling.png"
    plt.savefig(p1, dpi=300, facecolor="white")
    plt.close()
    paths["scaling"] = p1

    # Figure 2: Wide Dual-Panel Trade-Off & Ablation (for Slide 3 — Text Top, Figure Bottom)
    configure_academic_matplotlib(cjk=False)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 3.6), dpi=300)

    # Left panel: Pareto trade-off
    lat_base = np.array([1.0, 1.4, 2.1, 3.3, 5.2])
    err_base = np.array([4.6, 3.4, 2.5, 1.9, 1.5])
    lat_ours = np.array([0.7, 1.0, 1.5, 2.3, 3.6])
    err_ours = np.array([2.8, 1.9, 1.3, 0.9, 0.65])
    ax1.plot(lat_base, err_base, "o--", lw=1.9, color=MPL_GRAY, label="Baseline Pipeline")
    ax1.plot(lat_ours, err_ours, "s-", lw=2.3, color=MPL_BLUE, label="Structured Coupling (Ours)")
    ax1.set_xlabel("Evaluation Cost (normalized)", fontsize=11, fontweight="bold", color=MPL_NAVY)
    ax1.set_ylabel("Residual Objective Error (%)", fontsize=11, fontweight="bold", color=MPL_NAVY)
    ax1.set_title("(a) Accuracy–Cost Pareto Frontier", fontsize=11.5, fontweight="bold", color=MPL_NAVY, pad=8)
    ax1.grid(True, linestyle=":", alpha=0.4)
    ax1.legend(frameon=False, fontsize=9.8, loc="upper right")

    # Right panel: Component ablation
    configs = ["Baseline", "+ Schema\nIndex", "+ Stage\nPruning", "+ Closed-Loop\nVerify (Full)"]
    gains = [0.0, 14.2, 26.8, 38.5]
    cols = [MPL_GRAY, MPL_SLATE, MPL_BLUE, MPL_NAVY]
    bars = ax2.bar(np.arange(len(configs)), gains, width=0.50, color=cols)
    ax2.set_ylim(0, 47.0)
    ax2.set_xticks(np.arange(len(configs)))
    ax2.set_xticklabels(configs, fontsize=9.8, color="#000000")
    ax2.set_ylabel("Objective Reduction (%)", fontsize=11, fontweight="bold", color=MPL_NAVY)
    ax2.set_title("(b) Cumulative Gain by Component", fontsize=11.5, fontweight="bold", color=MPL_NAVY, pad=8)
    for b, g, c in zip(bars, gains, cols):
        lbl = "Ref." if g == 0 else f"+{g:.1f}%"
        ax2.text(b.get_x() + b.get_width() / 2, b.get_height() + 1.2, lbl, ha="center", va="bottom", fontsize=10, fontweight="bold", color=c)
    ax2.grid(axis="y", linestyle=":", alpha=0.4)

    plt.tight_layout(w_pad=3.2)
    p2 = ASSETS_DIR / "fig2_pareto_ablation.png"
    plt.savefig(p2, dpi=300, facecolor="white")
    plt.close()
    paths["pareto"] = p2

    # Figure 3: Clean Bilingual Bar Chart (for Slide 5 — Chinese + English)
    configure_academic_matplotlib(cjk=False)
    fig, ax = plt.subplots(figsize=(6.2, 4.2), dpi=300)
    methods = ["Raw Logs\n(Baseline)", "Prompt Only\n(No Index)", "Structured\nData SDK"]
    tokens_k = [184, 142, 36]
    cols3 = [MPL_GRAY, MPL_BLUE, MPL_RED]
    bars3 = ax.bar(np.arange(len(methods)), tokens_k, width=0.48, color=cols3)
    ax.set_ylim(0, 225)
    ax.set_xticks(np.arange(len(methods)))
    ax.set_xticklabels(methods, fontsize=10.5, color="#000000")
    ax.set_ylabel("Avg. Context Tokens per Task (K)", fontsize=11, fontweight="bold", color=MPL_NAVY)
    ax.set_title("Token Overhead Across 60 Benchmark Tasks", fontsize=12, fontweight="bold", color=MPL_NAVY, pad=10)
    ann3 = ["184 K\n(1.00×)", "142 K\n(−22.8%)", "36 K\n(−80.4%)"]
    for b, t, c in zip(bars3, ann3, ["#000000", MPL_BLUE, MPL_RED]):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 5, t, ha="center", va="bottom", fontsize=10.2, fontweight="bold", color=c)
    ax.grid(axis="y", linestyle=":", alpha=0.4)
    plt.tight_layout()
    p3 = ASSETS_DIR / "fig3_tokens.png"
    plt.savefig(p3, dpi=300, facecolor="white")
    plt.close()
    paths["tokens"] = p3

    return paths


def build_demo_pptx() -> Path:
    figs = make_demo_figures()
    prs = new_presentation()

    # Slide 1: Pure-White Academic Cover
    s1 = add_blank_slide(prs)
    tb_t = add_textbox(s1, 0.70, 1.85, 11.93, 1.55, v_anchor=MSO_ANCHOR.MIDDLE)
    add_rich_paragraph(
        tb_t.text_frame,
        [("Adaptive Multi-Stage Solver Coupling:", {"size": 38, "bold": True, "color": DARK_BLUE})],
        first=True,
        align=PP_ALIGN.CENTER,
        space_after=10,
    )
    add_rich_paragraph(
        tb_t.text_frame,
        [("Scalable Optimization Under Strict Verification Constraints", {"size": 27, "bold": True, "color": DARK_BLUE})],
        align=PP_ALIGN.CENTER,
        space_after=0,
    )
    add_hline(s1, 0.75, 3.66, 11.83, color=ACCENT_RED, width_pt=2.5)
    tb_m = add_textbox(s1, 1.20, 4.15, 10.93, 2.25, v_anchor=MSO_ANCHOR.MIDDLE)
    add_rich_paragraph(tb_m.text_frame, [("Jane Doe", {"size": 27, "bold": True, "color": BLACK})], first=True, align=PP_ALIGN.CENTER, space_after=6)
    add_rich_paragraph(tb_m.text_frame, [("Department of Computer Engineering, Example University", {"size": 20, "color": BLACK})], align=PP_ALIGN.CENTER, space_after=6)
    add_rich_paragraph(tb_m.text_frame, [("jane.doe@example.edu", {"size": 16.5, "color": BRIGHT_BLUE})], align=PP_ALIGN.CENTER, space_after=18)
    add_rich_paragraph(
        tb_m.text_frame,
        [("International Conference on Scientific Computing  ·  Minimalist Academic Template", {"size": 16.5, "italic": True, "color": BLACK})],
        align=PP_ALIGN.CENTER,
        space_after=0,
    )

    # Slide 2: Text Left, Figure Right (Default Horizontal Reading Flow + Native Appear)
    s2 = add_blank_slide(prs)
    add_header(s2, "Adaptive Coupling Achieves 9.6× Faster Scaling at 5M Variables")
    tb_l = add_bullets_col(
        s2,
        0.50,
        1.08,
        5.45,
        5.30,
        "Why Static Solvers Bottleneck at Scale",
        [
            [("Super-linear overhead: ", {"size": 16.5, "bold": True, "color": DARK_BLUE}), ("conventional solvers exceed 1,400 s at 5M variables due to redundant global passes.", {"size": 16.5})],
            [("Early stage pruning: ", {"size": 16.5, "bold": True, "color": DARK_BLUE}), ("coupled diagnostics terminate unpromising trials before expensive final refinement.", {"size": 16.5})],
            [("Verified speedup: ", {"size": 16.5, "bold": True, "color": ACCENT_RED}), ("achieves 9.6× runtime reduction vs. baseline while matching exact feasibility checks.", {"size": 16.5})],
        ],
        bullet_space=13,
        takeaway=[
            ("Key Insight: ", {"size": 16.5, "bold": True, "color": BRIGHT_BLUE}),
            ("Allocate compute asymmetrically to feasible high-potential trajectories.", {"size": 16.5, "bold": True, "color": DARK_BLUE}),
        ],
    )
    pic_r = add_picture_fit(s2, figs["scaling"], 6.18, 1.05, 6.70, 5.40)
    add_click_appear(s2, [pic_r])  # Optional simple native Appear animation
    add_citation(s2, "Source: Synthetic scaling benchmark (illustrative demo data for sci-SimpleStyle-slides-skills).")
    add_footer(s2, 2, footer_text=FOOTER_EN)

    # Slide 3: Text Top, Figure Bottom (Default Vertical Reading Flow)
    s3 = add_blank_slide(prs)
    add_header(s3, "Every Module Contributes Along the Accuracy–Cost Frontier")
    add_bullets_col(
        s3,
        0.50,
        0.96,
        5.95,
        1.85,
        "Better Trade-Off Without Losing Legality",
        [
            [("Dominated frontier: ", {"size": 15.5, "bold": True, "color": DARK_BLUE}), ("cuts residual error by 55% at matched evaluation budget.", {"size": 15.5})],
            [("Zero constraint drift: ", {"size": 15.5, "bold": True, "color": DARK_BLUE}), ("every plotted point passes independent post-run verification.", {"size": 15.5})],
        ],
        heading_size=17.5,
        bullet_space=6,
    )
    add_bullets_col(
        s3,
        6.80,
        0.96,
        6.05,
        1.85,
        "Where the 38.5% Total Gain Comes From",
        [
            [("Structured indexing (+14.2%): ", {"size": 15.5, "bold": True, "color": BRIGHT_BLUE}), ("replaces noisy text parsing with exact queries.", {"size": 15.5})],
            [("Pruning + Verification (+24.3%): ", {"size": 15.5, "bold": True, "color": ACCENT_RED}), ("focuses search budget on valid winners.", {"size": 15.5})],
        ],
        heading_size=17.5,
        bullet_space=6,
    )
    add_picture_fit(s3, figs["pareto"], 0.45, 2.86, 12.43, 3.72)
    add_citation(s3, "Source: Illustrative ablation study across 5 normalized compute budgets.")
    add_footer(s3, 3, footer_text=FOOTER_EN)

    # Slide 4: Academic Booktabs Three-Line Table
    s4 = add_blank_slide(prs)
    add_header(s4, "End-to-End Comparison Across Four Benchmark Suites")
    tb_sub = add_textbox(s4, 0.55, 0.96, 12.23, 0.36, margin=0.02)
    add_rich_paragraph(
        tb_sub.text_frame,
        [("Matched constraint budgets; all reported methods pass 100% feasibility and equivalence checks", {"size": 16, "bold": True, "color": BRIGHT_BLUE})],
        first=True,
        space_after=0,
    )
    add_booktabs_table(
        s4,
        0.55,
        1.44,
        [2.75, 2.40, 2.35, 2.35, 2.38],
        ["Benchmark Suite", "Baseline Cost", "Objective Gain", "Runtime Speedup", "Pass Rate"],
        [
            [("Suite A (Small)", {}), ("1.00×", {}), ("−42.1%", {"bold": True, "color": ACCENT_RED}), ("4.8×", {}), ("100%", {})],
            [("Suite B (Medium)", {}), ("1.00×", {}), ("−28.4%", {}), ("6.2×", {}), ("100%", {})],
            [("Suite C (Coupled)", {}), ("1.00×", {}), ("−21.7%", {}), ("7.9×", {"bold": True, "color": BRIGHT_BLUE}), ("100%", {})],
            [("Suite D (Large 5M)", {}), ("1.00×", {}), ("−16.8%", {}), ("9.6×", {"bold": True, "color": BRIGHT_BLUE}), ("100%", {})],
            [("Average (4 Suites)", {}), ("1.00×", {}), ("−27.3%", {"color": ACCENT_RED, "size": 16}), ("7.1×", {"color": BRIGHT_BLUE, "size": 16}), ("100%", {})],
        ],
        row_h=0.62,
        header_h=0.46,
        bold_last_row=True,
    )
    tb_take = add_textbox(s4, 0.55, 5.75, 12.23, 0.72, margin=0.04)
    add_rich_paragraph(
        tb_take.text_frame,
        [
            ("Takeaway: ", {"size": 18, "bold": True, "color": ACCENT_RED}),
            ("Clean three-line tables communicate exact quantitative comparisons without distracting cell borders or background fills.", {"size": 17.5, "bold": True, "color": DARK_BLUE}),
        ],
        first=True,
        space_after=0,
    )
    add_citation(s4, "Source: Illustrative benchmark table demonstrating pure-white booktabs formatting.")
    add_footer(s4, 4, footer_text=FOOTER_EN)

    # Slide 5: Bilingual Chinese + English Example (中文仿宋 + 英文 Times New Roman, 文字在左 + 图在右)
    s5 = add_blank_slide(prs)
    add_header(s5, "结构化数据接口将平均 Token 消耗降低 80.4%")
    add_bullets_col(
        s5,
        0.50,
        1.08,
        5.55,
        5.30,
        "为什么不能直接把原始日志喂给 LLM？",
        [
            [("上下文溢出：", {"size": 16.5, "bold": True, "color": DARK_BLUE}), ("原始日志动辄数十 MB，直接拼接导致单任务消耗高达 184 K tokens。", {"size": 16.5})],
            [("跨文件关联缺失：", {"size": 16.5, "bold": True, "color": DARK_BLUE}), ("仅靠提示词难以在多份报告间精准定位瓶颈节点与物理位置。", {"size": 16.5})],
            [("结构化查询降本：", {"size": 16.5, "bold": True, "color": ACCENT_RED}), ("通过按需聚合接口仅返回可追溯事实，Token 消耗骤降 80.4%。", {"size": 16.5})],
        ],
        bullet_space=14,
        takeaway=[
            ("精度与速度双提升：", {"size": 16.5, "bold": True, "color": BRIGHT_BLUE}),
            ("精简上下文未损失关键信息，实测准确率保持 99% 且推理耗时减半。", {"size": 16.5, "bold": True, "color": DARK_BLUE}),
        ],
    )
    add_picture_fit(s5, figs["tokens"], 6.25, 1.05, 6.62, 5.40)
    add_citation(s5, "说明：中英双语规范示例——中文统一采用仿宋（FangSong），英文与数字统一采用 Times New Roman。")
    add_footer(s5, 5, footer_text=FOOTER_ZH)

    out_pptx = OUT_DIR / "demo_deck.pptx"
    prs.save(str(out_pptx))
    print(f"Saved {out_pptx} ({len(prs.slides)} slides)")
    return out_pptx


if __name__ == "__main__":
    build_demo_pptx()
