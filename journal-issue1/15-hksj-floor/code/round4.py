"""Round 4 additions, from results/analyses.csv only. Writes results/round4.json."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
a = pd.read_csv(ROOT / "results" / "analyses.csv", low_memory=False)
e = a[a.reml_sig_un.notna() & (a.latest_version == True) & (a.overall_pooled == True)].copy()
assert len(e) == 9363 and e.review.nunique() == 534
e["chg"] = (e.reml_sig_un == True) & (e.reml_sig_fl == False)
e["binds"] = e.reml_q < 1 - 1e-8
out = {"n": len(e), "changes": int(e.chg.sum())}

# top-10 reviews by number of affected analyses
per = e.groupby("review").chg.agg(["sum", "size"]).sort_values("sum", ascending=False)
top = per.head(10)
out["top10_changes"] = int(top["sum"].sum())
out["top10_share_pct"] = 100 * top["sum"].sum() / e.chg.sum()
out["top10_analyses"] = int(top["size"].sum())
rest = e[~e.review.isin(top.index)]
out["lo10_n"] = len(rest); out["lo10_changes"] = int(rest.chg.sum()); out["lo10_pct"] = 100 * rest.chg.mean()
rng = np.random.default_rng(20261210)
revs = rest.review.unique(); g = {r: d.chg.to_numpy() for r, d in rest.groupby("review")}
bs = []
for _ in range(2000):
    s = rng.choice(revs, len(revs)); c = np.concatenate([g[r] for r in s]); bs.append(100 * c.mean())
out["lo10_ci"] = [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]

# random one analysis per review, averaged over 2000 draws; cluster-weighted (mean of within-review %)
gg = {r: d.chg.to_numpy() for r, d in e.groupby("review")}
rng = np.random.default_rng(20261210)
draws = [100 * np.mean([rng.choice(v) for v in gg.values()]) for _ in range(2000)]
out["random_one_per_review_mean_pct"] = float(np.mean(draws))
out["random_one_per_review_draw_range"] = [float(np.percentile(draws, 2.5)), float(np.percentile(draws, 97.5))]
out["mean_within_review_pct"] = float(100 * np.mean([v.mean() for v in gg.values()]))

# boundary closeness among changed analyses
c = e[e.chg & (e.reml_h_un > 0)].copy()
t = stats.t.ppf(0.975, c.k - 1)
c["p_un"] = 2 * stats.t.sf(np.abs(c.reml_mu) / (c.reml_h_un / t), c.k - 1)
c["p_fl"] = 2 * stats.t.sf(np.abs(c.reml_mu) / (c.reml_h_fl / t), c.k - 1)
out["boundary_n_finite"] = len(c)
out["boundary_zero_width_changed"] = int((e.chg & ~(e.reml_h_un > 0)).sum())
q = lambda s: [float(s.quantile(x)) for x in (.25, .5, .75)]
out["p_unfloored_quartiles"] = q(c.p_un); out["p_floored_quartiles"] = q(c.p_fl)
for lim in (0.01, 0.05):
    out[f"unfloored_p_gt_{lim}"] = int((c.p_un > lim).sum())
for lim in (0.10, 0.20, 0.50):
    out[f"floored_p_lt_{lim}"] = int((c.p_fl < lim).sum())
out["unfloored_p_between_.01_.05"] = int(((c.p_un > .01) & (c.p_un <= .05)).sum())
# among all unfloored-significant analyses: proportion with p in (.01,.05]
u = e[e.reml_sig_un == True & (e.reml_h_un > 0)].copy()
u = u[u.reml_h_un > 0]
tu = stats.t.ppf(0.975, u.k - 1)
u["p_un"] = 2 * stats.t.sf(np.abs(u.reml_mu) / (u.reml_h_un / tu), u.k - 1)
out["unfloored_sig_finite_n"] = len(u); out["unfloored_sig_p_between_.01_.05"] = int(((u.p_un > .01)).sum())

# width ratio treatment of infinite ratios
b = e[e.binds]
r = b.reml_h_fl / b.reml_h_un.replace(0, np.nan)
r = r.fillna(np.inf)
out["bind_n"] = len(b); out["bind_infinite"] = int(np.isinf(r).sum())
out["bind_median_ratio_inf_kept"] = float(np.median(r)); out["bind_median_ratio_inf_dropped"] = float(np.median(r[np.isfinite(r)]))
rc = e[e.chg]; rr = (rc.reml_h_fl / rc.reml_h_un.replace(0, np.nan)).fillna(np.inf)
out["chg_median_ratio_inf_kept"] = float(np.median(rr)); out["chg_median_ratio_inf_dropped"] = float(np.median(rr[np.isfinite(rr)]))
out["chg_infinite"] = int(np.isinf(rr).sum())
# share of floor-acting that have tau2 == 0
out["binds_tau0_share_pct"] = float(100 * (b.reml_tau2 == 0).mean())
out["tau0_binds_pct"] = float(100 * e[e.reml_tau2 == 0].binds.mean())
(ROOT / "results" / "round4.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print(json.dumps(out, indent=1))
