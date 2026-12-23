"""POST HOC (17 December 2026, after review; SIMULATION_PLAN_4.md): RevMan's documented decision rule in the two planned
designs, on the same simulated data sets (same seeds). No Cochrane data. Writes results/simulation_rule.csv."""
from pathlib import Path
import numpy as np
import pandas as pd
from simulate import reml_tau2, dl_tau2, intervals
from simulate2 import study_stats

ROOT = Path(__file__).resolve().parent.parent
REPS = 10000


def run(rng, draw, mu_alt):
    """Coverage and power (%) of the rule, unfloored and floored HKSJ; % of null data sets where the rule used Wald."""
    names = ("rule", "hksj_unfloored", "hksj_floored")
    cov = dict.fromkeys(names, 0); pw = dict.fromkeys(names, 0); n = [0, 0]; used_wald = 0
    for _ in range(REPS):
        for i, (y, v, mu) in enumerate(draw(rng, mu_alt)):   # i = 0: coverage data set; i = 1: power data set
            if len(y) < 2:
                continue
            n[i] += 1
            tr = reml_tau2(y, v)
            iv, _q = intervals(y, v, tr, dl_tau2(y, v))
            wald = tr == 0.0 or len(y) == 2
            iv["rule"] = iv["wald_reml"] if wald else iv["hksj_unfloored"]
            if i == 0:
                used_wald += wald
            for m in names:
                lo, hi = iv[m]
                if i == 0:
                    cov[m] += lo <= mu <= hi
                else:
                    pw[m] += not (lo <= 0.0 <= hi)
    return {m: (100 * cov[m] / n[0], 100 * pw[m] / n[1]) for m in names}, 100 * used_wald / n[0]


def normal(k, t2):
    def draw(rng, mu_alt):
        v = rng.uniform(0.02, 0.2, k); y0 = rng.normal(0.0, np.sqrt(v + t2))
        return [(y0 + 0.0, v, 0.0), (y0 + mu_alt, v, mu_alt)]
    return draw


def binary(k, t2, p0):
    def draw(rng, mu_alt):
        n = np.round(np.exp(rng.uniform(np.log(20), np.log(400), k))).astype(int)
        theta0 = rng.normal(0.0, np.sqrt(t2), k)
        out = []
        for mu in (0.0, mu_alt):
            p1 = 1 / (1 + np.exp(-(np.log(p0 / (1 - p0)) + mu + theta0)))
            a = rng.binomial(n, p1); c = rng.binomial(n, p0)
            y, v, _ = study_stats(a, n, c, n)
            out.append((y, v, mu))
        return out
    return draw


def main():
    rows = []
    s1 = [(k, t2) for k in (3, 5, 10, 20) for t2 in (0.0, 0.05, 0.2, 0.5)]
    s2 = [(k, t2, p0) for k in (3, 5, 10) for t2 in (0.0, 0.1, 0.4) for p0 in (0.10, 0.02)]
    saved1 = pd.read_csv(ROOT / "results" / "simulation.csv").set_index(["k", "tau2", "method"])
    saved2 = pd.read_csv(ROOT / "results" / "simulation2.csv").set_index(["p0", "k", "tau2", "method"])
    jobs = [("normal", k, t2, None, normal(k, t2), 0.3, s) for (k, t2), s in zip(s1, np.random.SeedSequence(20261211).spawn(len(s1)))]
    jobs += [("binary", k, t2, p0, binary(k, t2, p0), 0.7, s) for (k, t2, p0), s in zip(s2, np.random.SeedSequence(20261212).spawn(len(s2)))]
    for design, k, t2, p0, draw, mu_alt, seed in jobs:
        res, pct_wald = run(np.random.Generator(np.random.PCG64(seed)), draw, mu_alt)
        for m in ("hksj_unfloored", "hksj_floored"):
            old = saved1.loc[(k, t2, m)] if design == "normal" else saved2.loc[(p0, k, t2, m)]
            assert abs(old["coverage"] - res[m][0]) < 1e-9, (design, k, t2, p0, m, old["coverage"], res[m][0])
        c = res["rule"][0]
        rows.append({"design": design, "p0": p0, "k": k, "tau2": t2, "coverage": c, "mc_se": float(np.sqrt(c * (100 - c) / REPS)),
                     "power": res["rule"][1], "pct_wald_used": pct_wald, "reps": REPS})
        print(design, k, t2, p0, round(c, 2), flush=True)
    pd.DataFrame(rows).to_csv(ROOT / "results" / "simulation_rule.csv", index=False)


if __name__ == "__main__":
    main()
