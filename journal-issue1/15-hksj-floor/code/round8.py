"""Post hoc counts added after the 12 December review (from results/analyses.csv and the simulation files).
Writes results/round8.json."""
import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
R = ROOT / "results"
a = pd.read_csv(R / "analyses.csv", low_memory=False)
e = a[a.reml_sig_un.notna() & (a.latest_version == True) & (a.overall_pooled == True)].copy()
assert len(e) == 9363
e["chg"] = (e.reml_sig_un == True) & (e.reml_sig_fl == False)
out = {}
# the Handbook-selected situation if the Wald-type interval is used for three studies as well
d = e[(e.reml_tau2 > 0) & (e.k >= 4)]
out["regime_k4"] = {"n": len(d), "changes": int(d.chg.sum()), "changes_pct": float(100 * d.chg.mean())}
# analyses whose stored weights match only a random-effects model, by whether the REML variance is above zero
r = e[e.weight_model == "random"]
out["random_weights"] = {"n": len(r), "tau_pos_n": int((r.reml_tau2 > 0).sum()), "tau_pos_changes": int(r[r.reml_tau2 > 0].chg.sum()),
                         "tau_zero_n": int((r.reml_tau2 == 0).sum()), "tau_zero_changes": int(r[r.reml_tau2 == 0].chg.sum())}
# which HKSJ variant was closer to 95% coverage, by simulation setting
s = []
for f, idx in (("simulation.csv", ["k", "tau2"]), ("simulation2.csv", ["p0", "k", "tau2"])):
    s.append(pd.read_csv(R / f).pivot_table(index=idx, columns="method", values="coverage"))
c = pd.concat([x.reset_index(drop=True) for x in s], ignore_index=True)
du, df = (c.hksj_unfloored - 95).abs(), (c.hksj_floored - 95).abs()
closer_fl = []
for x in s:
    y = x.reset_index()
    closer_fl += y[(y.hksj_floored - 95).abs() < (y.hksj_unfloored - 95).abs()][["k", "tau2"]].values.tolist()
out["coverage_closer"] = {"settings": len(c), "unfloored": int((du < df).sum()), "floored": int((df < du).sum()),
                          "normal_settings": len(s[0]), "normal_floored": int(((s[0].hksj_floored - 95).abs() < (s[0].hksj_unfloored - 95).abs()).sum()),
                          "binary_settings": len(s[1]), "binary_floored": int(((s[1].hksj_floored - 95).abs() < (s[1].hksj_unfloored - 95).abs()).sum()),
                          "floored_closer_min_k": int(min(k for k, _ in closer_fl)),
                          "unfloored_max_shortfall": float(95 - c.hksj_unfloored.min()),
                          "unfloored_min": float(c.hksj_unfloored.min()), "unfloored_max": float(c.hksj_unfloored.max()),
                          "floored_min": float(c.hksj_floored.min()), "floored_max": float(c.hksj_floored.max())}
(R / "round8.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print(json.dumps(out, indent=1))
