# Analysis plan: the HKSJ floor in Cochrane meta-analyses

**Written 9 December 2026, about 00:11 UTC, before any pooled estimate or interval was computed for this re-analysis.**

## Status of this plan

This plan is **post hoc** relative to the earlier note (hksj-q-floor-atlas v0.1.0, 12 May 2026). It is not a registration.

Known to the analyst when it was written:

- the earlier note's results (median width ratio 3.64; 17% lost significance), now known to be wrong because of the data loader;
- a rough check recorded in the shortlist (median ratio about 1.17 for binary analyses with 10 or more studies);
- published results of Jackson et al. 2017 on 1,978 Cochrane binary meta-analyses (how often the scale factor is below 1);
- the Cochrane Handbook version 6.5.1, section 10.10.4.4, which does not use a floor;
- a structural look at the data only: file and row counts, column names, data types, repeated study labels, and the sums of the stored study weights.

## Data

Pairwise70 collection (595 review files). Loader: `metaaudit/loader.py` at commit 18a3559 (branch `fix-loader-grouping`), copied unchanged into `code/`. A meta-analysis is one review, comparison and analysis number. Where a review is present in two publication versions, only the later one is kept.

## Eligibility

1. The review shows one overall pooled estimate for the analysis: stored study weights sum to 99 to 101. This leaves out analyses the authors did not pool and analyses pooled only within subgroups.
2. Binary, continuous or generic inverse-variance data. Observed-minus-expected analyses are left out.
3. At least 2 studies with an estimable effect.
4. The authors' effect measure can be recovered (below).

## Effect measures

The measure shown in the review is recovered by recomputing each study's estimate and matching it to the stored one: risk ratio, odds ratio, Peto odds ratio or risk difference (binary); mean difference or standardised mean difference (continuous). The measure matching the most studies is taken if it matches at least 90% of estimable studies; otherwise the analysis is left out of the main analysis and counted. Generic inverse-variance data are used as stored. Ratio measures are pooled on the log scale. For ratio measures, 0.5 is added to all four cells only when a cell is zero, and studies with no events, or all events, in both arms are dropped. Peto odds ratios use the one-step estimate.

## Methods compared

Between-study variance by REML. Scale factor q = sum of w(y - mu)^2 / (k - 1), with random-effects weights w.

- Unfloored HKSJ: mu +/- t(k-1) x sqrt(q / sum w).
- Floored HKSJ: the same with max(1, q).
- Wald-type: mu +/- 1.96 x sqrt(1 / sum w).
- Handbook rule: HKSJ (unfloored) when the between-study variance is above 0 and k is 3 or more; otherwise Wald-type. For k = 2 the Handbook suggests looking at both; Wald-type is used here.

## Outcomes

**Primary:** the percentage of eligible meta-analyses in which the floor changes whether the 95% confidence interval includes the null (unfloored excludes it, floored includes it). The denominator is all eligible meta-analyses, not only those where the floor acts.

Secondary: percentage with q < 1; ratio of floored to unfloored interval width where q < 1 (median, quartiles; q = 0 counted as an infinite ratio); percentage where the unfloored interval is narrower than the Wald-type interval; disagreement on the null among unfloored, floored, Wald-type and the Handbook rule.

Strata: k = 2, 3 to 4, 5 to 9, 10 or more; data type.

## Overlap and clustering

Analyses in one review share trials and authors and are not independent. Main percentages are reported:

1. per meta-analysis, with 95% intervals from a bootstrap that resamples whole reviews (2,000 resamples, seed 20261209);
2. per review: percentage of reviews with at least one such analysis, and the mean of the within-review percentages (each review counts once);
3. for one analysis per review (the first eligible by comparison and analysis number).

No hypothesis tests are planned.

## Sensitivity analyses

(a) DerSimonian-Laird and Paule-Mandel variance estimators; (b) odds ratios for all binary data; (c) leaving out analyses with a repeated study label; (d) k of 3 or more; (e) ignoring eligibility rule 1; (f) only analyses whose stored weights match a random-effects model and not a fixed-effect one; (g) a comparison with Jackson et al.: first binary analysis per review, odds ratio, REML, k of 3 or more.

Descriptive context: the share of q < 1 expected if there were no heterogeneity and the normal model held, P(chi-square with k-1 df < k-1).

## Checks

The Python pooling is compared with R metafor (`test="knha"`, `test="adhoc"`, `test="z"`) on every eligible analysis if run time allows, otherwise on a random sample. Study-level estimates and standard errors are compared with those stored in the review data.

## Deviations

Any change after results are seen is listed at the end of this file with its time and reason.

## Changes and additions after the plan (recorded 9 December 2026, after results were seen)

1. Split of results by what the Handbook rule selects (HKSJ or Wald-type): added after the main results were seen. Reported as exploratory.
2. Subset with weights matching only a fixed-effect model: added as a companion to sensitivity analysis (f).
3. Rows marked SUBGROUP_ONLY in the data were left out of the overall pool; this was decided while coding, before results, and was not written in the plan.
4. "q < 1" was coded as q < 1 - 1e-8, so that exact ties from the estimator count as q = 1.
5. REML was solved by a grid search followed by bisection, to find the highest likelihood peak.
6. Paule-Mandel results from metafor were refitted with a tighter tolerance after differences were seen at its default.
7. Re-counts of the earlier note's faults and its definition applied to corrected data were added for the "earlier versions" paragraph.

The primary outcome and eligibility rules were not changed.

## Further additions at AI statistical review (9 December 2026, after results were seen)

8. Four sensitivity analyses: only-event studies kept in risk-ratio analyses (the reviews kept them; the main analysis does not); identical study data counted once per review; no study label shared within a review; zero-width unfloored intervals removed.
9. Primary outcome split by zero or positive between-study variance; two alternative readings of the Handbook rule for two and three studies.
10. Figure 2A: the chi-square reference is now set beside Cochran's Q/(k-1), the quantity it applies to.
11. A second R script (`code/review_check.R`) rebuilding the eligible set and refitting at metafor's default tolerance.

The primary outcome, eligibility rules and main analysis were not changed.
