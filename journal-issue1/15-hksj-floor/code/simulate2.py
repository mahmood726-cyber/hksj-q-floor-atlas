"""Binary-outcome simulation (see SIMULATION_PLAN_2.md). Writes results/simulation2.csv"""
from pathlib import Path
import numpy as np
import pandas as pd
from simulate import reml_tau2, dl_tau2, intervals, METHODS

ROOT = Path(__file__).resolve().parent.parent


def study_stats(a, n1, c, n0):
    b, d = n1 - a, n0 - c
    keep = ~(((a == 0) & (c == 0)) | ((b == 0) & (d == 0)))
    a, b, c, d = a[keep], b[keep], c[keep], d[keep]
    z = (a == 0) | (b == 0) | (c == 0) | (d == 0)
    add = np.where(z, 0.5, 0.0)
    a, b, c, d = a + add, b + add, c + add, d + add
    return np.log(a * d / (b * c)), 1 / a + 1 / b + 1 / c + 1 / d, bool(z.any())


def main():
    ks, t2s, risks, reps = (3, 5, 10), (0.0, 0.1, 0.4), (0.10, 0.02), 10000
    seeds = np.random.SeedSequence(20261212).spawn(len(ks) * len(t2s) * len(risks))
    rows = []; i = 0
    for k in ks:
        for t2 in t2s:
            for p0 in risks:
                rng = np.random.Generator(np.random.PCG64(seeds[i])); i += 1
                cov = dict.fromkeys(METHODS, 0); pw = dict.fromkeys(METHODS, 0); ncov = npw = 0
                zc = disc = ql = t0 = 0
                for _ in range(reps):
                    n = np.round(np.exp(rng.uniform(np.log(20), np.log(400), k))).astype(int)
                    theta0 = rng.normal(0.0, np.sqrt(t2), k)
                    for mu, store in ((0.0, cov), (0.7, pw)):
                        th = mu + theta0
                        p1 = 1 / (1 + np.exp(-(np.log(p0 / (1 - p0)) + th)))
                        a = rng.binomial(n, p1); c = rng.binomial(n, p0)
                        y, v, hz = study_stats(a, n, c, n)
                        if len(y) < 2:
                            if store is cov: disc += 1
                            continue
                        tr = reml_tau2(y, v); td = dl_tau2(y, v)
                        iv, q = intervals(y, v, tr, td)
                        for m in METHODS:
                            lo, hi = iv[m]
                            store[m] += (lo <= mu <= hi) if store is cov else (not (lo <= 0.0 <= hi))
                        if store is cov:
                            ncov += 1; zc += hz; ql += q < 1 - 1e-8; t0 += tr == 0.0
                        else:
                            npw += 1
                for m in METHODS:
                    c_ = 100 * cov[m] / ncov
                    rows.append({"k": k, "tau2": t2, "p0": p0, "method": m, "coverage": c_, "mc_se": float(np.sqrt(c_ * (100 - c_) / ncov)),
                                 "power_mu0.7": 100 * pw[m] / npw, "pct_zero_cell": 100 * zc / ncov, "pct_discarded": 100 * disc / reps,
                                 "pct_q_below_1": 100 * ql / ncov, "pct_tau2_zero": 100 * t0 / ncov, "reps": reps})
    pd.DataFrame(rows).to_csv(ROOT / "results" / "simulation2.csv", index=False)
    print("written", len(rows))


if __name__ == "__main__":
    main()
