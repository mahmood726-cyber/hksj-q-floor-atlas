# Deviations from the analysis plan and simulation plans (real deviations only)

Source of truth: `code/supplement_source.md` section A and the "changes after results" list at the end of `ANALYSIS_PLAN.md`.
No external time stamp exists for any plan (class H1); every statement of "before" below rests on file hashes held by the author only.

| # | Deviation | Direction | Status in the paper |
|---|---|---|---|
| 1 | Plan written after an earlier faulty analysis of the same question, a rough partial re-check, the Jackson et al. results and the Handbook text | Weakens "pre-specified" | Disclosed in the Abstract (Methods), Methods (Design and plan), Supplement A |
| 2 | No external time stamp or version-control record for the analysis plan or the four simulation plans | Cannot be verified | Disclosed; class H1 (owner to say if any plan file was committed or emailed earlier) |
| 3 | Handbook-selected situation (secondary analysis), RevMan decision-rule analysis and its simulation added after results were seen | Post hoc | Labelled post hoc in Abstract, Methods, Results |
| 4 | Post hoc sensitivity analyses: fixed-effect-weights subset; subgroup-only rows excluded from the overall pool; q < 1 coded as q < 1 - 1e-8; REML by grid search then bisection; Paule-Mandel refit at tighter tolerance; only-event studies kept for risk ratios; identical study data counted once per review; no shared study label; zero-width intervals removed; alternative Handbook conventions; q by situation; leave-ten-reviews-out; BCa intervals; p-value analysis | Post hoc | Supplement A and C |
| 5 | Binary-outcome simulation added after the normal-effects simulation was seen (own plan written before its first data set) | Planned simulation 2 | Supplement G2 |
| 6 | Two-study simulations (G3), one-large-study simulation (G4, plan 3) and RevMan-rule simulation (G5, plan 4) added after review, with earlier results known | Post hoc | Labelled post hoc |
| 7 | Count of settings where the difference in distance from 95% exceeds 1.96 Monte Carlo standard errors | Post hoc | Labelled post hoc |
| 8 | 22 Dec 2026: sensitivity of the headline to excluding meta-analyses without a single overall estimate (`code/exclusion_sensitivity.py`; 8.2% in the 3,264 excluded; 7.1% when added) | Post hoc | Labelled post hoc in Results and Supplement D |
| 9 | Primary outcome and eligibility rules of the plan were NOT changed | None | Stated in Supplement A |
| 10 | Earlier public v0.1.0 note used a faulty loader and different eligibility (6,386 vs 9,363 meta-analyses); superseded | Correction, not a deviation of this plan | CHECKS.md "Old versus new"; Supplement I |
| 11 | 23 Dec 2026: second performance criterion, coverage no worse than nominal (not below 95% by more than 1.96 Monte Carlo standard errors), added after the closer-to-95% results were known | Post hoc | Labelled post hoc in Abstract, Methods, Results, Discussion and Limitations |
