"""Known-truth simulation (see SIMULATION_PLAN.md). Usage: python simulate.py [--check] ; writes results/simulation.csv"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import optimize, stats

ROOT = Path(__file__).resolve().parent.parent
Z = stats.norm.ppf(0.975)


def reml_tau2(y, v):
    k = len(y)

    def score(t):
        w = 1 / (v + t); sw = w.sum(); mu = (w * y).sum() / sw
        return 0.5 * ((w ** 2 * (y - mu) ** 2).sum() - sw + (w ** 2).sum() / sw)
    if score(0.0) <= 0:
        return 0.0
    hi = max(1.0, 10 * np.var(y)) + 1
    while score(hi) > 0:
        hi *= 10
    return optimize.brentq(score, 0.0, hi, xtol=1e-12, rtol=1e-12)


def dl_tau2(y, v):
    w = 1 / v; mu = (w * y).sum() / w.sum(); Q = (w * (y - mu) ** 2).sum()
    return max(0.0, (Q - (len(y) - 1)) / (w.sum() - (w ** 2).sum() / w.sum()))


def intervals(y, v, t2_reml, t2_dl):
    """Return dict method -> (lo, hi) and q for the REML fit."""
    k = len(y); out = {}
    for name, t2 in (("reml", t2_reml), ("dl", t2_dl)):
        w = 1 / (v + t2); sw = w.sum(); mu = (w * y).sum() / sw; h = Z / np.sqrt(sw)
        out[f"wald_{name}"] = (mu - h, mu + h)
        if name == "reml":
            q = (w * (y - mu) ** 2).sum() / (k - 1); t = stats.t.ppf(0.975, k - 1)
            out["hksj_unfloored"] = (mu - t * np.sqrt(q / sw), mu + t * np.sqrt(q / sw))
            qf = max(1.0, q)
            out["hksj_floored"] = (mu - t * np.sqrt(qf / sw), mu + t * np.sqrt(qf / sw))
            qq = q
    return out, qq


METHODS = ["wald_reml", "wald_dl", "hksj_unfloored", "hksj_floored"]


def check():
    toys = {"A_q_0.004": ([0.30, 0.31, 0.29, 0.32], [0.04, 0.05, 0.03, 0.06]),
            "B_q_1.23": ([0.10, 0.55, 0.30, 0.78, 0.05], [0.05, 0.08, 0.04, 0.10, 0.06]),
            "C_q_0.38": ([0.20, 0.45, 0.30, 0.55], [0.05, 0.07, 0.06, 0.08])}
    res = {}
    for n, (y, v) in toys.items():
        y = np.array(y); v = np.array(v); t2 = reml_tau2(y, v)
        iv, q = intervals(y, v, t2, dl_tau2(y, v))
        res[n] = {"tau2": t2, "q": q, **{m: iv[m] for m in METHODS}}
    return res


def main():
    if "--check" in sys.argv:
        import json
        print(json.dumps(check(), indent=1)); return
    ks, t2s, reps = (3, 5, 10, 20), (0.0, 0.05, 0.2, 0.5), 10000
    seeds = np.random.SeedSequence(20261211).spawn(len(ks) * len(t2s))
    rows = []; i = 0
    for k in ks:
        for t2 in t2s:
            rng = np.random.Generator(np.random.PCG64(seeds[i])); i += 1
            cov = {m: 0 for m in METHODS}; pw = {m: 0 for m in METHODS}; wd = {m: [] for m in METHODS}
            qlt1 = tau0 = 0
            for _ in range(reps):
                v = rng.uniform(0.02, 0.2, k); y0 = rng.normal(0.0, np.sqrt(v + t2))
                for mu_true, store in ((0.0, cov), (0.3, pw)):
                    y = y0 + mu_true
                    tr = reml_tau2(y, v); td = dl_tau2(y, v)
                    iv, q = intervals(y, v, tr, td)
                    for m in METHODS:
                        lo, hi = iv[m]
                        if store is cov:
                            store[m] += (lo <= 0.0 <= hi)  # true mu = 0
                        else:
                            store[m] += not (lo <= 0.0 <= hi)  # reject null when mu = 0.3
                        if store is cov: wd[m].append(hi - lo)
                    if store is cov:
                        qlt1 += q < 1 - 1e-8; tau0 += tr == 0.0
            base = np.median(wd["wald_reml"])
            for m in METHODS:
                c = 100 * cov[m] / reps
                rows.append({"k": k, "tau2": t2, "method": m, "coverage": c, "mc_se": float(np.sqrt(c * (100 - c) / reps)),
                             "power_mu0.3": 100 * pw[m] / reps, "median_width_rel_wald_reml": float(np.median(wd[m]) / base),
                             "pct_q_below_1": 100 * qlt1 / reps, "pct_tau2_zero": 100 * tau0 / reps, "reps": reps})
    pd.DataFrame(rows).to_csv(ROOT / "results" / "simulation.csv", index=False)
    print("written", len(rows))


if __name__ == "__main__":
    main()
