"""POST HOC (17 December 2026, after review; SIMULATION_PLAN_3.md): one large study among small ones.
Normal effects; within-study variance 0.02 for one study and 0.2 for the others. Writes results/simulation_unbalanced.csv."""
from pathlib import Path
import numpy as np
import pandas as pd
from simulate import reml_tau2, dl_tau2, intervals, METHODS

ROOT = Path(__file__).resolve().parent.parent
REPS = 10000


def main():
    settings = [(k, t2) for k in (3, 5, 10, 20) for t2 in (0.0, 0.05, 0.2, 0.5)]
    seeds = np.random.SeedSequence(20261217).spawn(len(settings)); rows = []
    for (k, t2), seed in zip(settings, seeds):
        rng = np.random.Generator(np.random.PCG64(seed))
        v = np.full(k, 0.2); v[0] = 0.02
        cov = dict.fromkeys(METHODS, 0); pw = dict.fromkeys(METHODS, 0)
        for _ in range(REPS):
            y0 = rng.normal(0.0, np.sqrt(v + t2))
            for mu, store in ((0.0, cov), (0.3, pw)):
                y = y0 + mu
                iv, _q = intervals(y, v, reml_tau2(y, v), dl_tau2(y, v))
                for m in METHODS:
                    lo, hi = iv[m]
                    store[m] += (lo <= 0.0 <= hi) if store is cov else (not (lo <= 0.0 <= hi))
        for m in METHODS:
            c = 100 * cov[m] / REPS
            rows.append({"k": k, "tau2": t2, "method": m, "coverage": c, "mc_se": float(np.sqrt(c * (100 - c) / REPS)),
                         "power": 100 * pw[m] / REPS, "reps": REPS})
        print(k, t2, flush=True)
    pd.DataFrame(rows).to_csv(ROOT / "results" / "simulation_unbalanced.csv", index=False)


if __name__ == "__main__":
    main()
