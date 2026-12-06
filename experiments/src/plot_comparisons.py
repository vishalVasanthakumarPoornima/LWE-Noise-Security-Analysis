"""Build the compact comparison figures from the authoritative CSVs."""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "figures"
LAWS = {
    "none": ("Zero noise", "#4e5963", "o"),
    "CBD eta=1": ("CBD η=1", "#007a76", "v"),
    "CBD eta=2": ("CBD η=2", "#3774a7", "s"),
    "CBD eta=4": ("CBD η=4", "#ae4b31", "^"),
    "Gaussian-like sigma=1": ("Gaussian-like", "#925d9c", "P"),
    "uniform [-2,2]": ("Uniform", "#876514", "D"),
    "spike (0, ±2)": ("Spike", "#07805b", "X"),
}


def save(fig, name):
    for suffix in ("png", "svg"):
        fig.savefig(FIGURES / f"{name}.{suffix}", dpi=220, bbox_inches="tight")
    plt.close(fig)


def recovery_figure(data):
    fig, axes = plt.subplots(1, 2, figsize=(8.1, 3.25), sharey=True)
    for ax, method, title in zip(axes, ("ML", "squared"),
                                 ("Maximum likelihood", "Squared residuals")):
        for law, (label, color, marker) in LAWS.items():
            group = data[(data.noise == law) & (data.method == method)].sort_values("m")
            ax.errorbar(group.m, group.rate,
                        yerr=np.maximum(0, [group.rate - group.wilson_low,
                                           group.wilson_high - group.rate]),
                        color=color, marker=marker, markersize=4, capsize=2,
                        linewidth=1.2, label=label)
        ax.set(title=title, xlabel="Public equations (m)", xticks=[4, 6, 8, 10],
               ylim=(-0.018, 1.04))
        ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
        ax.grid(axis="y", alpha=0.25)
    axes[0].set_ylabel("Exact recovery")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center",
               ncol=4, frameon=False, fontsize=9.5)
    fig.subplots_adjust(bottom=0.29, top=0.91, wspace=0.14)
    save(fig, "recovery_comparison")


def matched_figure(matched):
    fig, ax = plt.subplots(figsize=(7.25, 3.65), layout="constrained")
    for method, offset, label, color, marker in (
            ("ML", -0.12, "Maximum likelihood", "#007a76", "o"),
            ("squared", 0.12, "Squared residuals", "#ae4b31", "s")):
        group = matched[matched.method == method].sort_values("m")
        effect = -100 * group.difference_CBD_minus_spike
        bounds = [-100 * group.paired_boot_high, -100 * group.paired_boot_low]
        ax.errorbar(group.m + offset, effect,
                    yerr=[effect - bounds[0], bounds[1] - effect],
                    label=label, color=color, marker=marker, capsize=3)
    ax.axhline(0, color="#4e5963", linestyle="--", linewidth=1)
    ax.set(xlabel="Public equations (m)", xticks=[4, 6, 8, 10],
           ylabel="Spike minus CBD η=2 (percentage points)")
    ax.legend(frameon=False)
    ax.grid(axis="y", alpha=0.25)
    save(fig, "matched_variance")


if __name__ == "__main__":
    plt.rcParams.update({"font.size": 11, "axes.spines.top": False,
                         "axes.spines.right": False, "svg.fonttype": "none"})
    recovery = pd.read_csv(ROOT / "results/recovery_summary.csv")
    matched = pd.read_csv(ROOT / "results/matched_variance.csv")
    recovery_figure(recovery[recovery.budget.eq(recovery.budget.max())])
    matched_figure(matched)
