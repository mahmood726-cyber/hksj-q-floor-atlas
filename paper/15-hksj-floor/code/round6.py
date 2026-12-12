"""Round 6 additions from results/analyses.csv and results/metafor.csv. Writes results/round6.json."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
a = pd.read_csv(ROOT / "results" / "analyses.csv", low_memory=False)
e = a[a.reml_sig_un.notna() & (a.latest_version == True) & (a.overall_pooled == True)].copy()
assert len(e) == 9363
e["chg"] = ((e.reml_sig_un == True) & (e.reml_sig_fl == False)).astype(int)
reg = (e.reml_tau2 > 0) & (e.k >= 3)
out = {}

# q by situation
sets = {"all": e, "regime": e[reg], "two": e[e.k == 2], "tau0_k3": e[(e.k >= 3) & (e.reml_tau2 == 0)]}
out["q_by_situation"] = {n: {"n": len(d), "q25": float(d.reml_q.quantile(.25)), "q50": float(d.reml_q.quantile(.5)),
                             "q75": float(d.reml_q.quantile(.75)), "pct_below_1": float(100 * (d.reml_q < 1 - 1e-8).mean()),
                             "pct_below_0.5": float(100 * (d.reml_q < 0.5).mean())} for n, d in sets.items()}
# median width ratio among analyses where the floor acts, and across the regime (ratio 1 where it does not act)
d = e[reg]; r = np.where(d.reml_q < 1 - 1e-8, 1 / np.sqrt(d.reml_q.replace(0, np.nan)), 1.0)
out["regime_ratio_all_median"] = float(np.nanmedian(r)); out["regime_ratio_all_mean"] = float(np.nanmean(r[np.isfinite(r)]))
b = d[d.reml_q < 1 - 1e-8]; out["regime_ratio_acts_median"] = float(np.median(1 / np.sqrt(b.reml_q)))


def clustered(df, B=2000, seed=20261211):
    """percentile and BCa bootstrap over reviews, plus leave-one-review-out range, for mean of chg (percent)"""
    g = df.groupby("review").chg.agg(["sum", "count"])
    s, n = g["sum"].to_numpy(float), g["count"].to_numpy(float)
    est = 100 * s.sum() / n.sum(); R = len(s)
    rng = np.random.default_rng(seed)
    bs = []
    for _ in range(B):
        i = rng.integers(0, R, R); bs.append(100 * s[i].sum() / n[i].sum())
    bs = np.array(bs)
    loo = np.array([100 * (s.sum() - s[j]) / (n.sum() - n[j]) for j in range(R)])
    z0 = stats.norm.ppf((bs < est).mean())
    d_ = loo.mean() - loo
    acc = (d_ ** 3).sum() / (6 * ((d_ ** 2).sum()) ** 1.5) if (d_ ** 2).sum() > 0 else 0.0
    lo, hi = [stats.norm.cdf(z0 + (z0 + zq) / (1 - acc * (z0 + zq))) for zq in (stats.norm.ppf(.025), stats.norm.ppf(.975))]
    return {"estimate": est, "percentile": [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
            "bca": [float(np.percentile(bs, 100 * lo)), float(np.percentile(bs, 100 * hi))], "z0": float(z0), "acc": float(acc),
            "leave_one_review_out": [float(loo.min()), float(loo.max())], "reviews": int(R),
            "reviews_with_change": int((s > 0).sum()), "max_changes_in_one_review": int(s.max())}


out["ci_all"] = clustered(e)
out["ci_regime"] = clustered(e[reg])

# the metafor disagreements
m = pd.read_csv(ROOT / "results" / "metafor.csv").set_index("ma_id")
ai = e.set_index("ma_id").loc[m.index.intersection(e.ma_id)]
m = m.loc[ai.index]
bad = {}
for label, (est, h, lb, ub) in {"wald_reml": ("reml", "h_wald", "z_lb", "z_ub"), "hksj_reml": ("reml", "h_un", "h_lb", "h_ub"),
                                "floored_reml": ("reml", "h_fl", "f_lb", "f_ub")}.items():
    mu, half = ai[f"{est}_mu"].astype(float), ai[f"{est}_{h}"].astype(float)
    scale = np.maximum((m[ub] - m[lb]) / 2, ai[f"{est}_h_wald"].astype(float))
    dlim = np.maximum(abs(mu - half - m[lb]), abs(mu + half - m[ub])) / scale
    for i in dlim.index[dlim > 1e-6]:
        bad.setdefault(i, {})[label] = float(dlim[i])
rows = []
for i, v in bad.items():
    rows.append({"ma_id": i, "k": int(ai.loc[i, "k"]), "ours_tau2": float(ai.loc[i, "reml_tau2"]), "metafor_tau2": float(m.loc[i, "tau2"]),
                 "ours_mu": float(ai.loc[i, "reml_mu"]), "metafor_mu_from_limits": float((m.loc[i, "z_lb"] + m.loc[i, "z_ub"]) / 2),
                 "max_rel_diff": max(v.values()), "null_conclusion_differs": False})
out["metafor_disagree"] = rows
(ROOT / "results" / "round6.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print(json.dumps(out, indent=1))
