"""Check that key numbers in manuscript.md equal those in the committed result files. Exit 1 on any mismatch."""
import json, sys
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
    ("abstract usual cov", f"usual interval {_c[['wald_reml','wald_dl']].min().min():.0f}% to {_c[['wald_reml','wald_dl']].max().max():.0f}%"),
    ("abstract floored cov", f"{_c['hksj_floored'].min():.1f}% to 100%"),
    ("metafor third", "CD014594"),
]

S2 = pd.read_csv(Path(__file__).resolve().parent.parent / "results" / "simulation2.csv")
_c2 = S2.pivot_table(index=["p0", "k", "tau2"], columns="method", values="coverage")
W7 = json.loads((Path(__file__).resolve().parent.parent / "results" / "round7_weightmodel.json").read_text(encoding="utf-8"))
checks += [
    ("bin unfloored range", f"between {_c2['hksj_unfloored'].min():.1f}% and {_c2['hksj_unfloored'].max():.1f}%"),
    ("bin floored range", f"{_c2['hksj_floored'].min():.1f}% to 100%"),
    ("bin wald abstract", f"{_c2[['wald_reml','wald_dl']].min().min():.0f}% to {_c2[['wald_reml','wald_dl']].max().max():.0f}%"),
    ("bin wald max", f"up to {_c2[['wald_reml','wald_dl']].max().max():.1f}%"),
    ("bin wald k3", f"{_c2.loc[(0.1, 3, 0.4), 'wald_reml']:.1f}% with REML"),
    ("bin floored sparse", f"{_c2.loc[(0.02,)][_c2.loc[(0.02,)].index.get_level_values('tau2') <= 0.1]['hksj_floored'].min():.1f}% or more"),
    ("random weights", f"({W7['random']['changes']} of {W7['random']['n']:,})"),
    ("fixed weights", f"({W7['fixed']['changes']} of {W7['fixed']['n']:,})"),
    ("both weights", f"({W7['both']['changes']} of {W7['both']['n']:,})"),
    ("unmatched weights", f"({W7['unmatched']['changes']} of {W7['unmatched']['n']:,})"),
    ("two-study stratum", "286 of 2,900"), ("tau0 stratum", "284 of 2,367"),
]
bad = [(k, v) for k, v in checks if v not in md]
for k, v in bad:
    print("MISSING", k, v)
print(f"{len(checks) - len(bad)}/{len(checks)} matched; {len(bad)} mismatches")
sys.exit(1 if bad else 0)
