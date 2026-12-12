"""Compare the Python results with metafor (results/metafor.csv)."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from summarise import load

RES = Path(__file__).resolve().parent.parent / "results"


def main():
    a = load().set_index("ma_id")
    m = pd.read_csv(RES / "metafor.csv").set_index("ma_id")
    a = a.loc[m.index]
    out = {"fitted": len(m)}
    pairs = {  # label: (estimator, half-width column, metafor lower, metafor upper, metafor tau2)
        "wald_reml": ("reml", "h_wald", "z_lb", "z_ub", "tau2"),
        "hksj_reml": ("reml", "h_un", "h_lb", "h_ub", "tau2"),
        "floored_reml": ("reml", "h_fl", "f_lb", "f_ub", "tau2"),
        "hksj_dl": ("dl", "h_un", "dl_lb", "dl_ub", "dl_tau2"),
        "hksj_pm": ("pm", "h_un", "pm_lb", "pm_ub", "pm_tau2"),
    }
    for label, (est, h, lb, ub, t2) in pairs.items():
        mu, half = a[f"{est}_mu"].astype(float), a[f"{est}_{h}"].astype(float)
        ok = m[lb].notna()
        scale = np.maximum((m[ub] - m[lb]) / 2, a[f"{est}_h_wald"].astype(float))
        dlim = np.maximum(abs(mu - half - m[lb]), abs(mu + half - m[ub])) / scale
        ref_sig = (m[lb] > 1e-12) | (m[ub] < -1e-12)
        our = (abs(mu) - half) > 1e-12
        bad = ok & ((dlim > 1e-4) | dlim.isna())
        out[label] = {
            "compared": int(ok.sum()), "metafor_failed": int((~ok).sum()),
            "limits_within_1e-6": int((ok & (dlim <= 1e-6)).sum()),
            "limits_within_1e-4": int((ok & (dlim <= 1e-4)).sum()),
            "differ_more": int(bad.sum()),
            "null_conclusion_differs": int((ok & (ref_sig != our)).sum()),
            "max_relative_difference": float(dlim[ok].max()),
            "differing_ids": list(m.index[bad])[:15],
        }
    # primary outcome computed from metafor alone
    ok = m.h_lb.notna() & m.f_lb.notna()
    su = (m.h_lb > 1e-12) | (m.h_ub < -1e-12)
    sf = (m.f_lb > 1e-12) | (m.f_ub < -1e-12)
    out["primary_from_metafor"] = {"n": int(ok.sum()), "changes": int((ok & su & ~sf).sum())}
    (RES / "metafor_comparison.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
