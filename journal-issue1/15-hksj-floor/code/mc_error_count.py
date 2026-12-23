"""POST HOC (17 December 2026, after review): in how many of the 34 settings does the difference in distance from 95%
coverage between unfloored and floored HKSJ exceed its Monte Carlo error?

Both intervals are computed on the same replications and the floored one contains the unfloored one, so the joint
distribution follows from the two coverages. Writes results/mc_error.json."""
import json, math
from pathlib import Path
import pandas as pd

R = Path(__file__).resolve().parent.parent / "results"
rows = []
for f, keys in (("simulation.csv", ["k", "tau2"]), ("simulation2.csv", ["p0", "k", "tau2"])):
    d = pd.read_csv(R / f)
    for key, g in d.groupby(keys):
        g = g.set_index("method"); u, fl = g.loc["hksj_unfloored", "coverage"] / 100, g.loc["hksj_floored", "coverage"] / 100
        n = int(g.loc["hksj_unfloored", "reps"] if "reps" in g else 10000)
        if "pct_discarded" in g:
            n = int(round(n * (1 - g.loc["hksj_unfloored", "pct_discarded"] / 100)))
        assert fl >= u - 1e-12
        diff = abs(fl - 0.95) - abs(u - 0.95)   # positive: unfloored closer
        if u <= 0.95 <= fl:   # opposite sides: diff = I_u + I_f - 1.9
            var = u * (1 - u) + fl * (1 - fl) + 2 * u * (1 - fl)
        else:                 # same side: diff = +/-(I_f - I_u)
            var = (fl - u) * (1 - (fl - u))
        se = math.sqrt(var / n)
        rows.append(dict(diff_pts=100 * diff, se_pts=100 * se, closer="unfloored" if diff > 0 else "floored" if diff < 0 else "tie",
                         beyond=abs(diff) > 1.96 * se))
t = pd.DataFrame(rows)
out = {"settings": len(t)}
for c in ("unfloored", "floored"):
    g = t[t.closer == c]
    out[c] = dict(closer=int(len(g)), beyond_mc_error=int(g.beyond.sum()), within=int((~g.beyond).sum()))
out["ties"] = int((t.closer == "tie").sum())
json.dump(out, open(R / "mc_error.json", "w"), indent=1); print(out)

# one large study among small ones (SIMULATION_PLAN_3.md): reported apart from the 34 settings
d = pd.read_csv(R / "simulation_unbalanced.csv")
c = d.pivot_table(index=["k", "tau2"], columns="method", values="coverage").reset_index()
du, df_ = (c.hksj_unfloored - 95).abs(), (c.hksj_floored - 95).abs()
pos = c.tau2 > 0
u = {"settings": len(c), "floored_closer": int((df_ < du - 1e-9).sum()), "unfloored_closer": int((du < df_ - 1e-9).sum()),
     "tau_pos_settings": int(pos.sum()), "tau_pos_floored_closer": int((df_[pos] < du[pos] - 1e-9).sum()),
     "tau0_unfloored_closer": int((du[~pos] < df_[~pos] - 1e-9).sum()), "tau0_settings": int((~pos).sum())}
for m in ("hksj_unfloored", "hksj_floored", "wald_reml"):
    u[m] = [float(c[m].min()), float(c[m].max())]
json.dump(u, open(R / "unbalanced_summary.json", "w"), indent=1); print(u)
