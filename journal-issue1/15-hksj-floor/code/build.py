"""Fill tables and figures into manuscript_source.md; write manuscript.md and manuscript.docx."""
from __future__ import annotations

import json
import re

import pandas as pd
from pathlib import Path

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
S = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
KS = [("2", "2"), ("3-4", "3–4"), ("5-9", "5–9"), (">=10", "≥10")]


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def pct(n, d):
    return f"{n:,} ({100 * n / d:.1f})"


def np_(block, key):
    return pct(block[key + "_n"], block["n"])


def ratio(b):
    return f"{b['ratio_q50']:.2f} ({b['ratio_q25']:.2f}–{b['ratio_q75']:.2f})"


def tables():
    c, p, n = S["characteristics"], S["primary"], S["primary"]["n"]
    m = c["measure"]
    rows = [["Reviews", f"{p['reviews']:,}"], ["Meta-analyses", f"{n:,}"],
            ["Study results", f"{c['studies']:,}"],
            ["Studies per meta-analysis, median (IQR; maximum)",
             f"{c['k_median']:.0f} ({c['k_q25']:.0f}–{c['k_q75']:.0f}; {c['k_max']})"]]
    rows += [[f"Meta-analyses with {lab} studies", pct(c["k_strata"][k], n)] for k, lab in KS]
    rows += [["Binary: risk ratio", pct(m["RR"], n)], ["Binary: odds ratio", pct(m["OR"], n)],
             ["Binary: Peto odds ratio", pct(m["PETO"], n)], ["Binary: risk difference", pct(m["RD"], n)],
             ["Continuous: mean difference", pct(m["MD"], n)],
             ["Continuous: standardised mean difference", pct(m["SMD"], n)],
             ["Generic inverse variance: ratio", pct(m["GIV_RATIO"], n)],
             ["Generic inverse variance: difference", pct(m["GIV_DIFF"], n)],
             ["Between-study variance estimated as zero", np_(p, "tau2_zero")],
             ["A study label appears more than once", pct(c["dup_label"], n)]]
    t1 = "**Table 1.** Meta-analyses analysed.\n\n" + table(["Characteristic", "n (%)"], rows)

    groups = [("All", p)] + [(f"{lab} studies", S["by_k"][k]) for k, lab in KS] + [
        ("Binary", S["by_dtype"]["binary"]), ("Continuous", S["by_dtype"]["continuous"]),
        ("Generic inverse variance", S["by_dtype"]["giv"]),
        ("Between-study variance zero", S["tau2_zero_subset"]),
        ("Between-study variance above zero", S["tau2_pos_subset"])]
    # one interval per quantity: two studies takes the bootstrap interval shown in Table 2
    two = json.loads((ROOT / "results" / "round5.json").read_text(encoding="utf-8"))["table2"][2]
    assert (two["n"], two["changes"]) == (S["by_k"]["2"]["n"], S["by_k"]["2"]["changes_n"])
    groups = [(g, dict(b, changes_ci=two["ci"]) if g == "2 studies" else b) for g, b in groups]
    rows = [[g, f"{b['n']:,}", np_(b, "binds"), ratio(b), np_(b, "narrower_than_wald"),
             np_(b, "changes"), f"{b['changes_ci'][0]:.1f}–{b['changes_ci'][1]:.1f}"] for g, b in groups]
    t2 = ("**Table S3.** How often the floor acts, how much it widens the interval, and the primary outcome. "
          "Width ratio: floored ÷ unfloored width, median (IQR), where q < 1. Primary outcome: the floor removes "
          "exclusion of the null; 95% CI from resampling reviews.\n\n"
          + table(["Group", "n", "Floor acts, n (%)", "Width ratio", "Unfloored narrower than Wald, n (%)",
                   "Primary outcome, n (%)", "95% CI"], rows))

    rows = [[g, f"{b['n']:,}", np_(b, "sig_un"), np_(b, "sig_fl"), np_(b, "sig_wald"), np_(b, "sig_hb"),
             np_(b, "fl_vs_hb")] for g, b in groups[:5] + [
        ("Handbook selects HKSJ", S["handbook_hksj"]), ("Handbook selects Wald-type", S["handbook_wald"])]]
    t3 = ("**Table S4.** Meta-analyses whose 95% interval excludes the null, by method, n (%).\n\n"
          + table(["Group", "n", "HKSJ unfloored", "HKSJ floored", "Wald-type", "Handbook rule",
                   "Floored and Handbook disagree"], rows))

    r, f = S["review_level"], S["first_per_review"]
    rows = []
    for key, lab in (("changes", "Floor changes conclusion (primary)"), ("binds", "Floor acts"),
                     ("narrower_than_wald", "Unfloored narrower than Wald"),
                     ("fl_vs_hb", "Floored and Handbook disagree")):
        rows.append([lab, f"{p[key + '_pct']:.1f}", pct(r[key + "_any_n"], r["reviews"]),
                     f"{r[key + '_mean_within_pct']:.1f}", pct(f[key + "_n"], f["n"])])
    t5 = ("**Table S6.** The same results per meta-analysis and per review.\n\n"
          + table(["Measure", f"Per meta-analysis, % (n = {p['n']:,})", "Reviews with at least one, n (%)",
                   "Mean within-review %", "One analysis per review, n (%)"], rows))

    rows = [[k, f"{b['n']:,}", f"{b['binds_pct']:.1f}", ratio(b), f"{b['narrower_than_wald_pct']:.1f}",
             np_(b, "changes"), f"{b['fl_vs_hb_pct']:.1f}"] for k, b in S["sensitivity"].items()]
    t6 = ("**Table S7.** Sensitivity analyses.\n\n"
          + table(["Analysis", "n", "Floor acts, %", "Width ratio, median (IQR)",
                   "Unfloored narrower than Wald, %", "Primary outcome, n (%)",
                   "Floored and Handbook disagree, %"], rows))

    # Jackson 2017, Table 3 (REML row) and the n = 2 text of section 6
    j3, j2 = S["jackson"]["k>=3"], S["jackson"]["k=2"]
    R = json.loads((ROOT / "results" / "review_check.json").read_text(encoding="utf-8"))["jackson_default"]
    spec = [("τ² > 0, q > 1", "27.5", j3, "k3", "g1"),
            ("τ² > 0, q ≤ 1, HKSJ wider than Wald-type", "29.8", j3, "k3", "g5"),
            ("τ² > 0, q ≤ 1, HKSJ not wider", "3.9", j3, "k3", "g7_8"),
            ("τ² = 0, q > 1", "0.7", j3, "k3", "g9"),
            ("τ² = 0, q ≤ 1, HKSJ wider", "15.6", j3, "k3", "g13"),
            ("τ² = 0, q ≤ 1, HKSJ not wider", "22.5", j3, "k3", "g16"),
            ("Two studies: τ² > 0", "36.5", j2, "k2", "g1_or_5"),
            ("Two studies: τ² = 0, HKSJ wider", "51.5", j2, "k2", "g13"),
            ("Two studies: τ² = 0, HKSJ not wider", "12.0", j2, "k2", "g16")]
    rows = [[lab, jv, f"{ours[g]:.1f}", f"{R[k]['pos' if g == 'g1_or_5' else g]:.1f}"]
            for lab, jv, ours, k, g in spec]
    assert (R["k3_n"], R["k2_n"]) == (j3["n"], j2["n"]), (R["k3_n"], R["k2_n"])
    t7 = ("**Table S8.** Comparison with Jackson et al. [7] (first binary meta-analysis per review, odds ratio, "
          f"REML), % of meta-analyses. Three or more studies: Jackson n = 1,376, present study n = {j3['n']}. "
          f"Two studies: n = 602 and {j2['n']}. Jackson's groups 7 and 8 are combined. Last column: the present "
          "analyses refitted with metafor at its default convergence setting.\n\n"
          + table(["Group", "Jackson 2017", "Present study", "Present study, metafor default"], rows))
    ex, rc4 = S["review_additions"], json.loads((ROOT / "results" / "review_check.json").read_text(encoding="utf-8"))
    n = p["n"]
    conv = [("HKSJ for all two-study analyses; otherwise as the Handbook rule", ex["fl_vs_hb_hksj_for_two_n"]),
            ("Handbook rule (Figure 1 of the Technical Supplement [11]): Wald-type for two studies or a zero variance; HKSJ if variance above zero and three or more studies", p["fl_vs_hb_n"]),
            ("Handbook rule, with the zero-variance call made at metafor default tolerance", rc4["floored_vs_handbook_default"]),
            ("Wald-type for two and three studies; HKSJ if variance above zero and four or more", ex["fl_vs_hb_wald_for_three_n"])]
    rows = [[lab, pct(v, n)] for lab, v in conv]
    t4 = ("**Table S5.** Disagreement about the null between floored HKSJ and the Handbook rule under four conventions "
          f"of choosing one interval per analysis, n (%) of {n:,}.\n\n"
          + table(["Convention", "Disagree, n (%)"], rows))
    R5 = json.loads((ROOT / "results" / "round5.json").read_text(encoding="utf-8"))
    rows = []
    for r in R5["table2"]:
        rows.append([r["label"], f"{r['n']:,}", pct(r["binds"], r["n"]), f"{r['ratio_q50']:.2f} ({r['ratio_q25']:.2f}–{r['ratio_q75']:.2f})",
                     f"{r['sig_un']:,}", f"{r['sig_fl']:,}", f"{r['changes']} ({r['changes_pct']:.1f})", f"{r['ci'][0]:.1f}–{r['ci'][1]:.1f}"])
    m2 = ("**Table 2.** Effect of the floor on the 95% interval, by situation. The first row is all meta-analyses; the other three rows "
          "partition it. Width ratio: floored ÷ unfloored width, median (interquartile range), where q < 1. Excludes null: the 95% interval "
          "excludes the null. Changed: unfloored interval excludes the null and floored does not. 95% CI from resampling reviews.\n\n"
          + table(["Situation", "n", "Floor acts, n (%)", "Width ratio", "Unfloored excludes null, n", "Floored excludes null, n",
                   "Changed, n (%)", "95% CI"], rows))
    srows = []
    for key in ("reml", "dl", "pm", "matched_regime"):
        r = R5[key]
        rat = "not applicable" if r["ratio_median"] is None else f"{r['ratio_median']:.2f} ({r['ratio_iqr'][0]:.2f}–{r['ratio_iqr'][1]:.2f})"
        srows.append([r["label"], f"{r['n']:,}", f"{r['binds_pct']:.1f}", rat, f"{r['changes']} ({r['changes_pct']:.1f})",
                      f"{r['changes_ci'][0]:.1f}–{r['changes_ci'][1]:.1f}"])
    rd = json.loads((ROOT / "results" / "review_check.json").read_text(encoding="utf-8"))
    srows.append(["REML at metafor default tolerance (second implementation)", f"{rd['regime_default_n']:,}",
                  f"{100 * rd['regime_default_floor_acts'] / rd['regime_default_n']:.1f}", "not computed",
                  f"{rd['regime_default_changes']} ({100 * rd['regime_default_changes'] / rd['regime_default_n']:.1f})", "not computed"])
    for lab, v in R5["reml_by_k"].items():
        srows.append([f"REML, {lab} studies", f"{v['n']:,}", f"{v['binds_pct']:.1f}", "", f"{v['changes']} ({v['changes_pct']:.1f})", ""])
    for lab, v in R5["reml_by_dtype"].items():
        srows.append([f"REML, {lab} data", f"{v['n']:,}", "", "", f"{v['changes']} ({v['changes_pct']:.1f})", ""])
    t_s7 = ("**Table S1.** Handbook-selected situation (variance above zero, three or more studies): sensitivity of the number of "
            "meta-analyses and of the change in conclusion to the variance estimator, to the convergence tolerance, to stored weights, "
            "to number of studies and to data type. The Paule-Mandel row is zero by construction (see text) and is not a robustness result.\n\n"
            + table(["Analysis", "n", "Floor acts, %", "Width ratio, median (IQR)", "Changed, n (%)", "95% CI"], srows))
    R6 = json.loads((ROOT / "results" / "round6.json").read_text(encoding="utf-8"))
    names = {"all": "All meta-analyses", "regime": "Handbook text selects HKSJ (variance above zero, 3 or more studies)",
             "two": "Two studies", "tau0_k3": "3 or more studies, variance estimated as zero"}
    qrows = [[names[k], f"{v['n']:,}", f"{v['q25']:.2f} / {v['q50']:.2f} / {v['q75']:.2f}", f"{v['pct_below_1']:.1f}", f"{v['pct_below_0.5']:.1f}"]
             for k, v in R6["q_by_situation"].items()]
    m3 = ("**Table S2.** The scale factor q by situation. The floor acts when q is below 1. Quartiles of q (25th / 50th / 75th), "
          "percentage with q below 1 and below 0.5.\n\n"
          + table(["Situation", "n", "q quartiles", "q below 1, %", "q below 0.5, %"], qrows))
    sim = pd.read_csv(ROOT / "results" / "simulation.csv")
    cov = sim.pivot_table(index=["k", "tau2"], columns="method", values="coverage").reset_index()
    srows2 = [[int(r.k), f"{r.tau2:g}", f"{r.wald_reml:.1f}", f"{r.wald_dl:.1f}", f"{r.hksj_unfloored:.1f}", f"{r.hksj_floored:.1f}"] for r in cov.itertuples()]
    m4 = ("**Table 3.** Simulation with known truth: coverage (%) of the 95% interval for the true effect, 10,000 replications per row "
          "(Monte Carlo standard error 0.2 percentage points or less). Nominal coverage is 95%.\n\n"
          + table(["Studies", "True τ²", "Wald-type, REML", "Wald-type, DerSimonian-Laird", "HKSJ unfloored", "HKSJ floored"], srows2))
    pw = sim.pivot_table(index=["k", "tau2"], columns="method", values="power_mu0.3").reset_index()
    wdt = sim.pivot_table(index=["k", "tau2"], columns="method", values="median_width_rel_wald_reml").reset_index()
    ex = sim[sim.method == "wald_reml"].sort_values(["k", "tau2"])[["k", "tau2", "pct_q_below_1", "pct_tau2_zero"]].reset_index(drop=True)
    prow = [[int(r.k), f"{r.tau2:g}", f"{r.wald_reml:.1f}", f"{r.wald_dl:.1f}", f"{r.hksj_unfloored:.1f}", f"{r.hksj_floored:.1f}",
             f"{w.hksj_unfloored:.2f}", f"{w.hksj_floored:.2f}", f"{x.pct_q_below_1:.1f}", f"{x.pct_tau2_zero:.1f}"]
            for r, w, x in zip(pw.itertuples(), wdt.itertuples(), ex.itertuples())]
    t_s8 = ("**Table S9.** Simulation: power (% rejecting a null effect when the true effect is 0.3), median interval width relative to the "
            "Wald-type REML interval, and the percentage of replications with q below 1 and with estimated τ² equal to zero.\n\n"
            + table(["Studies", "True τ²", "Power: Wald REML", "Power: Wald DL", "Power: HKSJ unfloored", "Power: HKSJ floored",
                     "Width: HKSJ unfloored", "Width: HKSJ floored", "q below 1, %", "τ² estimated zero, %"], prow))
    s2 = pd.read_csv(ROOT / "results" / "simulation2.csv")
    c2 = s2.pivot_table(index=["p0", "k", "tau2"], columns="method", values="coverage").reset_index()
    p2 = s2.pivot_table(index=["p0", "k", "tau2"], columns="method", values="power_mu0.7").reset_index()
    z2 = s2[s2.method == "wald_reml"].sort_values(["p0", "k", "tau2"])[["pct_zero_cell", "pct_discarded"]].reset_index(drop=True)
    r9 = [[f"{r.p0:g}", int(r.k), f"{r.tau2:g}", f"{r.wald_reml:.1f}", f"{r.wald_dl:.1f}", f"{r.hksj_unfloored:.1f}", f"{r.hksj_floored:.1f}",
           f"{w.hksj_unfloored:.1f}", f"{w.hksj_floored:.1f}", f"{x.pct_zero_cell:.0f}", f"{x.pct_discarded:.1f}"]
          for r, w, x in zip(c2.itertuples(), p2.itertuples(), z2.itertuples())]
    t_s9 = ("**Table S10.** Binary-outcome simulation (log odds ratio; unequal study sizes): coverage (%) of the 95% interval for the true effect, "
            "power (%) against a true log odds ratio of 0.7, percentage of replications with a zero cell (0.5 added) and percentage discarded "
            "(fewer than two usable studies). 10,000 replications per row; Monte Carlo standard error 0.4 percentage points or less.\n\n"
            + table(["Control risk", "Studies", "True τ²", "Cov: Wald REML", "Cov: Wald DL", "Cov: HKSJ unfloored", "Cov: HKSJ floored",
                     "Power: unfloored", "Power: floored", "Zero cell, %", "Discarded, %"], r9))
    k2 = pd.read_csv(ROOT / "results" / "simulation_k2.csv").fillna({"p0": 0})
    ck = k2.pivot_table(index=["design", "p0", "tau2"], columns="method", values="coverage").reset_index()
    pk = k2.pivot_table(index=["design", "p0", "tau2"], columns="method", values="power").reset_index()
    ck = ck.sort_values(["design", "p0", "tau2"], ascending=[False, True, True]); pk = pk.sort_values(["design", "p0", "tau2"], ascending=[False, True, True])
    r11 = [[r.design, "not applicable" if r.p0 == 0 else f"{r.p0:g}", f"{r.tau2:g}", f"{r.wald_reml:.1f}", f"{r.wald_dl:.1f}", f"{r.hksj_unfloored:.1f}", f"{r.hksj_floored:.1f}",
            f"{w.hksj_unfloored:.1f}", f"{w.hksj_floored:.2f}"] for r, w in zip(ck.itertuples(), pk.itertuples())]
    t_s11 = ("**Table S11.** Simulations with two studies (post hoc): coverage (%) of the 95% interval and power (%; true effect 0.3 for normal effects, "
             "true log odds ratio 0.7 for binary outcomes). 10,000 replications per row; replications with fewer than two usable studies discarded.\n\n"
             + table(["Design", "Control risk", "True τ²", "Cov: Wald REML", "Cov: Wald DL", "Cov: HKSJ unfloored", "Cov: HKSJ floored", "Power: unfloored", "Power: floored"], r11))
    ub = pd.read_csv(ROOT / "results" / "simulation_unbalanced.csv")
    cu = ub.pivot_table(index=["k", "tau2"], columns="method", values="coverage").reset_index()
    pu = ub.pivot_table(index=["k", "tau2"], columns="method", values="power").reset_index()
    r12 = [[int(r.k), f"{r.tau2:g}", f"{r.wald_reml:.1f}", f"{r.wald_dl:.1f}", f"{r.hksj_unfloored:.1f}", f"{r.hksj_floored:.1f}",
            f"{w.hksj_unfloored:.1f}", f"{w.hksj_floored:.1f}"] for r, w in zip(cu.itertuples(), pu.itertuples())]
    t_s12 = ("**Table S12.** One large study among small ones (post hoc): coverage (%) of the 95% interval and power (%; true effect 0.3). "
             "10,000 replications per row.\n\n"
             + table(["Studies", "True τ²", "Cov: Wald REML", "Cov: Wald DL", "Cov: HKSJ unfloored", "Cov: HKSJ floored", "Power: unfloored", "Power: floored"], r12))
    rl = pd.read_csv(ROOT / "results" / "simulation_rule.csv").fillna({"p0": 0})
    r13 = [[r.design, "not applicable" if r.p0 == 0 else f"{r.p0:g}", int(r.k), f"{r.tau2:g}", f"{r.coverage:.1f}", f"{r.power:.1f}", f"{r.pct_wald_used:.1f}"]
           for r in rl.sort_values(["design", "p0", "k", "tau2"], ascending=[False, True, True, True]).itertuples()]
    t_s13 = ("**Table S13.** RevMan's decision rule from Figure 1 of the Technical Supplement [11] (post hoc; plan SIMULATION_PLAN_4.md, written before the run): "
             "Wald-type interval with REML variance if the estimated variance is zero or there are two studies, otherwise unfloored HKSJ. Same simulated data sets as "
             "Tables 3 and S10 (same seeds); coverage (%) of the 95% interval for the true effect, power (%; true effect 0.3 for normal effects, true log odds ratio 0.7 "
             "for binary outcomes) and percentage of replications in which the rule used the Wald-type interval. 10,000 replications per row.\n\n"
             + table(["Design", "Control risk", "Studies", "True τ²", "Coverage", "Power", "Wald-type used, %"], r13))
    main = {"TABLE1": t1, "TABLE2": m2, "TABLE4": m4}
    supp = {"S13": t_s13, "S12": t_s12, "S11": t_s11, "S10": m3, "S9": t_s9, "S8": t_s8, "S1": t2, "S2": t3, "S3": t4, "S4": t5, "S5": t6, "S6": t7, "S7": t_s7}
    return main, supp


FIGS = {
    "FIG1": ("figure1_flow.png", "Figure 1", "Selection of meta-analyses.",
             "Flow diagram. 21,288 meta-analyses in 595 review files; 188 from older review versions removed; 5,542 "
             "without a single overall estimate removed; 2 with observed-minus-expected data and 6,193 with fewer than "
             "two estimable studies removed; none lost for an unrecovered effect measure; 9,363 from 534 reviews analysed."),
    "FIG2": ("figure2_regime.png", "Figure 2",
             "Percentage of meta-analyses in which the floor changes whether the 95% interval includes the null, with 95% "
             "intervals from resampling reviews, for all meta-analyses and for three groups that together make up all of them.",
             "Bar chart with four bars. All meta-analyses 6.7 per cent (626 of 9,363). Handbook text selects HKSJ 1.4 per cent "
             "(56 of 4,096). Two studies 9.9 per cent (286 of 2,900). Three or more studies with variance estimated as zero "
             "12.0 per cent (284 of 2,367)."),
}
SUPP_FIGS = [
    ("figure2_frequency.png", "Figure S1",
     "By number of studies. A: percentage in which the floor acts (q < 1); percentage in which Cochran's "
     "Q/(k − 1) is below 1, with the percentage expected if there were no heterogeneity (chi-square reference); "
     "and percentage in which unfloored HKSJ is narrower than the Wald-type interval. B: percentage in which the floor changes the conclusion, "
     "with 95% intervals from resampling reviews.",
     "Two panels. Panel A: the floor acts in 61, 72, 63 and 51 per cent of meta-analyses with 2, 3 to 4, 5 to 9 "
     "and 10 or more studies; Cochran's Q divided by k minus 1 is below 1 in 61, 49, 33 and 20 per cent, "
     "against 68, 62, 58 and 55 expected without heterogeneity; unfloored HKSJ is narrower "
     "than Wald-type in 11, 16, 18 and 22 per cent. Panel B: the floor changes the conclusion in 9.9, 8.2, 4.3 "
     "and 2.4 per cent."),
    ("figure3_width_ratio.png", "Figure S2",
     "Cumulative distribution of the ratio of floored to unfloored interval width, among "
     "meta-analyses where the floor acts. The axis stops at 100; some two-study analyses lie beyond it, "
     "including those with identical estimates (infinite ratio).",
     "Four cumulative curves on a log scale. The curve for 10 or more studies rises fastest, with a median ratio "
     "near 1.07; 5 to 9 studies near 1.13; 3 to 4 studies near 1.28; two studies far slower, with a median near "
     "2.3 and a long tail beyond 10."),
    ("figure4_methods.png", "Figure S3",
     "Percentage of meta-analyses whose 95% interval excludes the null, by method and number of studies.",
     "Grouped bars. With two studies: unfloored 10 per cent, floored under 1, Wald-type and Handbook rule 23. "
     "With 3 to 4 studies: 17, 9, 29 and 19. With 5 to 9: 32, 28, 43 and 33. With 10 or more: 63, 60, 65 and 62."),
]


def fig_md(name, num, legend, alt):
    return f"![{alt}](figures/{name})\n\n**{num}.** {legend}"


def add_runs(par, text):
    for piece in re.split(r"(\*\*.+?\*\*|`.+?`|\*Alt text:\*)", text):
        if not piece:
            continue
        if piece.startswith("**"):
            par.add_run(piece[2:-2]).bold = True
        elif piece.startswith("`"):
            par.add_run(piece[1:-1]).font.name = "Consolas"
        elif piece == "*Alt text:*":
            par.add_run("Alt text:").italic = True
        else:
            par.add_run(piece)


def docx(md, out):
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name, st.font.size = "Calibri", Pt(11)
    for s in ("Title", "Heading 1", "Heading 2"):
        doc.styles[s].font.color.rgb = RGBColor(0, 0, 0)
    doc.styles["Title"].font.size = Pt(18)
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.27), Inches(11.69)
    sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Inches(1)
    lines, i = md.split("\n"), 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("|"):
            block = []
            while i < len(lines) and lines[i].startswith("|"):
                block.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            block = [block[0]] + block[2:]
            t = doc.add_table(rows=len(block), cols=len(block[0]))
            t.style = "Table Grid"
            for r, row in enumerate(block):
                for c, text in enumerate(row):
                    par = t.cell(r, c).paragraphs[0]
                    add_runs(par, text)
                    for run in par.runs:
                        run.font.size = Pt(8.5)
                        if r == 0:
                            run.bold = True
            header = OxmlElement("w:tblHeader")
            header.set(qn("w:val"), "true")
            t.rows[0]._tr.get_or_add_trPr().append(header)
            doc.add_paragraph()
            continue
        m = re.match(r"!\[(.*)\]\((.*)\)$", line)
        if m:
            shape = doc.add_picture(str(ROOT / m.group(2)), width=Inches(6.1))
            shape._inline.docPr.set("descr", m.group(1))
        elif line.startswith("# "):
            doc.add_heading(line[2:], 0)
        elif line.startswith("## "):
            doc.add_heading(line[3:], 1)
        elif line.startswith("### "):
            doc.add_heading(line[4:], 2)
        elif line.startswith("- "):
            add_runs(doc.add_paragraph(style="List Bullet"), line[2:])
        else:
            add_runs(doc.add_paragraph(), line)
        i += 1
    doc.core_properties.author = "Mahmood Ahmad"
    doc.core_properties.title = md.split("\n")[0][2:]
    doc.save(ROOT / out)


def main():
    main_t, supp_t = tables()
    R = json.loads((ROOT / "results" / "review_check.json").read_text(encoding="utf-8"))
    md = (ROOT / "code" / "manuscript_source.md").read_text(encoding="utf-8")
    for key, t in main_t.items():
        md = md.replace("{{%s}}" % key, t)
    for key, v in FIGS.items():
        md = md.replace("{{%s}}" % key, fig_md(*v))
    md = md.replace("{{RDN}}", f"{R['regime_default_n']:,}").replace("{{RDC}}", str(R["regime_default_changes"]))
    md = md.replace("{{RDP}}", f"{100 * R['regime_default_changes'] / R['regime_default_n']:.1f}")
    assert "{{" not in md, re.findall(r"\{\{.*?\}\}", md)
    (ROOT / "manuscript.md").write_text(md, encoding="utf-8", newline="\n")
    docx(md, "manuscript.docx")
    sp = (ROOT / "code" / "supplement_source.md").read_text(encoding="utf-8")
    for key, t in supp_t.items():
        sp = sp.replace("{{%s}}" % key, t)
    sp = sp.replace("{{FIGS}}", "\n\n".join(fig_md(*f) for f in SUPP_FIGS))
    assert "{{" not in sp, re.findall(r"\{\{.*?\}\}", sp)
    (ROOT / "supplement.md").write_text(sp, encoding="utf-8", newline="\n")
    docx(sp, "supplement.docx")
    body = md.split("## Introduction")[1].split("## Declarations")[0]
    body = "\n".join(x for x in body.split("\n") if not x.startswith("|") and not x.startswith("**Table"))
    abstract = md.split("## Abstract")[1].split("## Introduction")[0]
    print("abstract words", len(abstract.split()), "body words", len(body.split()))


if __name__ == "__main__":
    main()
