"""Tables and numbers for the manuscript, from results/analyses.csv.

Writes results/summary.json and results/tables.txt.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

RES = Path(__file__).resolve().parent.parent / "results"
SEED, B = 20261209, 2000
EPS = 1e-8
STRATA = [("2", 2, 2), ("3-4", 3, 4), ("5-9", 5, 9), (">=10", 10, 10 ** 9)]


def load():
    a = pd.read_csv(RES / "analyses.csv", low_memory=False)
    for c in a.columns:
        if a[c].dtype == object and set(a[c].dropna().unique()) <= {"True", "False", True, False}:
            a[c] = a[c].map({"True": True, "False": False, True: True, False: False})
    return a


def view(a, est="reml", prefix="", kcol="k"):
    """One tidy frame of derived indicators for an estimator."""
    p = f"{prefix}{est}_"
    d = pd.DataFrame({
        "review": a["review"], "ma_id": a["ma_id"], "group": a["group"], "number": a["number"],
        "dtype": a["dtype"], "k": a[kcol].astype(int), "tau2": a[p + "tau2"].astype(float),
        "q": a[p + "q"].astype(float), "mu": a[p + "mu"].astype(float),
        "h_un": a[p + "h_un"].astype(float), "h_fl": a[p + "h_fl"].astype(float),
        "h_wald": a[p + "h_wald"].astype(float),
        "sig_un": a[p + "sig_un"].astype(bool), "sig_fl": a[p + "sig_fl"].astype(bool),
        "sig_wald": a[p + "sig_wald"].astype(bool)})
    d["binds"] = d.q < 1 - EPS
    d["q_zero"] = d.q <= 0
    with np.errstate(divide="ignore"):
        d["ratio"] = np.where(d.binds, 1 / np.sqrt(d.q), 1.0)
    d["changes"] = d.sig_un & ~d.sig_fl
    d["gain"] = ~d.sig_un & d.sig_fl
    d["narrower_than_wald"] = d.h_un < d.h_wald * (1 - 1e-9)
    d["tau2_zero"] = d.tau2 <= 1e-12
    use_hk = (~d.tau2_zero) & (d.k >= 3)
    d["h_hb"] = np.where(use_hk, d.h_un, d.h_wald)
    d["sig_hb"] = np.where(use_hk, d.sig_un, d.sig_wald)
    d["fl_vs_hb"] = d.sig_fl != d.sig_hb
    d["un_vs_hb"] = d.sig_un != d.sig_hb
    d["fl_vs_wald"] = d.sig_fl != d.sig_wald
    return d.reset_index(drop=True)


def boot_prop(d, col, rng):
    g = d.groupby("review")[col].agg(["sum", "size"])
    m = len(g)
    mult = rng.multinomial(m, np.full(m, 1 / m), size=B)
    vals = (mult @ g["sum"].to_numpy(float)) / (mult @ g["size"].to_numpy(float))
    return [float(100 * np.percentile(vals, 2.5)), float(100 * np.percentile(vals, 97.5))]


def boot_median_ratio(d, rng):
    s = d[d.binds].sort_values("ratio")
    revs = np.sort(d.review.unique())
    idx = np.searchsorted(revs, s.review.to_numpy())
    x = s.ratio.to_numpy()
    m = len(revs)
    out = []
    for _ in range(B):
        w = rng.multinomial(m, np.full(m, 1 / m))[idx]
        c = np.cumsum(w)
        out.append(x[min(np.searchsorted(c, c[-1] / 2), len(x) - 1)])
    return [float(np.percentile(out, 2.5, method="nearest")), float(np.percentile(out, 97.5, method="nearest"))]


def quant(x, p):
    v = np.sort(np.asarray(x, float))
    return float(np.quantile(v, p, method="inverted_cdf")) if len(v) else float("nan")


def block(d, ci=False, rng=None):
    n = len(d)
    b = d[d.binds]
    out = {"n": n, "reviews": int(d.review.nunique())}
    for col in ("binds", "q_zero", "changes", "gain", "narrower_than_wald", "tau2_zero",
                "sig_un", "sig_fl", "sig_wald", "sig_hb", "fl_vs_hb", "un_vs_hb", "fl_vs_wald"):
        out[col + "_n"] = int(d[col].sum())
        out[col + "_pct"] = float(100 * d[col].mean()) if n else float("nan")
    for p in (0.25, 0.5, 0.75, 0.9):
        out[f"ratio_q{int(p * 100)}"] = quant(b.ratio, p)
    if ci:
        for col in ("changes", "binds", "narrower_than_wald", "fl_vs_hb", "un_vs_hb"):
            out[col + "_ci"] = boot_prop(d, col, rng)
        out["ratio_q50_ci"] = boot_median_ratio(d, rng)
    return out


def review_level(d):
    g = d.groupby("review")
    out = {"reviews": int(g.ngroups), "per_review_median_analyses": float(g.size().median()),
           "per_review_q25": float(g.size().quantile(.25)), "per_review_q75": float(g.size().quantile(.75)),
           "per_review_max": int(g.size().max())}
    for col in ("changes", "binds", "narrower_than_wald", "fl_vs_hb", "un_vs_hb"):
        out[col + "_any_n"] = int(g[col].any().sum())
        out[col + "_any_pct"] = float(100 * g[col].any().mean())
        out[col + "_mean_within_pct"] = float(100 * g[col].mean().mean())
    top = d[d.changes].review.value_counts()
    out["changes_top10_reviews_share_pct"] = float(100 * top.head(10).sum() / top.sum())
    return out


def first_per_review(d):
    return d.sort_values(["review", "group", "number"]).groupby("review").head(1)


def main():
    rng = np.random.default_rng(SEED)
    a = load()
    S = {}

    # ---- flow
    flow = {"analyses_loaded": len(a), "reviews_loaded": int(a.ma_id.str.split("__").str[0].nunique())}
    x = a[a.latest_version]
    flow["excl_older_version"] = len(a) - len(x)
    flow["reviews_after_versions"] = int(x.review.nunique())
    np_ = x[~x.overall_pooled]
    flow["excl_not_overall_pooled"] = len(np_)
    flow["excl_np_single_row"] = int((np_.n_rows <= 1).sum())
    flow["excl_np_no_weights"] = int(((np_.n_rows > 1) & (np_.weight_sum <= 1)).sum())
    flow["excl_np_separate_subgroup_totals"] = int(((np_.n_rows > 1) & (np_.weight_sum > 101)).sum())
    x = x[x.overall_pooled]
    flow["excl_oe"] = int(x.oe_data.sum())
    x = x[~x.oe_data]
    small = x[~(x.k >= 2)]
    flow["excl_k_under_2"] = len(small)
    x = x[x.k >= 2]
    flow["excl_measure_unidentified"] = int((~x.identified.astype(bool)).sum())
    elig_all = x
    x = x[x.identified.astype(bool)]
    flow["eligible"] = len(x)
    flow["eligible_reviews"] = int(x.review.nunique())
    S["flow"] = flow

    d = view(x)
    assert not d.gain.any(), "floor cannot create significance"
    S["characteristics"] = {
        "dtype": x["dtype"].value_counts().to_dict(),
        "measure": x["measure"].value_counts().to_dict(),
        "k_median": float(d.k.median()), "k_q25": float(d.k.quantile(.25)),
        "k_q75": float(d.k.quantile(.75)), "k_max": int(d.k.max()),
        "k_strata": {n: int(d.k.between(lo, hi).sum()) for n, lo, hi in STRATA},
        "dup_label": int(x.dup_label.astype(bool).sum()),
        "weight_model": x.weight_model.value_counts().to_dict(),
        "se_checked": int(x.se_checked.sum()), "se_agree": int(x.se_agree.sum()),
        "all_studies_match": int((x.match_share >= 1 - 1e-12).sum()),
        "studies": int(d.k.sum())}

    S["primary"] = block(d, ci=True, rng=rng)
    S["primary"]["changes_among_sig_un_pct"] = float(100 * d.changes.sum() / d.sig_un.sum())
    S["review_level"] = review_level(d)
    S["first_per_review"] = block(first_per_review(d), ci=True, rng=rng)
    S["by_k"] = {n: block(d[d.k.between(lo, hi)], ci=True, rng=rng) for n, lo, hi in STRATA}
    S["by_dtype"] = {t: block(d[d["dtype"] == t], ci=True, rng=rng) for t in ("binary", "continuous", "giv")}

    # expectation under exact homogeneity
    S["homogeneity"] = {}
    for n, lo, hi in STRATA:
        s = d[d.k.between(lo, hi)]
        S["homogeneity"][n] = {"observed_pct": float(100 * s.binds.mean()),
                               "expected_pct": float(100 * stats.chi2.cdf(s.k - 1, s.k - 1).mean())}

    # method-by-method on the null
    S["pattern"] = {"".join("1" if v else "0" for v in key): int(n) for key, n in
                    d.groupby(["sig_un", "sig_fl", "sig_wald", "sig_hb"]).size().items()}
    S["width"] = {
        "floored_over_wald_median": float((d.h_fl / d.h_wald).median()),
        "floored_over_wald_median_k2": float((d[d.k == 2].h_fl / d[d.k == 2].h_wald).median()),
        "unfl_over_wald_median_when_narrower": float((d[d.narrower_than_wald].h_un / d[d.narrower_than_wald].h_wald).median()),
        "binds_with_tau2_positive": int((d.binds & ~d.tau2_zero).sum()),
        "tau2_zero_not_binding": int((~d.binds & d.tau2_zero).sum())}
    tz = d[d.tau2_zero]
    S["tau2_zero_subset"] = block(tz, ci=True, rng=rng)
    S["tau2_pos_subset"] = block(d[~d.tau2_zero], ci=True, rng=rng)

    # ---- sensitivity
    sens = {}
    sens["Main analysis (REML)"] = d
    sens["DerSimonian-Laird"] = view(x, est="dl")
    sens["Paule-Mandel"] = view(x, est="pm")
    bin_ = x[(x["dtype"] == "binary") & (x.k_or >= 2)]
    sens["Odds ratio for all binary data"] = pd.concat(
        [view(bin_, prefix="or_", kcol="k_or"), view(x[x["dtype"] != "binary"])], ignore_index=True)
    sens["No repeated study label"] = view(x[~x.dup_label.astype(bool)])
    sens["Three or more studies"] = d[d.k >= 3]
    every = a[a.latest_version & ~a.oe_data & (a.k >= 2) & (a.identified == True)]  # noqa: E712
    sens["Overall-estimate rule ignored"] = view(every)
    sens["Weights show random effects"] = view(x[x.weight_model == "random"])
    sens["Weights show fixed effect"] = view(x[x.weight_model == "fixed"])
    sens["One analysis per review"] = first_per_review(d)
    # ---- added at statistical review (9 December 2026)
    base = a[a.latest_version & a.overall_pooled & ~a.oe_data & (a.identified == True)]  # noqa: E712
    rr = base[(base.measure == "RR") & (base.k_ae >= 2)]
    sens["Only-event studies kept for risk ratios"] = pd.concat(
        [view(rr, prefix="ae_", kcol="k_ae"), view(x[x.measure != "RR"])], ignore_index=True)
    sens["Identical study data counted once per review"] = view(x.drop_duplicates(["review", "data_key"]))
    sens["No study label shared within a review"] = view(x[x.no_shared_label == True])  # noqa: E712
    sens["Zero-width unfloored intervals removed"] = d[~d.q_zero]
    S["sensitivity"] = {name: block(v) for name, v in sens.items()}

    dup = x.duplicated(["review", "data_key"], keep=False)
    S["review_additions"] = {
        "dup_in_sets": int(dup.sum()),
        "dup_redundant": int(x.duplicated(["review", "data_key"]).sum()),
        "all_event_studies": int(rr.n_all_event.sum()),
        "all_event_analyses": int((rr.n_all_event > 0).sum()),
        "all_event_newly_eligible": int((~(rr.k >= 2)).sum()),
        "fl_vs_hb_hksj_for_two_n": int((d.sig_fl != np.where(d.k == 2, d.sig_un, d.sig_hb)).sum()),
        "fl_vs_hb_wald_for_three_n": int((d.sig_fl != np.where(d.k <= 3, d.sig_wald, d.sig_hb)).sum()),
        "k3_n": int((d.k == 3).sum()), "n": len(d)}
    # common-effect scale factor Q/(k-1), the quantity the chi-square reference applies to
    qfe_lt1 = (x.dl_tau2 <= 1e-12) & (x.dl_q < 1 - EPS)
    S["review_additions"]["qfe_lt1_pct"] = float(100 * qfe_lt1.mean())
    S["review_additions"]["chi_expected_pct"] = float(100 * stats.chi2.cdf(x.k - 1, x.k - 1).mean())
    for n, lo, hi in STRATA:
        S["homogeneity"][n]["qfe_pct"] = float(100 * qfe_lt1[x.k.between(lo, hi)].mean())

    # ---- comparison with Jackson et al. 2017
    j = a[a.latest_version & a.overall_pooled & ~a.oe_data & (a["dtype"] == "binary") & (a.k_or >= 2)]
    j = j.sort_values(["review", "group", "number"]).groupby("review").head(1)
    jd = view(j, prefix="or_", kcol="k_or")
    S["jackson"] = {}
    for label, s in (("k>=3", jd[jd.k >= 3]), ("k=2", jd[jd.k == 2])):
        pos, big, wide = ~s.tau2_zero, ~(s.q <= 1 + EPS), s.h_un > s.h_wald * (1 + 1e-9)
        S["jackson"][label] = {
            "n": len(s),
            "g1": float(100 * (pos & big).mean()), "g5": float(100 * (pos & ~big & wide).mean()),
            "g7_8": float(100 * (pos & ~big & ~wide).mean()), "g9": float(100 * (~pos & big).mean()),
            "g13": float(100 * (~pos & ~big & wide).mean()), "g16": float(100 * (~pos & ~big & ~wide).mean()),
            "g1_or_5": float(100 * pos.mean())}

    (RES / "summary.json").write_text(json.dumps(S, indent=1), encoding="utf-8")
    print(json.dumps({k: S[k] for k in ("flow", "characteristics", "primary", "review_level")}, indent=1))



def extra():
    """Numbers split by the Handbook rule and a few descriptive figures."""
    a = load()
    x = a[a.latest_version & a.overall_pooled & ~a.oe_data & (a.k >= 2) & (a.identified == True)]  # noqa: E712
    d = view(x)
    hk = (~d.tau2_zero) & (d.k >= 3)
    c, b = d[d.changes], d[d.binds]
    t = d[d.tau2_zero & ~d.q_zero]
    S = json.loads((RES / "summary.json").read_text(encoding="utf-8"))
    rng = np.random.default_rng(SEED + 1)
    S["handbook_hksj"] = block(d[hk], ci=True, rng=rng)
    S["handbook_wald"] = block(d[~hk], ci=True, rng=rng)
    S["extra"] = {
        "changes_ratio_q25_q50_q75": [quant(c.ratio, p) for p in (.25, .5, .75)],
        "changes_wald_sig": int(c.sig_wald.sum()), "changes_hb_sig": int(c.sig_hb.sum()),
        "ratio_over_2_pct": float(100 * (b.ratio > 2).mean()), "ratio_over_10_pct": float(100 * (b.ratio > 10).mean()),
        "sig_un_not_wald_n": int((d.sig_un & ~d.sig_wald).sum()),
        "q_zero_changes": int((d.q_zero & d.changes).sum()),
        "old_definition_on_new_data": {"n": len(t), "q25": quant(t.ratio, .25), "median": quant(t.ratio, .5),
                                        "q75": quant(t.ratio, .75), "q95": quant(t.ratio, .95),
                                        "lost_pct": float(100 * t.changes.mean())}}
    (RES / "summary.json").write_text(json.dumps(S, indent=1), encoding="utf-8")
    (RES / "tables.txt").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
    extra()
