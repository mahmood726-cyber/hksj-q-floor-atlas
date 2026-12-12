"""Figure 2 of the main text: how often the floor changes the conclusion about the null, by situation."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
T = json.loads((ROOT / "results" / "round5.json").read_text(encoding="utf-8"))["table2"]
labels = ["All meta-analyses", "Handbook text selects HKSJ\n(variance above zero,\n3 or more studies)", "Two studies", "3 or more studies,\nvariance estimated as zero"]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(figsize=(7, 4))
cols = ["#555555", "#0072B2", "#D55E00", "#D55E00"]
for i, (r, lab, c) in enumerate(zip(T, labels, cols)):
    ax.bar(i, r["changes_pct"], color=c, width=0.6)
    ax.errorbar(i, r["changes_pct"], yerr=[[r["changes_pct"] - r["ci"][0]], [r["ci"][1] - r["changes_pct"]]], color="black", capsize=4, lw=1)
    ax.text(i, r["ci"][1] + 0.5, f"{r['changes_pct']:.1f}%\n({r['changes']} of {r['n']:,})", ha="center", va="bottom", fontsize=8)
ax.set_xticks(range(4)); ax.set_xticklabels(labels, fontsize=8)
ax.set_ylabel("Conclusion about the null changed by the floor (%)")
ax.set_ylim(0, max(r["ci"][1] for r in T) + 5)
fig.savefig(ROOT / "figures" / "figure2_regime.png", dpi=400, bbox_inches="tight", facecolor="white")
