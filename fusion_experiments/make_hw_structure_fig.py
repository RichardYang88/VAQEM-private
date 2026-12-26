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

Pure schematic: no experiment data are read.  Style follows make_report.py
(Agg backend, dpi=170, method colour palette).

Usage:  python3 make_hw_structure_fig.py
Output: paper/figures/fig_hw_structure.png
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
FIGDIR = os.path.join(HERE, "paper", "figures")

# method colours consistent with make_report.py
C_NONE = "#7f7f7f"
C_READ = "#08519c"
C_ZNE = "#e6550d"
C_DVAQ = "#756bb1"
C_RETR = "#8c564b"
C_BLOCK = "#444444"
C_ARROW = "#555555"


def box(ax, x0, y0, x1, y1, text, fc="#f5f5f5", ec=C_BLOCK, fs=6.8,
        ls="-", lw=0.9, tc="#222222", bold=False, r=0.6):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0,
                                boxstyle=f"round,pad=0,rounding_size={r}",
                                fc=fc, ec=ec, lw=lw, ls=ls, zorder=2))
    ax.text((x0 + x1) / 2, (y0 + y1) / 2, text, ha="center", va="center",
            fontsize=fs, color=tc, zorder=3,
            fontweight="bold" if bold else "normal", linespacing=1.25)


def arrow(ax, p0, p1, color=C_ARROW, lw=0.9, ls="-", zorder=1):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=7,
                                 lw=lw, color=color, ls=ls, zorder=zorder,
                                 shrinkA=0, shrinkB=0))


def wire(ax, x0, x1, y, label):
    ax.plot([x0, x1], [y, y], color=C_BLOCK, lw=0.9, zorder=1)
    ax.text(x0 - 1.2, y, label, ha="right", va="center", fontsize=7)


def meas(ax, x, y, w=3.0, h=5.0):
    ax.add_patch(FancyBboxPatch((x, y - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=0.4",
                                fc="white", ec=C_BLOCK, lw=0.9, zorder=2))
    ax.text(x + w / 2, y, "M", ha="center", va="center", fontsize=6.5,
            zorder=3)


def cblock(ax, x0, x1, ytop, ybot, label, fc, fs=7.0):
    """circuit block spanning wires between ybot and ytop (wire centres)."""
    ax.add_patch(FancyBboxPatch((x0, ybot - 3.4), x1 - x0,
                                (ytop + 3.4) - (ybot - 3.4),
                                boxstyle="round,pad=0,rounding_size=0.5",
                                fc=fc, ec=C_BLOCK, lw=0.9, zorder=2))
    ax.text((x0 + x1) / 2, (ytop + ybot) / 2, label, ha="center",
            va="center", fontsize=fs, zorder=3)


def bracket(ax, x0, x1, y, label, color=C_BLOCK):
    ax.plot([x0, x0, x1, x1], [y + 1.4, y, y, y + 1.4], color=color, lw=1.0)
    ax.text((x0 + x1) / 2, y - 2.6, label, ha="center", va="center",
            fontsize=6.6, color=color)


def panel_a(ax):
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    ax.text(0, 99, "(a) Circuit structures tested on WK_C180_3",
            fontsize=9, fontweight="bold", va="top")

    # ---- left: generic two-qubit control -------------------------------
    ax.text(15, 88, "generic 2-qubit control", ha="center", fontsize=7.5,
            fontweight="bold")
    wire(ax, 4, 28, 74, r"$q_0$")
    wire(ax, 4, 28, 58, r"$q_1$")
    cblock(ax, 6.5, 12.5, 74, 58, "H, RZ($x$)", "#deebf7", fs=6.3)
    cblock(ax, 14.5, 22.5, 74, 58, "RY–CX–RY", "#e5f5e0", fs=6.3)
    ax.text(18.5, 82, r"$\times L$", ha="center", fontsize=7)
    meas(ax, 24.5, 74)
    meas(ax, 24.5, 58)
    ax.text(15, 44, "depths 7–37 ($L{=}1$–$6$)\n200 shots, block [96,106]",
            ha="center", va="center", fontsize=6.4, color="#444444")

    # ---- right: nested QRANN variants -----------------------------------
    ax.text(67, 88, "5-qubit QRANN family (nested variants)", ha="center",
            fontsize=7.5, fontweight="bold")
    ys = [80, 69, 58, 47, 36]
    for i, y in enumerate(ys):
        wire(ax, 38, 86, y, rf"$q_{i}$")
    cblock(ax, 40, 47, ys[0], ys[3], r"$U(x)$", "#deebf7")
    cblock(ax, 49, 58, ys[0], ys[4], r"QRAL$_1$", "#efedf5")
    cblock(ax, 60, 69, ys[0], ys[3], "QPL", "#fee6ce")
    # pooling direction arrows inside the QPL block (q0->q2, q1->q3)
    arrow(ax, (63.0, ys[0] - 1.6), (63.0, ys[2] + 1.6), color="#b06000",
          zorder=3)
    arrow(ax, (66.5, ys[1] - 1.6), (66.5, ys[3] + 1.6), color="#b06000",
          zorder=3)
    cblock(ax, 71, 80, ys[2], ys[4], r"QRAL$_2$", "#efedf5")
    meas(ax, 82, ys[2])
    meas(ax, 82, ys[3])
    ax.text(91.5, (ys[2] + ys[3]) / 2, r"$2Z_2Z_3$", ha="center",
            va="center", fontsize=7)
    arrow(ax, (85.4, (ys[2] + ys[3]) / 2), (88.3, (ys[2] + ys[3]) / 2))
    # variant cut brackets
    bracket(ax, 40, 58, 26, "Shallow: depth 17, 9 params", "#238b45")
    bracket(ax, 40, 69, 17, "Medium: depth 27, 15 params", "#e6550d")
    bracket(ax, 40, 80, 8, "Full: depth 38, 20 params", "#d62728")


def panel_b(ax):
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    ax.text(0, 99, "(b) Device execution and mitigation dataflow "
            "(identical stack for all variants)",
            fontsize=9, fontweight="bold", va="top")

    # ---- column 1: device runs ------------------------------------------
    ax.text(10, 91.5, "WK_C180_3, pinned block", ha="center", fontsize=7.2,
            fontweight="bold")
    box(ax, 0.5, 79, 19.5, 88, "key-map circuits\n4 × 200 shots", fs=6.4)
    box(ax, 0.5, 60, 19.5, 74, "calibration rows\n8 rows × folds {1,3}\n"
        "1024 shots", fc="#fff7ec", fs=6.4)
    box(ax, 0.5, 38, 19.5, 52, "science rows\n8 rows × folds {1,3}\n"
        "1024 shots", fc="#f7fcf5", fs=6.4)

    # ---- column 2: calibration products / empirical distributions -------
    box(ax, 24, 79, 44, 88, "bit-order convention\n(key map)", fs=6.4)
    box(ax, 24, 68.5, 44, 76, r"readout kernel $A$ (calib. fit)",
        fc="#deebf7", fs=6.4)
    box(ax, 24, 59, 44, 66.5, r"D-VAQEM map $f_\omega$ (5 variants)",
        fc="#efedf5", fs=6.4)
    box(ax, 24, 49.5, 44, 57, r"decoder retrain $g'$", fc="#f3e6dd", fs=6.4)
    box(ax, 24, 38, 44, 47, r"counts $\rightarrow\ \hat{p}_\lambda\in\Delta^3$"
        "\n" r"$\lambda\in\{1,3\}$, $K{=}4$", fs=6.4)

    arrow(ax, (19.5, 83.5), (24, 83.5))
    # key map -> counts, routed right of the training column
    ax.plot([44, 46, 46], [83.5, 83.5, 44], color=C_ARROW, lw=0.9, zorder=1)
    arrow(ax, (46, 44), (44, 44))
    for y0, y1 in ((70, 72.2), (66, 62.7), (62, 53.2)):
        arrow(ax, (19.5, y0), (24, y1))                # calib -> training
    arrow(ax, (19.5, 45), (24, 42.5))                  # science -> counts

    # ---- column 3: mitigation lanes --------------------------------------
    lanes = [
        (86.5, 94.0, r"none (baseline): $\hat{p}\rightarrow g$", C_NONE,
         "#f5f5f5", "-"),
        (76.0, 83.5, r"readout: $A^{-1}\hat{p}\rightarrow g$", C_READ,
         "#deebf7", "-"),
        (65.5, 73.0, r"ZNE: $g(\hat{p}_1),g(\hat{p}_3)\rightarrow\lambda{=}0$",
         C_ZNE, "#fee6ce", "-"),
        (55.0, 62.5, r"D-VAQEM: $f_\omega(\hat{p})\rightarrow g$", C_DVAQ,
         "#efedf5", "-"),
        (44.5, 52.0, r"retrain: $\hat{p}\rightarrow g'$", C_RETR,
         "#f3e6dd", "-"),
        (33.0, 41.5, "MLE: not applicable\n(no analytic likelihood)",
         "#999999", "white", "--"),
    ]
    for y0, y1, txt, ec, fc, ls in lanes:
        box(ax, 52, y0, 79, y1, txt, fc=fc, ec=ec, fs=6.4, ls=ls, lw=1.0)
    # distribution bus: p_hat feeds every applicable lane
    arrow(ax, (44, 40.5), (49, 40.5))
    ax.plot([49, 49], [37.2, 90.2], color=C_ARROW, lw=0.9, zorder=1)
    for y0, y1, *_ in lanes[:-1]:
        arrow(ax, (49, (y0 + y1) / 2), (52, (y0 + y1) / 2))
    # trained objects feed their lanes
    arrow(ax, (44, 72.2), (52, 79.7), color=C_READ)
    arrow(ax, (44, 62.7), (52, 58.7), color=C_DVAQ)
    arrow(ax, (44, 53.2), (52, 48.2), color=C_RETR)

    # ---- column 4: estimates and scoring ---------------------------------
    box(ax, 82, 66, 100, 78, r"estimates $\hat{y}$" "\n(science rows)",
        fs=6.8)
    box(ax, 82, 42, 100, 60, "RMSE vs. truth\n"
        r"gain $=$ RMSE$_{\rm none}/$RMSE$_{\rm best}$" "\n"
        "floor: noiseless RMSE", fs=6.0)
    for y0, y1, *_ in lanes[:-1]:
        arrow(ax, (79, (y0 + y1) / 2), (82, 72))
    arrow(ax, (91, 66), (91, 60))
    ax.text(91, 36.5, "scored on held-out rows;\n"
            "unmitigated baseline retained", ha="center", va="center",
            fontsize=6.0, color="#666666")


def main():
    fig, (axa, axb) = plt.subplots(
        2, 1, figsize=(7.2, 6.1),
        gridspec_kw={"height_ratios": [1.0, 1.12], "hspace": 0.06})
    panel_a(axa)
    panel_b(axb)
    os.makedirs(FIGDIR, exist_ok=True)
    path = os.path.join(FIGDIR, "fig_hw_structure.png")
    fig.savefig(path, dpi=170, bbox_inches="tight")
    print("wrote", path)


if __name__ == "__main__":
    main()