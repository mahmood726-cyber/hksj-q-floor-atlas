"""Check that key numbers in manuscript.md equal those in the committed result files. Exit 1 on any mismatch."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
R = ROOT / "results"
S = json.loads((R / "summary.json").read_text(encoding="utf-8"))
F = json.loads((R / "round4.json").read_text(encoding="utf-8"))
C = json.loads((R / "review_check.json").read_text(encoding="utf-8"))
md = (ROOT / "manuscript.md").read_text(encoding="utf-8") + "\n" + (ROOT / "supplement.md").read_text(encoding="utf-8")
F5 = json.loads((R / "round5.json").read_text(encoding="utf-8"))
p, rl, ex = S["primary"], S["review_level"], S["review_additions"]
n = p["n"]
f1 = lambda x: f"{x:.1f}"
f3 = lambda x: f"{x:.3f}"
checks = [
    ("eligible", f"{n:,}"), ("reviews", f"{p['reviews']}"), ("primary n", f"{p['changes_n']}"),
    ("primary %", f1(p["changes_pct"])), ("primary CI", f"{f1(p['changes_ci'][0])} to {f1(p['changes_ci'][1])}"),
    ("floor acts", f"{p['binds_n']:,}"), ("floor acts %", f1(p["binds_pct"])),
    ("tau2 zero n", f"{p['tau2_zero_n']:,}"),
    ("tau0 changes", f"{S['tau2_zero_subset']['changes_n']}"), ("tau0 changes %", f1(S["tau2_zero_subset"]["changes_pct"])),
    ("tau+ changes", f"{S['tau2_pos_subset']['changes_n']}"),
    ("tau0 binds %", f1(S["tau2_zero_subset"]["binds_pct"])),
    ("fl vs hb n", f"{p['fl_vs_hb_n']:,}"), ("fl vs hb %", f1(p["fl_vs_hb_pct"])),
    ("conv two HKSJ", f"{ex['fl_vs_hb_hksj_for_two_n']}"), ("conv three Wald", f"{ex['fl_vs_hb_wald_for_three_n']:,}"),
    ("conv default", f"{C['floored_vs_handbook_default']}"),
    ("median ratio", f"{S['primary']['ratio_q50']:.2f}"),
    ("top10 share", f1(F["top10_share_pct"])), ("top10 changes", f"{F['top10_changes']}"),
    ("lo10", f"{F['lo10_changes']} of {F['lo10_n']:,}"), ("lo10 %", f1(F["lo10_pct"])),
    ("lo10 CI", f"{f1(F['lo10_ci'][0])} to {f1(F['lo10_ci'][1])}"),
    ("random per review", f1(F["random_one_per_review_mean_pct"])), ("equal weight", f1(F["mean_within_review_pct"])),
    ("first per review", f1(S["first_per_review"]["changes_pct"] if "changes_pct" in S["first_per_review"] else 100 * S["first_per_review"]["changes_n"] / S["first_per_review"]["n"])),
    ("p quartile un", f3(F["p_unfloored_quartiles"][0])), ("p quartile fl 50", f3(F["p_floored_quartiles"][1])),
    ("floored p<0.10", f"{F['floored_p_lt_0.1']}"), ("floored p<0.20", f"{F['floored_p_lt_0.2']}"),
    ("unfloored p .01-.05", f"{F['unfloored_p_between_.01_.05']}"), ("finite n", f"{F['boundary_n_finite']}"),
    ("ratio inf kept", f3(F["bind_median_ratio_inf_kept"])), ("ratio inf dropped", f3(F["bind_median_ratio_inf_dropped"])),
    ("changed ratio quant", f"{S['extra']['changes_ratio_q25_q50_q75'][1]:.2f}"), ("changed ratio interp", f"{F['chg_median_ratio_inf_kept']:.2f}"),
    ("review_check primary", f"{C['primary']}"),
    ("regime n", f"{F5['reml']['n']:,}"), ("regime changes", f"{F5['reml']['changes']} ("), ("regime pct", f1(F5["reml"]["changes_pct"])),
    ("regime ci", f"{f1(F5['reml']['changes_ci'][0])} to {f1(F5['reml']['changes_ci'][1])}"),
    ("regime binds", f1(F5["reml"]["binds_pct"])), ("regime reviews", f"{F5['reml']['reviews']}"),
    ("regime DL", f"{F5['dl']['changes']} of {F5['dl']['n']:,}"), ("regime matched", f"{F5['matched_regime']['changes']} ("),
    ("matched n", f"{F5['matched_regime']['n']:,}"), ("regime p fl", f3(F5["regime_changed_p"]["p_fl_median"])),
    ("regime p<0.10", f"{F5['regime_changed_p']['p_fl_lt_0.10']}"),
    ("outside n", f"{F5['outside']['n']:,}"), ("outside changes", f"{F5['outside']['changes']}"),
    ("two studies changes", f"{F5['table2'][2]['changes']} of {F5['table2'][2]['n']:,}"),
    ("tau0 k3 changes", f"{F5['table2'][3]['changes']} of {F5['table2'][3]['n']:,}"),
    ("tau0 k3 pct", f1(F5["table2"][3]["changes_pct"])),
    ("default regime n", f"{C['regime_default_n']:,}"), ("default regime changes", f"{C['regime_default_changes']}"),
]
for k, d in F5["reml_by_k"].items():
    checks.append((f"k {k}", f1(d["changes_pct"])))
for k, d in F5["reml_by_dtype"].items():
    checks.append((f"dtype {k}", f1(d["changes_pct"])))

import pandas as pd
R6 = json.loads((Path(__file__).resolve().parent.parent / "results" / "round6.json").read_text(encoding="utf-8"))
SIM = pd.read_csv(Path(__file__).resolve().parent.parent / "results" / "simulation.csv")
_c = SIM.pivot_table(index=["k", "tau2"], columns="method", values="coverage")
_p = SIM.pivot_table(index=["k", "tau2"], columns="method", values="power_mu0.3")
checks += [
    ("bca all", f"BCa {R6['ci_all']['bca'][0]:.1f} to {R6['ci_all']['bca'][1]:.1f}"),
    ("bca regime", f"BCa {R6['ci_regime']['bca'][0]:.1f} to {R6['ci_regime']['bca'][1]:.1f}"),
    ("loo all", f"{R6['ci_all']['leave_one_review_out'][0]:.1f} to {R6['ci_all']['leave_one_review_out'][1]:.1f}"),
    ("reviews with change regime", f"only {R6['ci_regime']['reviews_with_change']} reviews contributed any change"),
    ("max per review", f"at most {R6['ci_regime']['max_changes_in_one_review']} in one review"),
    ("floor acts tau0", f"{R6['q_by_situation']['tau0_k3']['pct_below_1']:.1f}%"),
    ("floor acts two", f"{R6['q_by_situation']['two']['pct_below_1']:.1f}%"),
    ("floor acts regime", f"{R6['q_by_situation']['regime']['pct_below_1']:.1f}%"),
    ("regime median q", f"median q was {R6['q_by_situation']['regime']['q50']:.2f}"),
    ("regime ratio acts", f"median width ratio was {R6['regime_ratio_acts_median']:.2f}"),
    ("regime ratio all", f"across the whole situation {R6['regime_ratio_all_median']:.2f}"),
    ("unfloored cov min", f"between {_c['hksj_unfloored'].min():.1f}% and {_c['hksj_unfloored'].max():.1f}%"),
    ("wald reml 3,0.2", f"{_c.loc[(3, 0.2), 'wald_reml']:.1f}% with REML"),
    ("wald dl 3,0.2", f"{_c.loc[(3, 0.2), 'wald_dl']:.1f}% with DerSimonian"),
    ("floored 20,0", f"{_c.loc[(3, 0.0), 'hksj_floored']:.0f}% with 3 studies"),
    ("floored power", f"{_p.loc[3].hksj_floored.min():.1f}% to {_p.loc[3].hksj_floored.max():.1f}%"),
    ("unfloored power", f"{_p.loc[3].hksj_unfloored.min():.1f}% to {_p.loc[3].hksj_unfloored.max():.1f}%"),
            ("metafor third", "CD014594"),
]

S2 = pd.read_csv(Path(__file__).resolve().parent.parent / "results" / "simulation2.csv")
_c2 = S2.pivot_table(index=["p0", "k", "tau2"], columns="method", values="coverage")
W7 = json.loads((Path(__file__).resolve().parent.parent / "results" / "round7_weightmodel.json").read_text(encoding="utf-8"))
checks += [
    ("bin unfloored range", f"between {_c2['hksj_unfloored'].min():.1f}% and {_c2['hksj_unfloored'].max():.1f}%"),
    ("bin floored range", f"{_c2['hksj_floored'].min():.1f}% to 100%"),
        ("bin wald max", f"up to {_c2[['wald_reml','wald_dl']].max().max():.1f}%"),
    ("bin wald k3", f"{_c2.loc[(0.1, 3, 0.4), 'wald_reml']:.1f}% with REML"),
    ("bin floored sparse", f"{_c2.loc[(0.02,)][_c2.loc[(0.02,)].index.get_level_values('tau2') <= 0.1]['hksj_floored'].min():.1f}% or more"),
    ("random weights", f"({W7['random']['changes']} of {W7['random']['n']:,})"),
    ("fixed weights", f"({W7['fixed']['changes']} of {W7['fixed']['n']:,})"),
    ("both weights", f"({W7['both']['changes']} of {W7['both']['n']:,})"),
    ("unmatched weights", f"({W7['unmatched']['changes']} of {W7['unmatched']['n']:,})"),
    ("two-study stratum", "286 of 2,900"), ("tau0 stratum", "284 of 2,367"),
]

# ---- added after the 12 December review: new text, and Tables S9, S10 and S11 cell by cell
main_md = (ROOT / "manuscript.md").read_text(encoding="utf-8"); supp_md = (ROOT / "supplement.md").read_text(encoding="utf-8")
abstract = main_md.split("## Abstract")[1].split("## Introduction")[0]
R8 = json.loads((R / "round8.json").read_text(encoding="utf-8")); cc, rk, rw = R8["coverage_closer"], R8["regime_k4"], R8["random_weights"]
K2 = pd.read_csv(R / "simulation_k2.csv")
both = lambda cols: pd.concat([SIM[SIM.method.isin(cols)].coverage, S2[S2.method.isin(cols)].coverage])
rng = lambda x: f"{x.min():.0f}% to {x.max():.0f}%"
kr = lambda d, m, col="coverage": K2[(K2.design == d) & (K2.method == m)][col]
r1 = lambda x: f"{x.min():.1f}% to {x.max():.1f}%"
def must(text, where, why):
    if text not in where:
        bad_new.append((why, text))
    n_new[0] += 1
bad_new, n_new = [], [0]
must(f"{p['changes_n']} meta-analyses (6.7%; 95% confidence interval {f1(p['changes_ci'][0])} to {f1(p['changes_ci'][1])}), that is, {p['changes_n']} of the {F5['table2'][0]['sig_un']:,}", abstract, "abstract primary")
must(f"{F5['table2'][2]['changes_pct']:.1f}% of meta-analyses with two studies and in {F5['table2'][3]['changes_pct']:.1f}%", abstract, "abstract strata")
must(f"in the remaining {F5['table2'][1]['n']:,} it was {F5['table2'][1]['changes_pct']:.1f}%", abstract, "abstract regime")
_dd = pd.concat([SIM.assign(design="normal", p0=0), S2.assign(design="binary")])
_rg = lambda des, m: _dd[(_dd.design == des) & (_dd.method == m)].coverage
_r1 = lambda x: f"{x.min():.1f}% to {x.max():.1f}%" if x.max() < 100 else f"{x.min():.1f}% to 100%"
assert (_dd.design == "normal").sum() // 4 == 16 and (_dd.design == "binary").sum() // 4 == 18
must(f"coverage was {_r1(_rg('normal', 'hksj_unfloored'))} (normal) and {_r1(_rg('binary', 'hksj_unfloored'))} (binary) for unfloored HKSJ, and {_r1(_rg('normal', 'hksj_floored'))} and {_r1(_rg('binary', 'hksj_floored'))} for the floored interval", abstract, "F7 abstract by design")
must("16 normal, 18 binary; 3 to 20 studies", abstract, "F7 abstract design counts")
# F3: no-worse-than-nominal criterion recomputed from the simulation csv files
_nw = lambda m, des=None: int(((_dd.method == m) & ((_dd.design == des) if des else True) & (_dd.coverage >= 95 - 1.96 * _dd.mc_se)).sum())
assert (_nw("hksj_floored"), _nw("hksj_unfloored")) == (33, 16) and (_nw("hksj_unfloored", "normal"), _nw("hksj_unfloored", "binary")) == (9, 7) and (_nw("wald_reml"), _nw("wald_reml", "normal"), _nw("wald_reml", "binary")) == (14, 4, 10)
_fx = _dd[(_dd.method == "hksj_floored") & (_dd.coverage < 95 - 1.96 * _dd.mc_se)]; assert len(_fx) == 1 and (_fx.iloc[0].design, _fx.iloc[0].p0, _fx.iloc[0].k, _fx.iloc[0].tau2) == ("binary", 0.1, 10, 0.4) and f"{_fx.iloc[0].coverage:.1f}" == "93.4"
must(f"the floored interval met this in {_nw('hksj_floored')} of 34 settings and unfloored HKSJ in {_nw('hksj_unfloored')}", abstract, "F3 abstract")
must(f"in {_nw('hksj_floored')} of the 34 settings for the floored interval", main_md, "F3 results")
must(f"{_nw('hksj_unfloored')} for unfloored HKSJ ({_nw('hksj_unfloored', 'normal')} of 16 normal and {_nw('hksj_unfloored', 'binary')} of 18 binary settings), and {_nw('wald_reml')} for the Wald-type interval with REML ({_nw('wald_reml', 'normal')} and {_nw('wald_reml', 'binary')})", main_md, "F3 results counts")
must(f"the floored interval met it in {_nw('hksj_floored')} of 34 settings and unfloored HKSJ in {_nw('hksj_unfloored')}", main_md.split("## Discussion")[1], "F3 discussion")
must("We report the simulations with the ADEMP framework", main_md, "F2 ADEMP"); must("21. Morris TP, White IR, Crowther MJ.", main_md, "F2 ref 21"); must("PMID: 30652356", main_md, "F2 ref 21 pmid")
# F6: tau2 = 0 and q < 1 -> floored half-width = t(k-1)/1.96 times the Wald half-width
from scipy import stats as _st
_a = pd.read_csv(R / "analyses.csv", low_memory=False); _z = _a[(_a.overall_pooled) & (_a.latest_version) & (~_a.oe_data) & (_a.identified == True) & (_a.k >= 2) & (_a.reml_tau2 <= 1e-12) & (_a.reml_q < 1 - 1e-8)]
assert len(_z) > 1000 and (abs(_z.reml_h_fl / _z.reml_h_wald - _st.t.ppf(0.975, _z.k - 1) / 1.959964) < 1e-6 * _st.t.ppf(0.975, _z.k - 1)).all() and (_z.reml_h_fl >= _z.reml_h_wald).all()
must("is the Wald-type interval with the t critical value on k − 1 degrees of freedom in place of 1.96", main_md, "F6 mechanical"); must("partly mechanical", main_md, "F6 mechanical 2"); must("partly mechanical; see Methods", abstract, "F6 abstract")
# F5: Discussion is no longer one block
n_new[0] += 1
if main_md.split("## Discussion")[1].split("### Limitations")[0].count("\n\n") < 5: bad_new.append(("F5 discussion paragraphs", "fewer than 5 paragraphs"))
check_k2_full = kr("normal", "hksj_floored").min() == 100 and kr("binary", "hksj_floored").min() == 100
assert check_k2_full, "floored coverage with two studies is not 100 in every setting"
for where, lab in ((abstract, "abstract"), (main_md.split("## Discussion")[1], "discussion")):
    must(f"{cc['unfloored']} of {cc['settings']} settings", where, lab + " closer")
    must(f"closer in {cc['floored']}", where, lab + " floored closer")
assert cc["floored_closer_min_k"] == 5 and f"{cc['unfloored_max_shortfall']:.1f}" == "2.6"
must("at most 2.6 percentage points below nominal", main_md, "shortfall"); must("all with five or more studies", main_md, "min k")
must(f"({p['changes_n']} of {F5['table2'][0]['sig_un']:,}) of the exclusions", main_md, "one in four"); assert 0.22 < p["changes_n"] / F5["table2"][0]["sig_un"] < 0.27
assert rw["n"] == W7["random"]["n"] and rw["tau_pos_changes"] == W7["random"]["changes"] and rw["tau_zero_changes"] == 0
for where in (main_md, supp_md):
    must(f"{rk['n']:,}", where, "k>=4 n"); must(f"{rk['changes']} ", where, "k>=4 changes"); must(f"{rk['changes_pct']:.1f}%", where, "k>=4 pct")
must(f"(with that reading the Handbook-selected situation has {rk['n']:,} meta-analyses and {rk['changes']} changes, {rk['changes_pct']:.1f}%)", main_md, "k>=4 rule")
must(f"leaves {rk['n']:,} meta-analyses with a variance above zero and four or more studies, of which {rk['changes']} ({rk['changes_pct']:.1f}%) changed", supp_md, "k>=4 supp")
must(f"unfloored HKSJ had coverage of {r1(kr('normal', 'hksj_unfloored'))} with normal effects and {r1(kr('binary', 'hksj_unfloored'))} with binary outcomes, and the Wald-type interval {r1(kr('normal', 'wald_reml'))} and {r1(kr('binary', 'wald_reml'))}", main_md, "k=2 coverage")
fl_pow = K2[K2.method == "hksj_floored"].power.max(); un = K2[K2.method == "hksj_unfloored"].power
must(f"in at most {fl_pow:.2f}% of replications when there was an effect, against {r1(un)} for unfloored HKSJ", main_md, "k=2 power")
disc = K2[(K2.p0 == 0.02)].pct_discarded; assert 18 < disc.min() and disc.max() < 21
w04 = S2[(S2.p0 == 0.02) & (S2.tau2 == 0.4) & S2.method.isin(["wald_reml", "wald_dl"])].coverage
wlo = S2[(S2.p0 == 0.02) & (S2.tau2 <= 0.1) & S2.method.isin(["wald_reml", "wald_dl"])].coverage
assert w04.max() <= 95 < wlo.min()
must(f"(up to {wlo.max():.1f}%)", main_md, "wald sparse low tau"); must(f"(down to {w04.min():.1f}%)", main_md, "wald sparse high tau")
_d3 = S2[(S2.p0 == 0.02) & (S2.k == 3)].pct_discarded.max(); _dm = S2[~((S2.p0 == 0.02) & (S2.k == 3))].pct_discarded.max()
assert _dm <= 0.1 + 1e-9
must(f"(at most {_d3:.1f}%, with k = 3 and risk 0.02; 0.1% or less with more studies)", supp_md, "discarded")
def rows_of(doc, label):
    t = doc.split(f"**{label}.**")[1].split("\n\n")[1]
    return [[c.strip() for c in l.strip().strip("|").split("|")] for l in t.split("\n")[2:]]
def cells(label, rows, expected):
    n_new[0] += sum(len(e) for e in expected)
    if len(rows) != len(expected): bad_new.append((label, f"{len(rows)} rows, expected {len(expected)}")); return
    for row in rows:
        if row not in expected: bad_new.append((label, " | ".join(row)))
# S9: every cell, matched on (control risk, studies, tau2) read from the row itself
exp = []
for (p0, k, t2), g in S2.groupby(["p0", "k", "tau2"]):
    g = g.set_index("method")
    exp.append([f"{p0:g}", str(k), f"{t2:g}"] + [f"{g.loc[m, 'coverage']:.1f}" for m in ("wald_reml", "wald_dl", "hksj_unfloored", "hksj_floored")]
               + [f"{g.loc[m, 'power_mu0.7']:.1f}" for m in ("hksj_unfloored", "hksj_floored")]
               + [f"{g.loc['wald_reml', 'pct_zero_cell']:.0f}", f"{g.loc['wald_reml', 'pct_discarded']:.1f}"])
cells("Table S10", rows_of(supp_md, "Table S10"), exp)
names = {"all": "All meta-analyses", "regime": "Handbook text selects HKSJ (variance above zero, 3 or more studies)", "two": "Two studies", "tau0_k3": "3 or more studies, variance estimated as zero"}
cells("Table S2", rows_of(supp_md, "Table S2"), [[names[k], f"{v['n']:,}", f"{v['q25']:.2f} / {v['q50']:.2f} / {v['q75']:.2f}", f"{v['pct_below_1']:.1f}", f"{v['pct_below_0.5']:.1f}"] for k, v in R6["q_by_situation"].items()])
exp = []
for (d, p0, t2), g in K2.fillna({"p0": 0}).groupby(["design", "p0", "tau2"]):
    g = g.set_index("method")
    exp.append([d, "not applicable" if p0 == 0 else f"{p0:g}", f"{t2:g}"] + [f"{g.loc[m, 'coverage']:.1f}" for m in ("wald_reml", "wald_dl", "hksj_unfloored", "hksj_floored")]
               + [f"{g.loc['hksj_unfloored', 'power']:.1f}", f"{g.loc['hksj_floored', 'power']:.2f}"])
cells("Table S11", rows_of(supp_md, "Table S11"), exp)
# ---- added after the 17 December review
MC = json.loads((R / "mc_error.json").read_text(encoding="utf-8")); UB = json.loads((R / "unbalanced_summary.json").read_text(encoding="utf-8"))
two = F5["table2"][2]; al = F5["table2"][0]
must(f"626 of the {al['sig_un']:,} ({100 * p['changes_n'] / al['sig_un']:.0f}%)", abstract, "abstract share of exclusions")
rest_n, rest_c = al["n"] - two["n"], al["changes"] - two["changes"]
# (the 'without two-study analyses' sentence was removed from the abstract on 18 December 2026 to make room for the 570 sentence; it is no longer reported)
# (the stored-weights sentence was removed from the abstract on 18 December 2026 (round 4, plain-language edit); the 0.8% (32 of 4,230) figure is still checked in the Results text)
must(f"coverage of {UB['hksj_unfloored'][0]:.1f}% to {UB['hksj_unfloored'][1]:.1f}% and the floored interval {UB['hksj_floored'][0]:.1f}% to 100%", main_md, "unbalanced in results")
assert UB["hksj_floored"][1] == 100
must(f"had coverage of {UB['hksj_unfloored'][0]:.1f}% to {UB['hksj_unfloored'][1]:.1f}% and the floored interval {UB['hksj_floored'][0]:.1f}% to 100%", main_md, "unbalanced ranges")
must(f"closer to 95% in {UB['floored_closer']} of the {UB['settings']} settings, including {UB['tau_pos_floored_closer']} of the {UB['tau_pos_settings']} with", main_md, "unbalanced counts")
must(f"closer in all {UB['tau0_unfloored_closer']} with", main_md, "unbalanced tau0"); assert UB["tau0_unfloored_closer"] == UB["tau0_settings"]
u_, f_ = MC["unfloored"], MC["floored"]; assert MC["settings"] == cc["settings"] and u_["closer"] == cc["unfloored"] and f_["closer"] == cc["floored"]
must(f"closer to 95% coverage in {u_['closer']}, by more than Monte Carlo error in {u_['beyond_mc_error']}; the floored interval was closer in {f_['closer']}, by more than Monte Carlo error in {f_['beyond_mc_error']}", main_md, "MC error")
must(f"{u_['beyond_mc_error']} of {u_['closer']}, and fewer than half for the floored one, {f_['beyond_mc_error']} of {f_['closer']}", main_md, "MC error discussion")
UT = pd.read_csv(R / "simulation_unbalanced.csv")
exp = []
for (k, t2), g in UT.groupby(["k", "tau2"]):
    g = g.set_index("method")
    exp.append([str(k), f"{t2:g}"] + [f"{g.loc[m, 'coverage']:.1f}" for m in ("wald_reml", "wald_dl", "hksj_unfloored", "hksj_floored")]
               + [f"{g.loc[m, 'power']:.1f}" for m in ("hksj_unfloored", "hksj_floored")])
cells("Table S12", rows_of(supp_md, "Table S12"), exp)
import csv
_a = pd.read_csv(R / "analyses.csv", low_memory=False)
assert int((_a.latest_version & _a.overall_pooled & ~_a.oe_data & (_a.k >= 2) & (_a.identified == True)).sum()) == n
# ---- added after the second 17 December review
cv = lambda m: pd.concat([SIM[SIM.method == m].coverage, S2[S2.method == m].coverage])
cu_, cf_ = cv("hksj_unfloored"), cv("hksj_floored"); assert len(cu_) == len(cf_) == cc["settings"]
must(f"Unfloored HKSJ was below 95% coverage in {(cu_ < 95).sum()} of the {len(cu_)} planned settings (lowest {cu_.min():.1f}%); the floored interval in {(cf_ < 95).sum()}.", abstract, "abstract direction")
must(f"below 95% coverage in {(cu_ < 95).sum()} of the {len(cu_)} settings and below 94% in {(cu_ < 94).sum()} (minimum {cu_.min():.1f}%); the floored interval was below 95% in {(cf_ < 95).sum()} and below 94% in {(cf_ < 94).sum()} (minimum {cf_.min():.1f}%)", main_md, "direction")
must(f"was {(cu_ - 95).abs().mean():.1f} percentage points for unfloored HKSJ and {(cf_ - 95).abs().mean():.1f} for the floored interval", main_md, "mean distance")
must(f"excluded no effect in only {two['sig_fl']} of {two['n']:,} analyses", main_md, "k=2 exclusions in results text")
s3 = {r[0]: r for r in rows_of(supp_md, "Table S3")}; n_new[0] += 1
if s3["2 studies"][-1] != f"{two['ci'][0]:.1f}–{two['ci'][1]:.1f}": bad_new.append(("Table S3 vs Table 2", s3["2 studies"][-1]))
cited_ = {int(x) for b_ in re.findall(r"\[(\d+(?:[-,]\d+)*)\]", main_md.split("## References")[0]) for part in b_.split(",") for x in range(int(part.split("-")[0]), int(part.split("-")[-1]) + 1)}
listed_ = {int(x) for x in re.findall(r"^(\d+)\. ", main_md.split("## References")[1], flags=re.M)}; n_new[0] += 1
if cited_ != listed_: bad_new.append(("citations vs reference list", str(sorted(cited_ ^ listed_))))
if len(abstract.split()) > 350: bad_new.append(("abstract", "over 350 words"))
# ---- added 18 December 2026 (third panel round): mechanism sentence, share outside the rule, RevMan rule simulation
RL = pd.read_csv(R / "simulation_rule.csv").fillna({"p0": 0}); t3 = F5["table2"][3]; ou = F5["outside"]
assert ou["changes"] == two["changes"] + t3["changes"] and ou["n"] == two["n"] + t3["n"] and ou["k2"] == two["n"] and ou["tau0_k3plus"] == t3["n"]
must(f"{ou['changes']} ({100 * ou['changes'] / p['changes_n']:.0f}%) were in two-study analyses or analyses with the variance estimated as zero", abstract, "abstract 570")
must(f"the floor acted in {t3['binds']:,} of {t3['n']:,} ({t3['binds_pct']:.1f}%) and not in the other {t3['n'] - t3['binds']} ({100 - t3['binds_pct']:.1f}%)", main_md, "REML zero mechanism")
must(f"570 (91%) were among the {ou['n']:,} analyses", main_md, "570 of 5,267")
cov_ = RL.coverage; assert len(RL) == cc["settings"]
rng_ = f"{cov_.min():.1f}% to {cov_.max():.1f}%"
# (the rule-coverage sentence was removed from the abstract on 23 December 2026 to shorten the Results; the range is still checked in the Results text below)
must(f"had coverage of {rng_}: below 95% in {(cov_ < 95).sum()} of the {len(RL)} settings and below 94% in {(cov_ < 94).sum()} (lowest {cov_.min():.1f}%, with binary outcomes, control risk 0.10, 3 studies and τ² of 0.4), and above 95% in the other {(cov_ >= 95).sum()}", main_md, "rule coverage results")
_lo = RL.loc[cov_.idxmin()]; assert (_lo.design, _lo.p0, _lo.k, _lo.tau2) == ("binary", 0.1, 3, 0.4)
must(f"mean absolute distance from 95% was {(cov_ - 95).abs().mean():.1f} percentage points", main_md, "rule distance")
must(f"(1.8 against 0.8 percentage points) and was below nominal in {(cov_ < 95).sum()} of 34", main_md, "rule discussion")
must(f"Wald-type interval in {RL.pct_wald_used.min():.0f}% to {RL.pct_wald_used.max():.0f}% of replications", main_md, "rule wald share")
assert abs((cov_ - 95).abs().mean() - 1.8) < 0.05 and abs((cu_ - 95).abs().mean() - 0.8) < 0.05
exp = [[r.design, "not applicable" if r.p0 == 0 else f"{r.p0:g}", str(int(r.k)), f"{r.tau2:g}", f"{r.coverage:.1f}", f"{r.power:.1f}", f"{r.pct_wald_used:.1f}"] for r in RL.itertuples()]
cells("Table S13", rows_of(supp_md, "Table S13"), exp)
# ---- added 18 December 2026 (fourth panel round: St-1, St-2, St-4, plain-language gloss, trims, 689 qualifier)
assert round(100 * p["changes_n"] / F5["table2"][0]["n"]) == 7
must("In a REML refit, the floor changed the conclusion in 626 meta-analyses", abstract, "abstract gloss")
must("in 689 Cochrane meta-analyses with three or more studies 25.1%", main_md, "689 qualifier")
must("depends on the squared differences weighted by the squares of the inverse variances, compared with a quantity that depends only on the weights", main_md, "St-1")
must("With DerSimonian-Laird variances and with the weight checks the figure was 1.3%; with Paule-Mandel it is zero by construction, because", main_md, "St-2 text")
must("The Paule-Mandel row is zero by construction (see text) and is not a robustness result.", supp_md, "St-2 caption")
_pm = [r for r in rows_of(supp_md, "Table S1") if r[0] == "Paule-Mandel"]; n_new[0] += 1
if not (len(_pm) == 1 and _pm[0][2] == "0.0" and _pm[0][4].startswith("0 ")): bad_new.append(("Table S1 Paule-Mandel row", str(_pm)))
must("of the exclusions of the null found with unfloored HKSJ in this refit.", main_md, "St-4")
for _t, _w, _l in (("noticed only after review", main_md, "process sentence Methods"), ("An AI system (Claude, Anthropic, through Claude Code) drafted", main_md.split("## Results")[0], "Methods AI paragraph"),
                   ("no manual search was made", supp_md, "Supplement B log"), ("was not read", supp_md, "Supplement B log 2"), ("Sources were read between", supp_md, "Supplement B date log")):
    n_new[0] += 1
    if _t in _w: bad_new.append((_l + " still present", _t))
_i = supp_md.split("## I. Earlier public note")[1]; n_new[0] += 1
if _i.count(". ") > 2 or "3.64" not in _i or "1.52 (4,108 analyses)" not in _i or "13.3%" not in _i: bad_new.append(("Supplement I", _i))
# ---- added 22 December 2026 (fresh review F1-F6, F8)
EX = json.loads((R / "exclusion_sensitivity.json").read_text(encoding="utf-8"))
assert EX["main"]["n"] == n and EX["main"]["changes"] == p["changes_n"]
must("The analysis plan has no external time stamp; it followed earlier analyses of the same question.", abstract, "F1 abstract time stamp")
must("In a meta-epidemiological study we reanalysed", abstract, "abstract design label")
_d = pd.concat([SIM.assign(p0=0), S2]); _d = _d[_d.method.isin(["hksj_unfloored", "hksj_floored"])]
_pv = _d.pivot_table(index=["p0", "k", "tau2"], columns="method", values="coverage")
_fc = _pv[(_pv.hksj_floored - 95).abs() < (_pv.hksj_unfloored - 95).abs()]
assert len(_pv) == 34 and len(_fc) == cc["floored"] == 9 and _fc.reset_index().k.min() >= 5
must(f"the floored interval closer in {cc['floored']}, all with five or more studies; with one dominant study the floored interval was closer in {UB['floored_closer']} of {UB['settings']}.", abstract, "F1 abstract")
_pm = _a[_a.pm_tau2 > 1e-9]; assert len(_pm) > 0 and ((_pm.pm_q - 1).abs() < 1e-8).all()
must("because that estimator solves for the variance at which q equals 1 exactly whenever the estimate is above zero, so the floor never acts", main_md, "F4 PM reason")
_ex, _cb = EX["excluded_no_single_estimate"], EX["combined"]
assert EX["no_single_overall_estimate_n"] == S["flow"]["excl_not_overall_pooled"] == 5542 and _cb["n"] == n + _ex["n"] and _cb["changes"] == p["changes_n"] + _ex["changes"]
must(f"{_ex['n']:,} from {_ex['reviews']} reviews otherwise met the criteria. Refitted in the same way (post hoc), the floor changed the conclusion in {_ex['changes']} of them ({_ex['changes_pct']:.1f}%); with them added the figure would be {_cb['changes']} of {_cb['n']:,} ({_cb['changes_pct']:.1f}%) instead of {f1(p['changes_pct'])}%", main_md, "F5 text")
must(f"The floor changed the conclusion in {_ex['changes']} of the {_ex['n']:,} ({_ex['changes_pct']:.1f}%); {_ex['sig_un']:,} had", supp_md, "F5 supplement")
_hs = supp_md.split("## H. Reporting guidance")[1].split("## I.")[0]
_rows = [l.split("|")[1:-1] for l in _hs.splitlines() if re.match(r"\| \d+ \|", l)]
_st = [r[2].strip() for r in _rows]; n_new[0] += 1
if len(_rows) != 24 or [int(r[0]) for r in _rows] != list(range(1, 25)): bad_new.append(("Murad-Wang table", f"{len(_rows)} rows"))
_cnt = {k: _st.count(k) for k in ("Met", "Partly met", "Not applicable", "Not met")}
must(f"Met {_cnt['Met']} (items", supp_md, "MW count met"); must(f"Partly met {_cnt['Partly met']} (", supp_md, "MW count partly")
must(f"Not applicable {_cnt['Not applicable']} (", supp_md, "MW count na"); must(f"Not met {_cnt['Not met']} (", supp_md, "MW count not met")
if sum(_cnt.values()) != 24: bad_new.append(("MW statuses", str(_cnt)))
n_new[0] += 1
if list((ROOT / "code").glob("*_pre_*")) or not (ROOT / "verify_all.py").exists(): bad_new.append(("F7/F8 code set", "snapshots in code/ or verify_all.py missing"))
print(f"new-text and table-cell checks: {n_new[0]}, failures: {len(bad_new)}")
for k, v in bad_new: print("FAIL", k, v.encode("ascii", "replace").decode())
bad = [(k, v) for k, v in checks if v not in md]
for k, v in bad:
    print("MISSING", k, v)
print(f"{len(checks) - len(bad)}/{len(checks)} matched; {len(bad)} mismatches")
sys.exit(1 if bad or bad_new else 0)
