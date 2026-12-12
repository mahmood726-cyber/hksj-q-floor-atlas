"""Round 5 additions from results/analyses.csv: the Handbook-selected regime (REML variance above zero and 3 or more
studies) under other variance estimators, by number of studies, and restricted to analyses whose stored weights match a
standard model. Writes results/round5.json."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
a = pd.read_csv(ROOT / "results" / "analyses.csv", low_memory=False)
e = a[a.reml_sig_un.notna() & (a.latest_version == True) & (a.overall_pooled == True)].copy()
assert len(e) == 9363


def boot(df, col, seed=20261210, B=2000):
    g = {r: d[col].to_numpy() for r, d in df.groupby("review")}
    revs = np.array(list(g)); rng = np.random.default_rng(seed); out = []
    for _ in range(B):
        c = np.concatenate([g[r] for r in rng.choice(revs, len(revs))]); out.append(100 * c.mean())
    return [float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5))]


def regime(df, pre, label):
    d = df[(df[pre + "_tau2"] > 0) & (df.k >= 3)].copy()
    d["chg"] = (d[pre + "_sig_un"] == True) & (d[pre + "_sig_fl"] == False)
    d["binds"] = d[pre + "_q"] < 1 - 1e-8
    r = {"label": label, "n": len(d), "reviews": int(d.review.nunique()), "changes": int(d.chg.sum()),
         "changes_pct": float(100 * d.chg.mean()), "changes_ci": boot(d, "chg"), "binds_pct": float(100 * d.binds.mean()),
         "sig_un": int((d[pre + "_sig_un"] == True).sum()), "sig_fl": int((d[pre + "_sig_fl"] == True).sum())}
    b = d[d.binds]
    rat = (b[pre + "_h_fl"] / b[pre + "_h_un"].replace(0, np.nan)).fillna(np.inf)
    if len(rat):
        r["ratio_median"] = float(np.quantile(rat, .5, method="inverted_cdf"))
        r["ratio_iqr"] = [float(np.quantile(rat, q, method="inverted_cdf")) for q in (.25, .75)]
    else:
        r["ratio_median"] = None; r["ratio_iqr"] = None
    return r, d


out = {}
out["reml"], dr = regime(e, "reml", "REML (main)")
out["dl"], _ = regime(e, "dl", "DerSimonian-Laird")
out["pm"], _ = regime(e, "pm", "Paule-Mandel")
# by k within the REML regime
byk = {}
for lab, lo, hi in (("3-4", 3, 4), ("5-9", 5, 9), (">=10", 10, 10 ** 6)):
    d = dr[(dr.k >= lo) & (dr.k <= hi)]
    byk[lab] = {"n": len(d), "changes": int(d.chg.sum()), "changes_pct": float(100 * d.chg.mean()), "binds_pct": float(100 * d.binds.mean())}
out["reml_by_k"] = byk
# by data type
bydt = {}
for lab, d in dr.groupby("dtype"):
    bydt[lab] = {"n": len(d), "changes": int(d.chg.sum()), "changes_pct": float(100 * d.chg.mean())}
out["reml_by_dtype"] = bydt
# restricted to analyses whose stored weights match a standard model
print(e.weight_model.value_counts(dropna=False).to_dict())
m = e[e.weight_model.isin(["random", "both", "fixed"])].copy()
out["matched_weights_n"] = len(m)
m["chg"] = (m.reml_sig_un == True) & (m.reml_sig_fl == False)
out["matched_all"] = {"n": len(m), "changes": int(m.chg.sum()), "changes_pct": float(100 * m.chg.mean()), "ci": boot(m, "chg")}
out["matched_regime"], _ = regime(m, "reml", "REML, matched weights only")
u = e[e.weight_model == "unmatched"].copy(); u["chg"] = (u.reml_sig_un == True) & (u.reml_sig_fl == False)
out["unmatched_all"] = {"n": len(u), "changes": int(u.chg.sum()), "changes_pct": float(100 * u.chg.mean())}
# the regime changed analyses: boundary p-values
c = dr[dr.chg & (dr.reml_h_un > 0)].copy()
t = stats.t.ppf(0.975, c.k - 1)
c["p_fl"] = 2 * stats.t.sf(np.abs(c.reml_mu) / (c.reml_h_fl / t), c.k - 1)
c["p_un"] = 2 * stats.t.sf(np.abs(c.reml_mu) / (c.reml_h_un / t), c.k - 1)
out["regime_changed_p"] = {"n": len(c), "p_un_median": float(c.p_un.median()), "p_fl_median": float(c.p_fl.median()),
                           "p_fl_lt_0.10": int((c.p_fl < .10).sum())}
# "all analyses" context numbers, cluster-weighted
e["chg"] = (e.reml_sig_un == True) & (e.reml_sig_fl == False)
out["all_changes_pct"] = float(100 * e.chg.mean())
# analyses outside the regime
o = e[~((e.reml_tau2 > 0) & (e.k >= 3))]
out["outside"] = {"n": len(o), "changes": int(o.chg.sum()), "changes_pct": float(100 * o.chg.mean()),
                  "k2": int((o.k == 2).sum()), "tau0_k3plus": int(((o.reml_tau2 == 0) & (o.k >= 3)).sum()),
                  "tau_pos_k2": int(((o.reml_tau2 > 0) & (o.k == 2)).sum())}
e["chg"] = (e.reml_sig_un == True) & (e.reml_sig_fl == False)
# condensed Table 2 / Figure 2 rows: a partition of all analyses
def row(label, d):
    d = d.copy(); b = d[d.reml_q < 1 - 1e-8]
    rat = (b.reml_h_fl / b.reml_h_un.replace(0, np.nan)).fillna(np.inf)
    return {"label": label, "n": len(d), "reviews": int(d.review.nunique()), "binds": len(b), "binds_pct": float(100 * len(b) / len(d)),
            "ratio_q25": float(np.quantile(rat, .25, method="inverted_cdf")), "ratio_q50": float(np.quantile(rat, .5, method="inverted_cdf")),
            "ratio_q75": float(np.quantile(rat, .75, method="inverted_cdf")),
            "sig_un": int((d.reml_sig_un == True).sum()), "sig_fl": int((d.reml_sig_fl == True).sum()),
            "changes": int(d.chg.sum()), "changes_pct": float(100 * d.chg.mean()), "ci": boot(d, "chg")}
reg = (e.reml_tau2 > 0) & (e.k >= 3)
out["table2"] = [row("All meta-analyses", e), row("Handbook text selects HKSJ (variance above zero, 3 or more studies)", e[reg]),
                 row("Two studies", e[e.k == 2]), row("3 or more studies, variance estimated as zero", e[(e.k >= 3) & (e.reml_tau2 == 0)])]
assert sum(r["n"] for r in out["table2"][1:]) == 9363
(ROOT / "results" / "round5.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print(json.dumps(out, indent=1))
