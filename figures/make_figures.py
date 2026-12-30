"""
Generate publication figures for:
  Active-Core Fundamental Splitting and Exact All-Index 2m - 2 Cutoff Crossings
  in Cylindrical Graded-Index Optical Fibers.
Reads precomputed verified data from results/verify_data.json (zero scipy).
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = Path(__file__).resolve().parent
DATA = json.loads((REPO_ROOT / "results" / "verify_data.json").read_text())

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.6), gridspec_kw={"width_ratios": [1.05, 1.0]})

    r = np.linspace(0.0, 1.0, 400)
    f_step = np.ones_like(r)
    f_trunc = np.where(r <= 0.6, 1.0, 0.0)
    f_par = 1.0 - r**2
    f_tpar = np.maximum(0.0, 1.0 - (r / 0.6)**2)

    ax1.plot(r, f_step, color="#4a5568", lw=1.8, ls="--", label=r"Step $f = 1_{[0,1]}$")
    ax1.step(r, f_trunc, where="post", color="#2b6cb0", lw=1.8, ls="-.", label=r"Truncated step $f = 1_{[0,0.6]}$")
    ax1.plot(r, f_par, color="#c53030", lw=2.0, label=r"Parabolic $1 - r^2$")
    ax1.plot(r, f_tpar, color="#2f855a", lw=2.0, label=r"Truncated parabolic $(1 - (r/0.6)^2)_+$")
    ax1.axvspan(0.6, 1.0, color="#cbd5e0", alpha=0.22, lw=0)
    ax1.axvline(0.6, color="#718096", lw=0.9, ls=":")
    ax1.text(0.80, 0.88, "Inactive outer zone\nfor $[0, 0.6]$ profiles", ha="center", va="top", fontsize=7.8, color="#4a5568")
    ax1.set_xlabel(r"Normalized radius $r$")
    ax1.set_ylabel(r"Normalized core profile $f(r)$")
    ax1.set_title("Core permittivity profiles")
    ax1.set_xlim(0.0, 1.0)
    ax1.set_ylim(-0.04, 1.08)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=2, frameon=True, framealpha=0.92)

    labels = [
        r"Step $1_{[0,1]}$",
        r"Truncated step $1_{[0,0.6]}$",
        r"Quartic $1-r^4$",
        r"Parabolic $1-r^2$",
        r"Linear $1-r$",
        r"Gaussian",
        r"Trunc. parab. $[0,0.6]$",
    ]
    # Exact / verified FEM values at d/b = 1.0 from verify.txt
    vals = [0.0, 0.0, -0.159552, -0.251750, -0.342281, -0.363449, -0.419577]
    y_pos = np.arange(len(labels))
    colors = ["#a0aec0" if abs(v) < 1e-6 else "#c53030" for v in vals]
    bars = ax2.barh(y_pos, vals, color=colors, height=0.58, edgecolor="#2d3748", linewidth=0.6)
    ax2.axvline(0.0, color="#2d3748", lw=1.0)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(labels)
    ax2.invert_yaxis()
    ax2.set_xlabel(r"Fundamental splitting $V_c(\mathrm{TM}_{01}) - V_c(\mathrm{TE}_{01})$")
    ax2.set_title(r"Active-core splitting ($d/b = 1$, Theorem 1.1)")
    ax2.set_xlim(-0.52, 0.09)
    for bar, v in zip(bars, vals):
        if abs(v) < 1e-6:
            ax2.text(0.012, bar.get_y() + bar.get_height() / 2, "0", va="center", ha="left", fontsize=8.0, color="#4a5568")
        else:
            ax2.text(v - 0.012, bar.get_y() + bar.get_height() / 2, f"{v:.3f}", va="center", ha="right", fontsize=8.0, color="#1a202c")

    fig.tight_layout(w_pad=2.2)
    for ext in ("png", "pdf"):
        fig.savefig(FIG_DIR / f"fig1_active_core_splitting.{ext}", dpi=220, bbox_inches="tight")
    plt.close(fig)


def make_fig2():
    a = np.array(DATA["a"])
    crossings = DATA["exact_crossings"]
    fig, axes = plt.subplots(2, 2, figsize=(9.4, 6.2), sharex=True)
    axes = axes.ravel()
    styles = [
        ("0.2", "#2b6cb0", ":", r"$d/b = 0.2$"),
        ("1.0", "#c53030", "-", r"$d/b = 1.0$"),
        ("4.0", "#2f855a", "--", r"$d/b = 4.0$"),
    ]

    for m in range(1, 5):
        ax = axes[m - 1]
        if str(m) in crossings:
            c_list = [item["a"] for item in crossings[str(m)]]
            for i in range(0, len(c_list), 2):
                ax.axvspan(c_list[i], c_list[i + 1], color="#38a169", alpha=0.14, lw=0)
            for ak in c_list:
                ax.axvline(ak, color="#4a5568", lw=0.8, ls=":")
        for db, col, ls, lbl in styles:
            diff = np.array(DATA["contrasts"][db]["diff"])[:, m - 1]
            ax.plot(a, diff, color=col, ls=ls, lw=1.7, label=lbl)
        ax.axhline(0.0, color="#1a202c", lw=0.9)
        ax.set_title(rf"Mode $m = {m}$ ({2*m-2} crossings, {m-1} positive window" + ("s)" if m - 1 != 1 else ")"))
        ax.set_xlim(0.0, 1.0)
        if m >= 3:
            ax.set_xlabel(r"Inner core radius $a$")
        if m in (1, 3):
            ax.set_ylabel(r"$\Delta_m(a) = V_c(\mathrm{TM}_{0m}) - V_c(\mathrm{TE}_{0m})$")
        if m == 1:
            ax.legend(loc="lower right", frameon=True, framealpha=0.92)

    fig.tight_layout(h_pad=1.6, w_pad=1.8)
    for ext in ("png", "pdf"):
        fig.savefig(FIG_DIR / f"fig2_all_index_crossings.{ext}", dpi=220, bbox_inches="tight")
    plt.close(fig)


def make_fig3():
    a = np.array(DATA["a"])
    xm = np.array(DATA["contrasts"]["1.0"]["xm"])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.8))

    j_zeros = [
        (float(mp.besseljzero(0, 1)), r"$j_{0,1}$"),
        (float(mp.besseljzero(1, 1)), r"$j_{1,1}$"),
        (float(mp.besseljzero(0, 2)), r"$j_{0,2}$"),
        (float(mp.besseljzero(1, 2)), r"$j_{1,2}$"),
        (float(mp.besseljzero(0, 3)), r"$j_{0,3}$"),
        (float(mp.besseljzero(1, 3)), r"$j_{1,3}$"),
    ]
    for i in range(0, len(j_zeros), 2):
        ax1.axhspan(j_zeros[i][0], j_zeros[i + 1][0], color="#38a169", alpha=0.14, lw=0)
    for zval, zlbl in j_zeros:
        ax1.axhline(zval, color="#718096", lw=0.75, ls="--")
        ax1.text(0.975, zval + 0.12, zlbl, fontsize=7.6, color="#4a5568", va="bottom", ha="right")

    m_cols = ["#4a5568", "#2b6cb0", "#c53030", "#805ad5"]
    for m in range(1, 5):
        a_full = np.concatenate(([0.0], a, [1.0]))
        j0m = float(mp.besseljzero(0, m))
        x_full = np.concatenate(([0.0], xm[:, m - 1], [j0m]))
        ax1.plot(a_full, x_full, color=m_cols[m - 1], lw=1.9, label=rf"$x_{m}(a)$")

    ax1.set_xlim(0.0, 1.0)
    ax1.set_ylim(0.0, 12.6)
    ax1.set_xlabel(r"Inner core radius $a$")
    ax1.set_ylabel(r"Inner-core phase $x_m(a) = a\,V_c(\mathrm{TE}_{0m}; a)$")
    ax1.set_title("Monotone phase crossing Bessel zeros")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.95, ncol=2)

    xs = np.linspace(0.01, 6.2, 500)
    gvals = np.array([-float(mp.besselj(0, float(x)) * mp.besselj(1, float(x))) for x in xs])
    ax2.axvspan(j_zeros[0][0], j_zeros[1][0], color="#38a169", alpha=0.14, lw=0)
    ax2.axvspan(j_zeros[2][0], 6.2, color="#38a169", alpha=0.14, lw=0)
    ax2.axvspan(2.5, 3.1, color="#dd6b20", alpha=0.22, lw=0, label=r"Certified bracket $[2.5, 3.1]$")
    ax2.plot(xs, gvals, color="#1a202c", lw=1.9, label=r"$-J_0(x) J_1(x)$")
    ax2.axhline(0.0, color="#4a5568", lw=0.85)
    x2_w = DATA["witness"]["x2"]
    g_w = -float(mp.besselj(0, x2_w) * mp.besselj(1, x2_w))
    ax2.plot([x2_w], [g_w], marker="o", ms=6.5, color="#c53030", zorder=5, label=rf"Witness $x_2(1/2) = {x2_w:.3f}$")
    ax2.annotate(r"$\mathrm{TM}_{02} > \mathrm{TE}_{02}$", xy=(x2_w, g_w), xytext=(3.65, 0.145),
                 arrowprops=dict(arrowstyle="->", color="#c53030", lw=1.1), fontsize=8.4, color="#9b2c2c")
    ax2.set_xlim(0.0, 6.2)
    ax2.set_ylim(-0.36, 0.21)
    ax2.set_xlabel(r"Inner-core phase $x$")
    ax2.set_ylabel(r"Sign factor $-J_0(x)\,J_1(x)$")
    ax2.set_title(r"Reversal windows and rational witness ($a=1/2, c=99/100$)")
    ax2.legend(loc="lower right", frameon=True, framealpha=0.95, fontsize=7.8)

    fig.tight_layout(w_pad=2.0)
    for ext in ("png", "pdf"):
        fig.savefig(FIG_DIR / f"fig3_phase_interlacing_witness.{ext}", dpi=220, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    print("Generated 3 figures in", FIG_DIR)
