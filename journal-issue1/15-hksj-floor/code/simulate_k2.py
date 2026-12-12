"""POST HOC (12 December 2026, after review): the two simulations of simulate.py and simulate2.py repeated for k = 2 studies.
Same generating models, estimators and 10,000 replications; new seeds. Writes results/simulation_k2.csv."""
from pathlib import Path
import numpy as np
import pandas as pd
from simulate import reml_tau2, dl_tau2, intervals, METHODS
from simulate2 import study_stats

ROOT = Path(__file__).resolve().parent.parent
REPS, K = 10000, 2


def normal(rng, t2):
    cov = dict.fromkeys(METHODS, 0); pw = dict.fromkeys(METHODS, 0)
    for _ in range(REPS):
        v = rng.uniform(0.02, 0.2, K); y0 = rng.normal(0.0, np.sqrt(v + t2))
        for mu, store in ((0.0, cov), (0.3, pw)):
            y = y0 + mu
            iv, _q = intervals(y, v, reml_tau2(y, v), dl_tau2(y, v))
            for m in METHODS:
                lo, hi = iv[m]
                store[m] += (lo <= 0.0 <= hi) if store is cov else (not (lo <= 0.0 <= hi))
    return cov, pw, REPS, REPS, 0.0


def binary(rng, t2, p0):
    cov = dict.fromkeys(METHODS, 0); pw = dict.fromkeys(METHODS, 0); ncov = npw = disc = 0
    for _ in range(REPS):
        n = np.round(np.exp(rng.uniform(np.log(20), np.log(400), K))).astype(int)
        theta0 = rng.normal(0.0, np.sqrt(t2), K)
        for mu, store in ((0.0, cov), (0.7, pw)):
            p1 = 1 / (1 + np.exp(-(np.log(p0 / (1 - p0)) + mu + theta0)))
            a = rng.binomial(n, p1); c = rng.binomial(n, p0)
            y, v, _hz = study_stats(a, n, c, n)
            if len(y) < 2:
                disc += store is cov
                continue
            iv, _q = intervals(y, v, reml_tau2(y, v), dl_tau2(y, v))
            for m in METHODS:
                lo, hi = iv[m]
                store[m] += (lo <= mu <= hi) if store is cov else (not (lo <= 0.0 <= hi))
            if store is cov:
                ncov += 1
            else:
                npw += 1
    return cov, pw, ncov, npw, 100 * disc / REPS


def main():
    settings = [("normal", None, t2) for t2 in (0.0, 0.05, 0.2, 0.5)] + [("binary", p0, t2) for p0 in (0.02, 0.10) for t2 in (0.0, 0.1, 0.4)]
    seeds = np.random.SeedSequence(20261213).spawn(len(settings)); rows = []
    for (design, p0, t2), seed in zip(settings, seeds):
        rng = np.random.Generator(np.random.PCG64(seed))
        cov, pw, ncov, npw, disc = normal(rng, t2) if design == "normal" else binary(rng, t2, p0)
        for m in METHODS:
            c = 100 * cov[m] / ncov
            rows.append({"design": design, "p0": p0, "k": K, "tau2": t2, "method": m, "coverage": c, "mc_se": float(np.sqrt(c * (100 - c) / ncov)),
                         "power": 100 * pw[m] / npw, "pct_discarded": disc, "reps": REPS})
        print(design, p0, t2, flush=True)
    pd.DataFrame(rows).to_csv(ROOT / "results" / "simulation_k2.csv", index=False)


if __name__ == "__main__":
    main()
