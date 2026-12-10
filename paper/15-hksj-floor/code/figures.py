"""Figures (400 dpi PNG) from results/summary.json and results/analyses.csv."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from summarise import STRATA, load, view

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "figures"
OUT.mkdir(exist_ok=True)
S = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
BLUE, ORANGE, GREEN, PURPLE, GREY = "#0072B2", "#D55E00", "#009E73", "#CC79A7", "#555555"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False})
LABELS = ["2", "3–4", "5–9", "10 or more"]


def save(fig, name):
    fig.savefig(OUT / name, dpi=400, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig1():
    f = S["flow"]
    fig, ax = plt.subplots(figsize=(7, 6.2))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)

    def box(x, y, w, h, text):
        ax.add_patch(plt.Rectangle((x, y), w, h, fill=False, lw=1))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=8.5)

    n0 = f["analyses_loaded"]
    n1 = n0 - f["excl_older_version"]
    n2 = n1 - f["excl_not_overall_pooled"]
    n3 = n2 - f["excl_oe"] - f["excl_k_under_2"]
    steps = [
        (f"{n0:,} meta-analyses in\n{f['reviews_loaded']:,} review files",
         f"Older version of the same review: {f['excl_older_version']:,}"),
        (f"{n1:,} meta-analyses in\n{f['reviews_after_versions']:,} reviews",
         f"No single overall estimate: {f['excl_not_overall_pooled']:,}\n"
         f"  one data row: {f['excl_np_single_row']:,}\n"
         f"  no study weights: {f['excl_np_no_weights']:,}\n"
         f"  subgroup totals only: {f['excl_np_separate_subgroup_totals']:,}"),
        (f"{n2:,} with an overall estimate",
         f"Observed-minus-expected data: {f['excl_oe']:,}\n"
         f"Fewer than 2 estimable studies: {f['excl_k_under_2']:,}"),
        (f"{n3:,} with 2 or more studies",
         f"Effect measure not recovered: {f['excl_measure_unidentified']:,}"),
        (f"{f['eligible']:,} meta-analyses analysed\nfrom {f['eligible_reviews']:,} reviews", None),
    ]
    ys = [8.8, 6.8, 4.8, 2.8, 0.6]
    for i, ((main, excl), y) in enumerate(zip(steps, ys)):
        box(0.2, y, 4.2, 0.9, main)
        if excl:
            nxt = ys[i + 1] + 0.9
            ax.annotate("", xy=(2.3, nxt), xytext=(2.3, y), arrowprops={"arrowstyle": "->", "lw": 1})
            mid = (y + nxt) / 2
            ax.annotate("", xy=(5.0, mid), xytext=(2.3, mid), arrowprops={"arrowstyle": "->", "lw": 1})
            lines = excl.count("\n") + 1
            h = 0.32 * lines + 0.3
            box(5.0, mid - h / 2, 4.8, h, excl)
    save(fig, "figure1_flow.png")


def fig2():
    keys = [k for k, _, _ in STRATA]
    x = np.arange(len(keys))
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.4))
    ax = axes[0]
    obs = [S["homogeneity"][k]["observed_pct"] for k in keys]
    exp = [S["homogeneity"][k]["expected_pct"] for k in keys]
    nar = [S["by_k"][k]["narrower_than_wald_pct"] for k in keys]
    qfe = [S["homogeneity"][k]["qfe_pct"] for k in keys]
    ax.plot(x, obs, "o-", color=BLUE, label="Floor acts (q < 1)")
    ax.plot(x, qfe, "D-", color=GREEN, label="Cochran's Q/(k−1) < 1")
    ax.plot(x, exp, "s--", color=GREY, label="Q/(k−1) < 1 expected, no heterogeneity")
    ax.plot(x, nar, "^-", color=ORANGE, label="Unfloored HKSJ narrower than Wald")
    ax.set_ylim(0, 100)
    ax.set_ylabel("Meta-analyses (%)")
    ax.set_title("A. How often", loc="left")
    ax.legend(frameon=False, fontsize=7.5, loc="upper right")
    ax = axes[1]
    val = [S["by_k"][k]["changes_pct"] for k in keys]
    lo = [S["by_k"][k]["changes_pct"] - S["by_k"][k]["changes_ci"][0] for k in keys]
    hi = [S["by_k"][k]["changes_ci"][1] - S["by_k"][k]["changes_pct"] for k in keys]
    ax.bar(x, val, color=BLUE, yerr=[lo, hi], capsize=3)
    for i, v in enumerate(val):
        ax.text(i + 0.08, v + hi[i] + 0.3, f"{v:.1f}", ha="left", fontsize=8)
    ax.set_ylim(0, max(v + h for v, h in zip(val, hi)) * 1.2)
    ax.set_ylabel("Meta-analyses (%)")
    ax.set_title("B. Floor removes exclusion of the null", loc="left", fontsize=9)
    for ax in axes:
        ax.set_xticks(x, LABELS)
        ax.set_xlabel("Number of studies")
    fig.tight_layout()
    save(fig, "figure2_frequency.png")


def fig3():
    a = load()
    x = a[a.latest_version & a.overall_pooled & ~a.oe_data & (a.k >= 2) & (a.identified == True)]  # noqa: E712
    d = view(x)
    fig, ax = plt.subplots(figsize=(6, 3.8))
    for (name, lo, hi), lab, c, ls in zip(STRATA, LABELS, [BLUE, ORANGE, GREEN, PURPLE], ["-", "--", "-.", ":"]):
        r = np.sort(d[d.k.between(lo, hi) & d.binds].ratio.to_numpy())
        y = 100 * np.arange(1, len(r) + 1) / len(r)
        ax.step(np.minimum(r, 1e6), y, where="post", color=c, ls=ls, lw=1.6, label=f"{lab} studies (n = {len(r):,})")
    ax.set_xscale("log")
    ax.set_xlim(1, 100)
    ticks = [1, 1.5, 2, 3, 5, 10, 20, 50, 100]
    ax.set_xticks(ticks, [str(t) for t in ticks])
    ax.minorticks_off()
    ax.set_ylim(0, 100)
    ax.axhline(50, color=GREY, lw=0.6)
    ax.set_xlabel("Floored ÷ unfloored interval width (log scale)")
    ax.set_ylabel("Cumulative % where the floor acts")
    ax.legend(frameon=False, loc="lower right")
    save(fig, "figure3_width_ratio.png")


def fig4():
    keys = [k for k, _, _ in STRATA]
    x = np.arange(len(keys))
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    series = [("sig_un_pct", "HKSJ, unfloored", ORANGE, ""), ("sig_fl_pct", "HKSJ, floored", BLUE, "//"),
              ("sig_wald_pct", "Wald-type", GREEN, ".."), ("sig_hb_pct", "Handbook rule", PURPLE, "xx")]
    for i, (key, lab, c, hatch) in enumerate(series):
        ax.bar(x + (i - 1.5) * 0.2, [S["by_k"][k][key] for k in keys], 0.2, color=c, label=lab,
               hatch=hatch, edgecolor="white", linewidth=0.5)
    ax.set_xticks(x, LABELS)
    ax.set_xlabel("Number of studies")
    ax.set_ylabel("95% interval excludes the null (%)")
    ax.legend(frameon=False, ncol=2, loc="upper left")
    ax.set_ylim(0, max(S["by_k"][k][s[0]] for k in keys for s in series) * 1.35)
    save(fig, "figure4_methods.png")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
    print("figures written")
