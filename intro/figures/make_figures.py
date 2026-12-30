"""
Generate companion introduction figure for:
  Active-Core Fundamental Splitting and Exact All-Index 2m - 2 Cutoff Crossings
  in Cylindrical Graded-Index Optical Fibers.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = Path(__file__).resolve().parent
DATA = json.loads((REPO_ROOT / "results" / "verify_data.json").read_text())

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.4,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def main():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 3.5))

    # Left: two-step refractive/permittivity profile
    r = np.linspace(0.0, 1.35, 500)
    a0 = 0.42
    eps = np.where(r <= a0, 2.0, np.where(r <= 1.0, 1.3, 1.0))
    ax1.step(r, eps, where="post", color="#2b6cb0", lw=2.2)
    ax1.axvspan(0.0, a0, color="#3182ce", alpha=0.14, lw=0)
    ax1.axvspan(a0, 1.0, color="#38a169", alpha=0.12, lw=0)
    ax1.axvline(a0, color="#2c5282", lw=1.0, ls="--")
    ax1.axvline(1.0, color="#4a5568", lw=1.0, ls=":")
    ax1.text(0.21, 2.05, r"Inner core ($b+d$)", ha="center", va="bottom", fontsize=8.3, color="#2c5282")
    ax1.text(0.71, 1.36, r"Outer core ($b+dc$)", ha="center", va="bottom", fontsize=8.3, color="#276749")
    ax1.text(1.18, 1.06, r"Cladding ($b$)", ha="center", va="bottom", fontsize=8.3, color="#4a5568")
    ax1.set_xlim(0.0, 1.35)
    ax1.set_ylim(0.85, 2.25)
    ax1.set_xlabel(r"Normalized radius $r$")
    ax1.set_ylabel(r"Permittivity $\varepsilon(r)$")
    ax1.set_title("Two-step graded cylindrical fiber")

    # Right: sign intervals for modes m = 1, 2, 3, 4
    a = np.array(DATA["a"])
    crossings = DATA["exact_crossings"]
    m_cols = ["#4a5568", "#2b6cb0", "#c53030", "#805ad5"]
    for m in (1, 2, 3):
        diff = np.array(DATA["contrasts"]["1.0"]["diff"])[:, m - 1]
        ax2.plot(a, diff, color=m_cols[m - 1], lw=1.9, label=rf"Mode $m={m}$")
        if str(m) in crossings:
            pts = [item["a"] for item in crossings[str(m)]]
            ax2.plot(pts, [0.0] * len(pts), "o", ms=4.5, color=m_cols[m - 1])
    ax2.axhline(0.0, color="#1a202c", lw=0.9)
    ax2.axhspan(0.0, 0.75, color="#38a169", alpha=0.09, lw=0)
    ax2.text(0.52, 0.56, r"Reversal zones: $\mathrm{TM}_{0m} > \mathrm{TE}_{0m}$", ha="center", fontsize=8.3, color="#276749")
    ax2.text(0.35, -0.58, r"Standard order: $\mathrm{TM}_{0m} < \mathrm{TE}_{0m}$", ha="center", fontsize=8.3, color="#718096")
    ax2.set_xlim(0.0, 1.0)
    ax2.set_ylim(-0.68, 0.68)
    ax2.set_xlabel(r"Inner core radius $a$")
    ax2.set_ylabel(r"$V_c(\mathrm{TM}_{0m}) - V_c(\mathrm{TE}_{0m})$")
    ax2.set_title(r"Exact $2m-2$ crossings ($d/b=1, c=0.3$)")
    ax2.legend(loc="lower right", frameon=True, framealpha=0.92)

    fig.tight_layout(w_pad=2.0)
    for ext in ("png", "pdf"):
        fig.savefig(FIG_DIR / f"fig1_fiber_reversal.{ext}", dpi=220, bbox_inches="tight")
    plt.close(fig)
    print("Generated intro figure in", FIG_DIR)


if __name__ == "__main__":
    main()
