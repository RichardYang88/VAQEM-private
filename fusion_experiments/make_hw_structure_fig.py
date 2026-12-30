#!/usr/bin/env python3
"""Schematic figure for Sec. V.B (hardware depth / structure dependence).

Panel (a): circuit structures tested on WK_C180_3 -- the generic two-qubit
           control ansatz and the three nested 5-qubit QRANN variants
           (Shallow / Medium / Full), with transpiled depths and parameter
           counts from exp_hw_depth_scan.py.
Panel (b): device execution and mitigation dataflow -- the identical stack
           of Sec. II.B instantiated on the cloud device (key-map circuits,
           calibration/science chunks, folds {1,3}, readout inversion, ZNE,
           D-VAQEM maps, decoder retraining; MLE greyed out as inapplicable).

Pure schematic: no experiment data are read.  Uses the same design-scale and
font convention as make_report.py / Figs. 3-4: a large native canvas
(15.5 in wide, body ~9 pt) that is scaled to \\textwidth on inclusion, giving
~4 pt body text and thin rules consistent with the other figures, with ample
padding so box labels never overflow.
Style follows make_report.py (Agg backend, dpi=170, method colour palette).

Usage:  python3 make_hw_structure_fig.py
Output: paper/figures/fig_hw_structure.png
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# lettering +20% over the original defaults (10 pt); canvas/layout unchanged
plt.rcParams.update({"font.size": 12})

HERE = os.path.dirname(os.path.abspath(__file__))
FIGDIR = os.path.join(HERE, "paper", "figures")

# method colours consistent with make_report.py
C_NONE = "#7f7f7f"
C_READ = "#08519c"
C_ZNE = "#e6550d"
C_DVAQ = "#756bb1"
C_RETR = "#8c564b"
C_BLOCK = "#333333"
C_ARROW = "#555555"

FS_BODY = 10.8      # box / lane text (native; ~4.1 pt at \textwidth, as Fig.3-4)
FS_SMALL = 9.6     # dense annotations
FS_LABEL = 11.4     # circuit block / wire labels
FS_SUB = 12.6      # sub-panel titles
FS_TITLE = 14.4    # panel titles


def box(ax, x0, y0, x1, y1, text, fc="#f7f7f7", ec=C_BLOCK, fs=FS_BODY,
        ls="-", lw=1.0, tc="#1a1a1a", bold=False, r=0.8, align="center"):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0,
                                boxstyle=f"round,pad=0,rounding_size={r}",
                                fc=fc, ec=ec, lw=lw, ls=ls, zorder=2))
    if align == "center":
        ax.text((x0 + x1) / 2, (y0 + y1) / 2, text, ha="center", va="center",
                fontsize=fs, color=tc, zorder=3,
                fontweight="bold" if bold else "normal", linespacing=1.3)
    else:
        ax.text(x0 + 1.4, (y0 + y1) / 2, text, ha="left", va="center",
                fontsize=fs, color=tc, zorder=3,
                fontweight="bold" if bold else "normal", linespacing=1.3)


def arrow(ax, p0, p1, color=C_ARROW, lw=1.0, ls="-", zorder=1, ms=8):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms,
                                 lw=lw, color=color, ls=ls, zorder=zorder,
                                 shrinkA=0, shrinkB=0))


def wire(ax, x0, x1, y, label):
    ax.plot([x0, x1], [y, y], color=C_BLOCK, lw=1.0, zorder=1)
    ax.text(x0 - 1.4, y, label, ha="right", va="center", fontsize=FS_LABEL)


def meas(ax, x, y, w=3.4, h=5.6):
    ax.add_patch(FancyBboxPatch((x, y - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=0.5",
                                fc="white", ec=C_BLOCK, lw=1.0, zorder=2))
    ax.text(x + w / 2, y, "M", ha="center", va="center", fontsize=FS_LABEL,
            zorder=3)


def cblock(ax, x0, x1, ytop, ybot, label, fc, fs=FS_LABEL, lx=None):
    ax.add_patch(FancyBboxPatch((x0, ybot - 3.6), x1 - x0,
                                (ytop + 3.6) - (ybot - 3.6),
                                boxstyle="round,pad=0,rounding_size=0.6",
                                fc=fc, ec=C_BLOCK, lw=1.0, zorder=2))
    if lx is None:
        ax.text((x0 + x1) / 2, (ytop + ybot) / 2, label, ha="center",
                va="center", fontsize=fs, zorder=3)
    else:
        ax.text(lx, (ytop + ybot) / 2, label, ha="left", va="center",
                fontsize=fs, zorder=3)


def bracket(ax, x0, x1, y, label, color=C_BLOCK):
    ax.plot([x0, x0, x1, x1], [y + 1.6, y, y, y + 1.6], color=color, lw=1.2)
    ax.text((x0 + x1) / 2, y - 2.8, label, ha="center", va="center",
            fontsize=FS_SMALL, color=color)


def panel_a(ax):
    ax.set_xlim(0, 100)
    ax.set_ylim(2, 108)
    ax.axis("off")
    ax.text(0, 107, "(a) Circuit structures tested on WK_C180_3",
            fontsize=FS_TITLE, va="top")

    # ---- left: generic two-qubit control (vertically centred) -----------
    ax.text(17, 88, "generic 2-qubit control", ha="center", fontsize=FS_SUB)
    wire(ax, 4, 31.5, 73, r"$q_0$")
    wire(ax, 4, 31.5, 51, r"$q_1$")
    cblock(ax, 5.5, 14, 73, 51, "H, RZ($x$)", "#deebf7", fs=10.2)
    cblock(ax, 17, 26, 73, 51, "RY–CX–RY", "#e5f5e0", fs=10.2)
    ax.text(21.5, 79.5, r"$\times L$", ha="center", fontsize=FS_LABEL)
    meas(ax, 27.5, 73)
    meas(ax, 27.5, 51)
    ax.text(17, 36, "depths 7–37 ($L{=}1$–$6$)\n200 shots, block [96,106]",
            ha="center", va="center", fontsize=FS_SMALL, color="#444444")

    # ---- right: nested QRANN variants (vertically centred) --------------
    ax.text(66, 90, "5-qubit QRANN family (nested variants)", ha="center",
            fontsize=FS_SUB)
    ys = [82, 71, 60, 49, 38]
    for i, y in enumerate(ys):
        wire(ax, 38, 87, y, rf"$q_{i}$")
    cblock(ax, 40, 47, ys[0], ys[3], r"$U(x)$", "#deebf7")
    cblock(ax, 49, 58, ys[0], ys[4], r"QRAL$_1$", "#efedf5")
    cblock(ax, 60, 70, ys[0], ys[3], "QPL", "#fee6ce", lx=61.3)
    # pooling direction arrows inside the QPL block (q0->q2, q1->q3)
    arrow(ax, (66.0, ys[0] - 1.8), (66.0, ys[2] + 1.8), color="#b06000",
          lw=1.4, zorder=3, ms=9)
    arrow(ax, (68.5, ys[1] - 1.8), (68.5, ys[3] + 1.8), color="#b06000",
          lw=1.4, zorder=3, ms=9)
    cblock(ax, 72, 81, ys[2], ys[4], r"QRAL$_2$", "#efedf5")
    meas(ax, 83, ys[2])
    meas(ax, 83, ys[3])
    ax.text(93, (ys[2] + ys[3]) / 2, r"$2Z_2Z_3$", ha="center",
            va="center", fontsize=FS_LABEL)
    arrow(ax, (86.6, (ys[2] + ys[3]) / 2), (89.6, (ys[2] + ys[3]) / 2))
    # variant cut brackets
    bracket(ax, 40, 58, 26, "Shallow: depth 17, 9 params", "#238b45")
    bracket(ax, 40, 70, 17, "Medium: depth 27, 15 params", "#e6550d")
    bracket(ax, 40, 81, 8, "Full: depth 38, 20 params", "#d62728")


def panel_b(ax):
    ax.set_xlim(0, 100)
    ax.set_ylim(14, 100)
    ax.axis("off")
    ax.text(0, 99, "(b) Device execution and mitigation dataflow "
            "(identical for all variants)",
            fontsize=FS_TITLE, va="top")

    # ---- column 1: device runs ------------------------------------------
    ax.text(10.5, 90, "WK_C180_3, pinned block", ha="center",
            fontsize=FS_SUB)
    box(ax, 1, 72, 20, 88, "calibration rows\n8 rows × folds {1,3}\n"
        "1024 shots", fc="#fff7ec", fs=FS_SMALL)
    box(ax, 1, 50, 20, 68, "science rows\n8 rows × folds {1,3}\n"
        "1024 shots", fc="#f7fcf5", fs=FS_SMALL)
    box(ax, 1, 28, 20, 38, "key-map circuits\n4 × 200 shots", fs=FS_SMALL)

    # ---- column 2: calibration products / empirical distributions -------
    box(ax, 25, 74, 46, 84, "readout kernel $A$\n(calibration fit)",
        fc="#deebf7")
    box(ax, 25, 62, 46, 72, "D-VAQEM map $f_\omega$\n(5 variants)",
        fc="#efedf5")
    box(ax, 25, 52, 46, 59, r"decoder retrain $g'$", fc="#f3e6dd")
    box(ax, 25, 40, 46, 50, r"counts $\rightarrow\ \hat{p}_\lambda\in\Delta^3$"
        "\n" r"$\lambda\in\{1,3\}$, $K{=}4$")
    box(ax, 25, 28, 46, 38, "bit-order convention\n(key map)", fs=FS_SMALL)

    for y0, y1 in ((82, 79), (78, 67), (74, 55.5)):
        arrow(ax, (20, y0), (25, y1))                   # calib -> products
    arrow(ax, (20, 59), (25, 45))                       # science -> counts
    arrow(ax, (20, 33), (25, 33))                       # key map -> bit order
    arrow(ax, (35.5, 38), (35.5, 40))                   # bit order -> counts

    # ---- column 3: mitigation methods container --------------------------
    ax.add_patch(FancyBboxPatch((51, 20), 27, 68,
                                boxstyle="round,pad=0,rounding_size=1.0",
                                fc="white", ec="#9e9e9e", lw=1.0, zorder=2))
    rows = [
        (82, C_NONE, r"none (baseline): $\hat{p}\rightarrow g$", FS_BODY),
        (70, C_READ, r"readout: $A^{-1}\hat{p}\rightarrow g$", FS_BODY),
        (58, C_ZNE, r"ZNE: $g(\hat{p}_1),g(\hat{p}_3)\rightarrow\lambda{=}0$",
         FS_BODY),
        (46, C_DVAQ, r"D-VAQEM: $f_\omega(\hat{p})\rightarrow g$", FS_BODY),
        (34, C_RETR, r"retrain: $\hat{p}\rightarrow g'$", FS_BODY),
    ]
    for y, c, txt, fs in rows:
        ax.plot([53.5], [y], marker="o", ms=4.5, color=c, zorder=3)
        ax.text(55.5, y, txt, ha="left", va="center", fontsize=fs,
                color="#1a1a1a", zorder=3)
    ax.plot([53.5], [25], marker="o", ms=4.5, color="#9e9e9e", zorder=3)
    ax.text(55.5, 25, "MLE: not applicable\n(no analytic likelihood)",
            ha="left", va="center", fontsize=FS_SMALL, color="#888888",
            zorder=3, linespacing=1.3)
    # empirical distributions feed the container; trained objects feed lanes
    arrow(ax, (46, 45), (51, 40))
    arrow(ax, (46, 79), (51, 70), color=C_READ)
    arrow(ax, (46, 67), (51, 46), color=C_DVAQ)
    arrow(ax, (46, 55.5), (51, 34), color=C_RETR)

    # ---- column 4: estimates and scoring ---------------------------------
    box(ax, 83, 64, 99, 78, r"estimates $\hat{y}$" "\n(science rows)")
    box(ax, 79, 38, 100, 60, "RMSE vs. truth\nper-method gain:\n"
        r"RMSE$_{\rm none}$/RMSE$_{\rm method}$" "\n"
        "floor: noiseless RMSE", fs=9.6)
    arrow(ax, (78, 71), (83, 71))
    arrow(ax, (91, 64), (91, 60))
    ax.text(91, 32, "scored on held-out rows;\n"
            "baseline retained", ha="center", va="center",
            fontsize=FS_SMALL, color="#666666")


def main():
    fig, (axa, axb) = plt.subplots(
        2, 1, figsize=(15.5, 13.95),
        gridspec_kw={"height_ratios": [1.0, 1.28], "hspace": 0.05})
    panel_a(axa)
    panel_b(axb)
    os.makedirs(FIGDIR, exist_ok=True)
    path = os.path.join(FIGDIR, "fig_hw_structure.png")
    fig.savefig(path, dpi=170, bbox_inches="tight")
    print("wrote", path)


if __name__ == "__main__":
    main()