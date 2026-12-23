"""Post hoc (22 Dec 2026): effect of excluding analyses without a single overall pooled estimate.

Reads results/analyses.csv only. Writes results/exclusion_sensitivity.json.
Same refit (REML; unfloored vs floored HKSJ) applied to the identified, k>=2, non-O-E analyses of the latest
review versions that the main analysis excluded because the review shows no single overall estimate.
"""
import json
from pathlib import Path
import pandas as pd

R = Path(__file__).resolve().parent.parent / "results"
d = pd.read_csv(R / "analyses.csv", low_memory=False)
base = d[d.latest_version == True]
ok = (base.oe_data == False) & (base.identified == True) & (base.k >= 2)


def rate(x):
    ch = int(((x.reml_sig_un == True) & (x.reml_sig_fl == False)).sum())
    n = len(x)
    return {"n": n, "reviews": int(x.review.nunique()), "sig_un": int((x.reml_sig_un == True).sum()),
            "changes": ch, "changes_pct": round(100 * ch / n, 2) if n else None}


out = {
    "latest_version_n": len(base),
    "no_single_overall_estimate_n": int((base.overall_pooled == False).sum()),
    "oe_data_n": int((base.oe_data == True).sum()),
    "oe_data_and_overall_pooled_n": int(((base.oe_data == True) & (base.overall_pooled == True)).sum()),
    "main": rate(base[ok & (base.overall_pooled == True)]),
    "excluded_no_single_estimate": rate(base[ok & (base.overall_pooled == False)]),
    "combined": rate(base[ok]),
}
assert out["main"]["n"] > 0 and out["excluded_no_single_estimate"]["n"] > 0
(R / "exclusion_sensitivity.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
print(json.dumps(out, indent=2))
