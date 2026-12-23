# Supplement to: Does a floor on the Hartung-Knapp variance change conclusions? Evidence from 9,363 meta-analyses in 534 Cochrane reviews and simulations

Reference numbers are those of the main article. Table and figure numbers here carry the prefix S.

## A. Analysis plan and what changed after results were seen

The analysis plan was dated 9 December 2026, before any estimate for this analysis was computed. It is not a registration, and no version-control record or external time stamp establishes when it was written; the file hashes saved with the analysis are held only by the author. It was written knowing the results of an earlier, faulty analysis by the same author of the same collection, a rough partial re-check, the results of Jackson and colleagues [7], the Handbook text and the structure of the data. The plan's primary outcome was the percentage of all eligible meta-analyses in which the floor changes the conclusion about the null.

Changes and additions after results were seen (all listed with their reasons at the end of the plan document supplied with the code): the split by what the Handbook text selects; the subset whose stored weights match only a fixed-effect model; exclusion of rows marked as subgroup-only from the overall pool; coding "q < 1" as q < 1 − 10⁻⁸; solving REML by a grid search followed by bisection; refitting Paule-Mandel in metafor at a tighter tolerance; four further sensitivity analyses (only-event studies kept for risk ratios; identical study data counted once within a review; no study label shared within a review; zero-width intervals removed); alternative conventions for the Handbook rule; and, in later versions, the analysis of the Handbook-selected situation as a secondary analysis, its variance-estimator, weights-matching and tolerance checks (Table S1), the distribution of q by situation, the leave-ten-reviews-out analysis, bias-corrected and accelerated intervals, and the p-value analysis. These are post hoc. The primary outcome (all eligible meta-analyses) and the eligibility rules of the plan were not changed. Two simulation plans, one for normal effects and one for binary outcomes, were each written before the first simulated data set of that simulation, and both designs were run as written. A third plan, for one large study among small ones, and a fourth, for RevMan's decision rule (section G5), were written after review with all earlier results known; both are post hoc (section G4). The binary simulation was added later because normal-effects settings do not represent sparse binary data. Later, both were also run with two studies (section G3) and further counts were made; these are post hoc.

## B. What the Handbook and related sources say

- Cochrane Handbook version 6.5.1, chapter 10 (last updated November 2026): section 10.10.4.4 says the RevMan default is the Wald-type interval, that HKSJ can give overly narrow intervals when the between-study variance is estimated as zero, and that "users are prompted to use the HKSJ method when the between-study estimate is greater than zero and the number of study results is greater than two". Section 10.10.4.5 says "Excessively wide confidence intervals are not uncommon when using the HKSJ method with two (or even three) studies." It describes no floor and no max(1, q) form.
- The 2023 Cochrane Statistical Methods Group presentation [12]: slide 13 compares the Wald-type, HKSJ and "modified HKSJ with q* = max{q, 1}" methods. With observed heterogeneity it states that with three or four studies "the modified HKSJ outperforms HKSJ and Wald type methods in terms of coverage", and that with five or more HKSJ outperforms the Wald-type method and "the modified HKSJ leads to overly conservative results compared with HKSJ". Slide 15 recommends HKSJ as the default when there are more than two studies and the heterogeneity variance is above zero, the Wald-type method in the absence of heterogeneity, and both methods for two studies. The modified method is not among the recommendations.
- Figure 1 of the Technical Supplement to chapter 10 [11] ("Random-effects meta-analysis methods implemented in RevMan") marks as recommended: the Wald-type interval when the estimated between-study variance is zero; the Wald-type interval when it is above zero and k = 2; HKSJ when it is above zero and k > 2. This is the rule used in the main text.
- The same Technical Supplement gives the HKSJ variance as the Wald-type variance multiplied by q, with a t-distribution on k − 1 degrees of freedom and no floor, and states that when q is small enough "the HKSJ confidence interval will be narrower than the Wald-type confidence interval". RevMan's documented method is therefore unfloored; the software itself was not run.
- metafor documentation: `test="adhoc"` is the Knapp-Hartung method restricted so that the adjustment never gives standard errors smaller than the unadjusted ones, citing Jackson et al. [7]; `test="knha"` has no such restriction.
- Röver et al. [8] (abstract): "Use of the modified mKH procedure is recommended, especially when only a few studies contribute to the meta-analysis and the involved studies' precisions (standard errors) vary." The attribution of the modification to Knapp and Hartung [9] comes from secondary sources.
- Literature searches (PubMed, Europe PMC and the web) were targeted, not systematic.

## C. Handbook-selected situation (post hoc): sensitivity

Using the Wald-type interval for three studies as well as for two (the Handbook also warns about three) leaves 3,374 meta-analyses with a variance above zero and four or more studies, of which 53 (1.6%) changed (post hoc).

**Table S1.** Handbook-selected situation (variance above zero, three or more studies): sensitivity of the number of meta-analyses and of the change in conclusion to the variance estimator, to the convergence tolerance, to stored weights, to number of studies and to data type. The Paule-Mandel row is zero by construction (see text) and is not a robustness result.

| Analysis | n | Floor acts, % | Width ratio, median (IQR) | Changed, n (%) | 95% CI |
|---|---|---|---|---|---|
| REML (main) | 4,096 | 51.1 | 1.06 (1.02–1.12) | 56 (1.4) | 0.8–2.0 |
| DerSimonian-Laird | 4,170 | 36.9 | 1.05 (1.02–1.12) | 53 (1.3) | 0.9–1.7 |
| Paule-Mandel | 4,170 | 0.0 | not applicable | 0 (0.0) | 0.0–0.0 |
| REML, matched weights only | 3,827 | 50.3 | 1.05 (1.02–1.12) | 50 (1.3) | 0.7–1.9 |
| REML at metafor default tolerance (second implementation) | 4,633 | 49.5 | not computed | 58 (1.3) | not computed |
| REML, 3-4 studies | 1,210 | 55.8 |  | 11 (0.9) |  |
| REML, 5-9 studies | 1,428 | 53.4 |  | 23 (1.6) |  |
| REML, >=10 studies | 1,458 | 45.1 |  | 22 (1.5) |  |
| REML, binary data | 1,919 |  |  | 36 (1.9) |  |
| REML, continuous data | 1,711 |  |  | 8 (0.5) |  |
| REML, giv data | 466 |  |  | 12 (2.6) |  |

With the DerSimonian-Laird estimator 53 of 4,170 (1.3%) changed; with analyses whose stored weights matched a standard model 50 of 3,827 (1.3%); at metafor's default convergence tolerance 58 of 4,633 (1.3%).

Intervals for the headline percentages. All meta-analyses: 6.69% (percentile 6.01 to 7.37; BCa 6.01 to 7.36; leave-one-review-out range 6.60 to 6.75). Handbook-selected situation: 1.37% (percentile 0.82 to 1.99; BCa 0.91 to 2.17; leave-one-review-out range 1.21 to 1.39); 33 of 416 reviews contribute any change (at most 8 in one review), against 268 of 534 reviews (at most 41) for all meta-analyses. The intervals describe this collection; they do not estimate a population rate, and they do not reflect the post hoc choice of the Handbook-selected situation.

Under Paule-Mandel estimation q equals 1 whenever τ² is above zero, so the floor cannot act in that situation and the result is zero by construction. The p-values of the 56 changed meta-analyses (unfloored median 0.039; floored median 0.066; below 0.10 in 46) were computed from the stored estimates and half-widths on a t-distribution with k − 1 degrees of freedom. The 692 meta-analyses whose stored weights no standard model reproduced had a change rate of 7.1% (49 of 692) in the all-analyses comparison, close to the 6.7% overall.

## D. All-analyses results

**Table S2.** The scale factor q by situation. The floor acts when q is below 1. Quartiles of q (25th / 50th / 75th), percentage with q below 1 and below 0.5.

| Situation | n | q quartiles | q below 1, % | q below 0.5, % |
|---|---|---|---|---|
| All meta-analyses | 9,363 | 0.49 / 0.91 / 1.00 | 62.5 | 25.4 |
| Handbook text selects HKSJ (variance above zero, 3 or more studies) | 4,096 | 0.89 / 1.00 / 1.09 | 51.1 | 0.6 |
| Two studies | 2,900 | 0.12 / 0.63 / 1.00 | 61.2 | 45.6 |
| 3 or more studies, variance estimated as zero | 2,367 | 0.32 / 0.55 / 0.84 | 83.9 | 43.7 |

Excluded for lack of a single overall estimate (post hoc, `code/exclusion_sensitivity.py`, `results/exclusion_sensitivity.json`): 5,542 of 21,100 meta-analyses in the latest review versions, of which 3,264 (287 reviews) were identified, had two or more estimable studies and no observed-minus-expected data. The floor changed the conclusion in 268 of the 3,264 (8.2%); 1,049 had an unfloored interval that excluded no effect. Adding them to the 9,363 gives 894 of 12,627 (7.1%). Four meta-analyses in the latest versions have observed-minus-expected data; two of them had a single overall estimate and were excluded for that reason.

**Table S3.** How often the floor acts, how much it widens the interval, and the primary outcome. Width ratio: floored ÷ unfloored width, median (IQR), where q < 1. Primary outcome: the floor removes exclusion of the null; 95% CI from resampling reviews.

| Group | n | Floor acts, n (%) | Width ratio | Unfloored narrower than Wald, n (%) | Primary outcome, n (%) | 95% CI |
|---|---|---|---|---|---|---|
| All | 9,363 | 5,856 (62.5) | 1.26 (1.07–1.96) | 1,516 (16.2) | 626 (6.7) | 6.0–7.4 |
| 2 studies | 2,900 | 1,776 (61.2) | 2.27 (1.40–4.84) | 318 (11.0) | 286 (9.9) | 8.7–11.0 |
| 3–4 studies | 2,471 | 1,781 (72.1) | 1.28 (1.08–1.79) | 404 (16.3) | 203 (8.2) | 6.9–9.6 |
| 5–9 studies | 2,182 | 1,374 (63.0) | 1.13 (1.04–1.34) | 395 (18.1) | 93 (4.3) | 3.4–5.3 |
| ≥10 studies | 1,810 | 925 (51.1) | 1.07 (1.03–1.17) | 399 (22.0) | 44 (2.4) | 1.3–3.6 |
| Binary | 5,252 | 3,523 (67.1) | 1.32 (1.10–2.03) | 1,025 (19.5) | 402 (7.7) | 6.7–8.6 |
| Continuous | 3,250 | 1,844 (56.7) | 1.16 (1.04–1.92) | 345 (10.6) | 182 (5.6) | 4.5–6.9 |
| Generic inverse variance | 861 | 489 (56.8) | 1.20 (1.06–1.76) | 146 (17.0) | 42 (4.9) | 3.0–6.8 |
| Between-study variance zero | 4,143 | 3,762 (90.8) | 1.63 (1.26–2.89) | 1,289 (31.1) | 570 (13.8) | 12.4–15.2 |
| Between-study variance above zero | 5,220 | 2,094 (40.1) | 1.06 (1.02–1.12) | 227 (4.3) | 56 (1.1) | 0.7–1.6 |

**Table S4.** Meta-analyses whose 95% interval excludes the null, by method, n (%).

| Group | n | HKSJ unfloored | HKSJ floored | Wald-type | Handbook rule | Floored and Handbook disagree |
|---|---|---|---|---|---|---|
| All | 9,363 | 2,564 (27.4) | 1,938 (20.7) | 3,485 (37.2) | 2,979 (31.8) | 1,041 (11.1) |
| 2 studies | 2,900 | 304 (10.5) | 18 (0.6) | 661 (22.8) | 661 (22.8) | 643 (22.2) |
| 3–4 studies | 2,471 | 416 (16.8) | 213 (8.6) | 713 (28.9) | 481 (19.5) | 268 (10.8) |
| 5–9 studies | 2,182 | 708 (32.4) | 615 (28.2) | 930 (42.6) | 712 (32.6) | 97 (4.4) |
| ≥10 studies | 1,810 | 1,136 (62.8) | 1,092 (60.3) | 1,181 (65.2) | 1,125 (62.2) | 33 (1.8) |
| Handbook selects HKSJ | 4,096 | 1,508 (36.8) | 1,452 (35.4) | 2,014 (49.2) | 1,508 (36.8) | 56 (1.4) |
| Handbook selects Wald-type | 5,267 | 1,056 (20.0) | 486 (9.2) | 1,471 (27.9) | 1,471 (27.9) | 985 (18.7) |

**Table S5.** Disagreement about the null between floored HKSJ and the Handbook rule under four conventions of choosing one interval per analysis, n (%) of 9,363.

| Convention | Disagree, n (%) |
|---|---|
| HKSJ for all two-study analyses; otherwise as the Handbook rule | 684 (7.3) |
| Handbook rule (Figure 1 of the Technical Supplement [11]): Wald-type for two studies or a zero variance; HKSJ if variance above zero and three or more studies | 1,041 (11.1) |
| Handbook rule, with the zero-variance call made at metafor default tolerance | 957 (10.2) |
| Wald-type for two and three studies; HKSJ if variance above zero and four or more | 1,179 (12.6) |

Between-study variance estimated as zero is common here (44.2% of meta-analyses), and where it occurs 90.8% have q below 1; the figure of 62.5% for the floor acting mostly reflects this. Quantiles of the width ratio use the inverted-distribution-function definition without interpolation; the 35 meta-analyses with q = 0 have an infinite ratio that is kept at the top of the ordering. With interpolated quantiles the median among the 626 changed meta-analyses is 4.33 rather than 4.31, and the median where the floor acted is 1.264 with the infinite ratios kept and 1.259 with them dropped.

**Table S6.** The same results per meta-analysis and per review.

| Measure | Per meta-analysis, % (n = 9,363) | Reviews with at least one, n (%) | Mean within-review % | One analysis per review, n (%) |
|---|---|---|---|---|
| Floor changes conclusion (primary) | 6.7 | 268 (50.2) | 7.6 | 44 (8.2) |
| Floor acts | 62.5 | 511 (95.7) | 62.9 | 336 (62.9) |
| Unfloored narrower than Wald | 16.2 | 357 (66.9) | 15.4 | 76 (14.2) |
| Floored and Handbook disagree | 11.1 | 332 (62.2) | 12.9 | 74 (13.9) |

Ten reviews supplied 128 of the 626 changed meta-analyses (20.4%), from 1,315 of the 9,363 analyses. Without them the figure was 498 of 8,048 (6.2%; bootstrap 95% CI 5.5 to 6.9). A randomly chosen analysis per review gave a mean of 7.5% over 2,000 draws (2.5th to 97.5th percentile of draws 5.6 to 9.6); equal weighting of reviews gave 7.6%; the first analysis per review gave 8.2%. Among the 603 of the 626 with a finite unfloored interval, the unfloored p-value had quartiles 0.011, 0.025 and 0.038 (460, or 76.3%, between 0.01 and 0.05), and the floored p-value had quartiles 0.083, 0.143 and 0.291 (below 0.10 in 208, 34.5%; below 0.20 in 363; 0.5 or more in 55).

**Table S7.** Sensitivity analyses.

| Analysis | n | Floor acts, % | Width ratio, median (IQR) | Unfloored narrower than Wald, % | Primary outcome, n (%) | Floored and Handbook disagree, % |
|---|---|---|---|---|---|---|
| Main analysis (REML) | 9,363 | 62.5 | 1.26 (1.07–1.96) | 16.2 | 626 (6.7) | 11.1 |
| DerSimonian-Laird | 9,363 | 59.9 | 1.29 (1.08–2.04) | 16.2 | 629 (6.7) | 10.8 |
| Paule-Mandel | 9,363 | 43.5 | 1.55 (1.20–2.68) | 14.4 | 576 (6.2) | 10.2 |
| Odds ratio for all binary data | 9,341 | 62.8 | 1.25 (1.06–1.94) | 16.0 | 625 (6.7) | 11.2 |
| No repeated study label | 8,310 | 62.6 | 1.27 (1.07–1.99) | 15.7 | 555 (6.7) | 11.6 |
| Three or more studies | 6,463 | 63.1 | 1.15 (1.05–1.43) | 18.5 | 340 (5.3) | 6.2 |
| Overall-estimate rule ignored | 12,627 | 63.4 | 1.26 (1.07–1.94) | 17.8 | 894 (7.1) | 10.7 |
| Weights show random effects | 4,230 | 34.9 | 1.04 (1.02–1.09) | 2.6 | 32 (0.8) | 5.3 |
| Weights show fixed effect | 1,128 | 56.4 | 1.29 (1.07–2.17) | 11.4 | 64 (5.7) | 10.5 |
| One analysis per review | 534 | 62.9 | 1.26 (1.08–2.06) | 14.2 | 44 (8.2) | 13.9 |
| Only-event studies kept for risk ratios | 9,372 | 62.5 | 1.26 (1.07–1.96) | 16.2 | 624 (6.7) | 11.1 |
| Identical study data counted once per review | 7,868 | 63.0 | 1.29 (1.08–2.06) | 15.9 | 537 (6.8) | 11.4 |
| No study label shared within a review | 1,345 | 64.2 | 1.36 (1.10–2.56) | 14.5 | 122 (9.1) | 15.9 |
| Zero-width unfloored intervals removed | 9,328 | 62.4 | 1.26 (1.07–1.93) | 15.9 | 603 (6.5) | 11.1 |

![Two panels. Panel A: the floor acts in 61, 72, 63 and 51 per cent of meta-analyses with 2, 3 to 4, 5 to 9 and 10 or more studies; Cochran's Q divided by k minus 1 is below 1 in 61, 49, 33 and 20 per cent, against 68, 62, 58 and 55 expected without heterogeneity; unfloored HKSJ is narrower than Wald-type in 11, 16, 18 and 22 per cent. Panel B: the floor changes the conclusion in 9.9, 8.2, 4.3 and 2.4 per cent.](figures/figure2_frequency.png)

**Figure S1.** By number of studies. A: percentage in which the floor acts (q < 1); percentage in which Cochran's Q/(k − 1) is below 1, with the percentage expected if there were no heterogeneity (chi-square reference); and percentage in which unfloored HKSJ is narrower than the Wald-type interval. B: percentage in which the floor changes the conclusion, with 95% intervals from resampling reviews.

![Four cumulative curves on a log scale. The curve for 10 or more studies rises fastest, with a median ratio near 1.07; 5 to 9 studies near 1.13; 3 to 4 studies near 1.28; two studies far slower, with a median near 2.3 and a long tail beyond 10.](figures/figure3_width_ratio.png)

**Figure S2.** Cumulative distribution of the ratio of floored to unfloored interval width, among meta-analyses where the floor acts. The axis stops at 100; some two-study analyses lie beyond it, including those with identical estimates (infinite ratio).

![Grouped bars. With two studies: unfloored 10 per cent, floored under 1, Wald-type and Handbook rule 23. With 3 to 4 studies: 17, 9, 29 and 19. With 5 to 9: 32, 28, 43 and 33. With 10 or more: 63, 60, 65 and 62.](figures/figure4_methods.png)

**Figure S3.** Percentage of meta-analyses whose 95% interval excludes the null, by method and number of studies.

## E. Comparison with Jackson et al.

To check that our data behave like an earlier large sample, we took the first binary meta-analysis of each review with an overall estimate, used odds ratios and classified it as Jackson and colleagues did [7].

**Table S8.** Comparison with Jackson et al. [7] (first binary meta-analysis per review, odds ratio, REML), % of meta-analyses. Three or more studies: Jackson n = 1,376, present study n = 305. Two studies: n = 602 and 134. Jackson's groups 7 and 8 are combined. Last column: the present analyses refitted with metafor at its default convergence setting.

| Group | Jackson 2017 | Present study | Present study, metafor default |
|---|---|---|---|
| τ² > 0, q > 1 | 27.5 | 23.3 | 31.1 |
| τ² > 0, q ≤ 1, HKSJ wider than Wald-type | 29.8 | 27.9 | 30.8 |
| τ² > 0, q ≤ 1, HKSJ not wider | 3.9 | 3.9 | 3.9 |
| τ² = 0, q > 1 | 0.7 | 8.5 | 0.7 |
| τ² = 0, q ≤ 1, HKSJ wider | 15.6 | 20.0 | 17.0 |
| τ² = 0, q ≤ 1, HKSJ not wider | 22.5 | 16.4 | 16.4 |
| Two studies: τ² > 0 | 36.5 | 40.3 | 40.3 |
| Two studies: τ² = 0, HKSJ wider | 51.5 | 49.3 | 49.3 |
| Two studies: τ² = 0, HKSJ not wider | 12.0 | 10.4 | 10.4 |

The largest difference, a variance estimate of zero with q above 1 (8.5% against 0.7%), arose from numerical tolerance. Jackson and colleagues state that for six meta-analyses the REML estimator did not converge "using the metafor default settings", so they used those settings. At metafor's default convergence threshold (10⁻⁵), estimates that belong at zero can stop at a very small positive value; refitting our 305 analyses that way put 0.7% in this group.

## F. Software checks

Every eligible meta-analysis was refitted with metafor 5.0.1 in R 4.6.0 (REML with the convergence threshold tightened from 10⁻⁵ to 10⁻¹⁰). Unfloored and floored limits agreed with ours to a relative difference of 10⁻⁶ or less in 9,360 of 9,363 and 10⁻⁴ or less in 9,361; in the other two the likelihood had more than one peak and ours was the higher. The primary count from metafor output alone was also 626. DerSimonian-Laird results agreed throughout; Paule-Mandel variance estimates agreed after tightening metafor's root-finding tolerance. A second R script rebuilt the eligible set from the review files and refitted at metafor's default settings: it obtained the same 9,363 meta-analyses, 534 reviews and 63,284 study results and the same counts excluding the null (2,564 unfloored; 1,938 floored; 3,485 Wald-type; 626 changed). At default settings metafor estimated τ² as zero in 3,606 meta-analyses rather than 4,143; in the 538 where it left a very small positive value, the restricted likelihood was at least as high at zero. Study standard errors agreed with stored confidence limits within 0.1% for 63,126 of 63,282 study results (two had no usable limits).

## G. Simulation with known truth

Design as in the main text and the first simulation plan: k in {3, 5, 10, 20}, true τ² in {0, 0.05, 0.2, 0.5}, within-study variances uniform on 0.02 to 0.2, normal effects, true effect 0 for coverage and 0.3 for power, 10,000 replications per setting, seed 20261211. REML is solved by Brent root finding on the restricted-likelihood score (estimate zero if the score at zero is not positive), so a setting with several likelihood peaks would take one root. The simulation code and metafor agree to 5 × 10⁻¹² on three toy data sets (a small script comparison). Limits: normal effects and normal within-study variability, known variances unrelated to effects, one variance distribution, no sparse binary data, no small-study effects. It answers which interval is closer to nominal in these settings and nothing more.

**Table S9.** Simulation: power (% rejecting a null effect when the true effect is 0.3), median interval width relative to the Wald-type REML interval, and the percentage of replications with q below 1 and with estimated τ² equal to zero.

| Studies | True τ² | Power: Wald REML | Power: Wald DL | Power: HKSJ unfloored | Power: HKSJ floored | Width: HKSJ unfloored | Width: HKSJ floored | q below 1, % | τ² estimated zero, % |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 36.8 | 36.8 | 20.4 | 0.7 | 1.61 | 2.21 | 80.8 | 64.6 |
| 3 | 0.05 | 32.0 | 31.8 | 15.1 | 2.1 | 1.89 | 2.21 | 74.3 | 49.2 |
| 3 | 0.2 | 25.4 | 25.5 | 9.7 | 3.2 | 2.19 | 2.24 | 64.9 | 28.2 |
| 3 | 0.5 | 23.7 | 23.7 | 7.7 | 4.3 | 2.20 | 2.22 | 59.8 | 16.0 |
| 5 | 0 | 56.6 | 56.2 | 43.5 | 25.5 | 1.19 | 1.44 | 75.0 | 61.2 |
| 5 | 0.05 | 44.7 | 44.5 | 30.1 | 22.0 | 1.34 | 1.44 | 67.2 | 37.9 |
| 5 | 0.2 | 30.4 | 30.5 | 16.8 | 14.2 | 1.41 | 1.44 | 57.6 | 15.2 |
| 5 | 0.5 | 21.9 | 22.5 | 11.0 | 10.0 | 1.42 | 1.43 | 53.1 | 5.1 |
| 10 | 0 | 86.3 | 86.0 | 82.4 | 77.8 | 1.05 | 1.17 | 71.7 | 58.2 |
| 10 | 0.05 | 70.0 | 70.2 | 61.6 | 58.5 | 1.14 | 1.18 | 60.0 | 24.3 |
| 10 | 0.2 | 43.8 | 43.9 | 34.0 | 32.7 | 1.15 | 1.17 | 52.5 | 3.6 |
| 10 | 0.5 | 26.3 | 26.8 | 18.8 | 18.6 | 1.15 | 1.16 | 49.8 | 0.4 |
| 20 | 0 | 99.3 | 99.2 | 99.0 | 98.8 | 1.01 | 1.08 | 69.2 | 56.0 |
| 20 | 0.05 | 93.5 | 93.5 | 91.6 | 91.0 | 1.06 | 1.09 | 55.0 | 11.5 |
| 20 | 0.2 | 69.2 | 69.0 | 64.3 | 63.5 | 1.07 | 1.08 | 50.7 | 0.3 |
| 20 | 0.5 | 41.7 | 41.9 | 36.9 | 36.5 | 1.07 | 1.07 | 51.2 | 0.0 |

### G2. Binary-outcome simulation

The second simulation plan was written, and its file hash saved, before the run; it was run as written (seed 20261212). Control risk 0.10 or 0.02, k in {3, 5, 10}, true τ² of the log odds ratio in {0, 0.1, 0.4}, per-arm size log-uniform from 20 to 400, equal arms and fixed control risk across studies, 0.5 added to every cell of a study only if a cell is zero, studies with no events or only events in both arms excluded, replications with fewer than two usable studies discarded (at most 3.0%, with k = 3 and risk 0.02; 0.1% or less with more studies). Limits: no baseline-risk variation, no small-study effects, no exact or beta-binomial methods; the intervals use the continuity-corrected log odds ratio, as in the data analysis. The Wald-type interval over-covers here under sparse events with little heterogeneity, which is why a conservative floor looks less costly there than with normal effects.

**Table S10.** Binary-outcome simulation (log odds ratio; unequal study sizes): coverage (%) of the 95% interval for the true effect, power (%) against a true log odds ratio of 0.7, percentage of replications with a zero cell (0.5 added) and percentage discarded (fewer than two usable studies). 10,000 replications per row; Monte Carlo standard error 0.4 percentage points or less.

| Control risk | Studies | True τ² | Cov: Wald REML | Cov: Wald DL | Cov: HKSJ unfloored | Cov: HKSJ floored | Power: unfloored | Power: floored | Zero cell, % | Discarded, % |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 3 | 0 | 98.4 | 98.4 | 94.3 | 100.0 | 15.2 | 0.0 | 60 | 2.9 |
| 0.02 | 3 | 0.1 | 97.4 | 97.4 | 93.8 | 100.0 | 15.8 | 0.1 | 61 | 3.0 |
| 0.02 | 3 | 0.4 | 94.7 | 94.8 | 93.6 | 100.0 | 14.8 | 1.1 | 64 | 3.0 |
| 0.02 | 5 | 0 | 98.2 | 98.1 | 94.8 | 99.9 | 33.0 | 9.2 | 78 | 0.1 |
| 0.02 | 5 | 0.1 | 97.4 | 97.5 | 94.7 | 99.9 | 30.6 | 11.9 | 79 | 0.0 |
| 0.02 | 5 | 0.4 | 93.7 | 94.0 | 93.8 | 99.2 | 28.1 | 15.8 | 80 | 0.0 |
| 0.02 | 10 | 0 | 98.0 | 98.0 | 95.7 | 99.4 | 68.5 | 53.1 | 95 | 0.0 |
| 0.02 | 10 | 0.1 | 97.0 | 97.0 | 94.9 | 99.1 | 64.2 | 52.5 | 95 | 0.0 |
| 0.02 | 10 | 0.4 | 92.5 | 92.5 | 92.5 | 96.2 | 58.3 | 51.6 | 96 | 0.0 |
| 0.1 | 3 | 0 | 96.9 | 97.0 | 95.5 | 100.0 | 39.7 | 10.0 | 8 | 0.0 |
| 0.1 | 3 | 0.1 | 91.8 | 92.1 | 94.3 | 99.9 | 29.6 | 12.2 | 8 | 0.0 |
| 0.1 | 3 | 0.4 | 86.1 | 86.7 | 93.6 | 99.2 | 19.4 | 11.0 | 12 | 0.0 |
| 0.1 | 5 | 0 | 96.7 | 96.7 | 95.0 | 99.7 | 80.0 | 73.3 | 12 | 0.0 |
| 0.1 | 5 | 0.1 | 92.0 | 92.2 | 93.6 | 98.3 | 62.5 | 56.3 | 14 | 0.0 |
| 0.1 | 5 | 0.4 | 87.3 | 87.6 | 92.5 | 95.6 | 39.6 | 36.2 | 18 | 0.0 |
| 0.1 | 10 | 0 | 96.6 | 96.7 | 95.2 | 98.6 | 99.2 | 99.0 | 24 | 0.0 |
| 0.1 | 10 | 0.1 | 92.8 | 92.9 | 93.6 | 96.1 | 95.3 | 94.7 | 27 | 0.0 |
| 0.1 | 10 | 0.4 | 89.3 | 89.6 | 92.4 | 93.4 | 76.1 | 75.1 | 33 | 0.0 |

### G3. Two studies (post hoc)

Added post hoc on 12 December 2026, because two-study analyses supply 286 of the 626 changed meta-analyses. These runs used the generating models, estimators and 10,000 replications of G and G2, with k = 2 and new seeds. There was no separate written plan.

**Table S11.** Simulations with two studies (post hoc): coverage (%) of the 95% interval and power (%; true effect 0.3 for normal effects, true log odds ratio 0.7 for binary outcomes). 10,000 replications per row; replications with fewer than two usable studies discarded.

| Design | Control risk | True τ² | Cov: Wald REML | Cov: Wald DL | Cov: HKSJ unfloored | Cov: HKSJ floored | Power: unfloored | Power: floored |
|---|---|---|---|---|---|---|---|---|
| normal | not applicable | 0 | 96.1 | 96.1 | 94.7 | 100.0 | 10.1 | 0.00 |
| normal | not applicable | 0.05 | 90.5 | 90.5 | 95.3 | 100.0 | 7.5 | 0.00 |
| normal | not applicable | 0.2 | 83.1 | 83.1 | 94.8 | 100.0 | 6.6 | 0.00 |
| normal | not applicable | 0.5 | 77.8 | 77.8 | 94.3 | 100.0 | 6.5 | 0.03 |
| binary | 0.02 | 0 | 98.6 | 98.6 | 94.2 | 100.0 | 9.9 | 0.00 |
| binary | 0.02 | 0.1 | 97.6 | 97.6 | 93.9 | 100.0 | 10.2 | 0.00 |
| binary | 0.02 | 0.4 | 94.6 | 94.6 | 93.1 | 100.0 | 9.6 | 0.00 |
| binary | 0.1 | 0 | 96.7 | 96.7 | 95.9 | 100.0 | 15.2 | 0.00 |
| binary | 0.1 | 0.1 | 91.8 | 91.8 | 94.9 | 100.0 | 12.8 | 0.00 |
| binary | 0.1 | 0.4 | 84.5 | 84.5 | 94.4 | 100.0 | 10.3 | 0.02 |

### G4. One large study among small ones (post hoc)

Added after review. Plan: normal effects; within-study variance 0.02 for one study and 0.2 for the other k − 1; k = 3, 5, 10 or 20; true τ² = 0, 0.05, 0.2 or 0.5; true effect 0 (0.3 for power); 10,000 replications per setting; seed 20261217. All 16 settings are shown. They are not included in the count of 34 settings in the main text.

**Table S12.** One large study among small ones (post hoc): coverage (%) of the 95% interval and power (%; true effect 0.3). 10,000 replications per row.

| Studies | True τ² | Cov: Wald REML | Cov: Wald DL | Cov: HKSJ unfloored | Cov: HKSJ floored | Power: unfloored | Power: floored |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 96.7 | 96.8 | 95.1 | 100.0 | 26.7 | 1.5 |
| 3 | 0.05 | 85.3 | 85.4 | 90.7 | 99.5 | 22.4 | 6.5 |
| 3 | 0.2 | 79.5 | 79.6 | 89.6 | 96.8 | 16.2 | 8.2 |
| 3 | 0.5 | 79.0 | 79.2 | 90.6 | 94.7 | 11.6 | 7.4 |
| 5 | 0 | 96.1 | 96.4 | 95.1 | 99.6 | 46.2 | 28.2 |
| 5 | 0.05 | 88.8 | 88.9 | 91.2 | 96.6 | 32.1 | 23.4 |
| 5 | 0.2 | 85.5 | 85.5 | 90.6 | 93.9 | 19.9 | 16.4 |
| 5 | 0.5 | 86.4 | 86.3 | 92.8 | 94.0 | 12.8 | 11.3 |
| 10 | 0 | 95.8 | 96.1 | 94.7 | 98.4 | 68.3 | 61.1 |
| 10 | 0.05 | 91.0 | 91.0 | 91.7 | 95.0 | 50.9 | 46.2 |
| 10 | 0.2 | 90.3 | 90.3 | 92.7 | 93.8 | 31.8 | 30.1 |
| 10 | 0.5 | 91.1 | 90.8 | 94.3 | 94.7 | 18.6 | 18.0 |
| 20 | 0 | 95.8 | 96.0 | 94.9 | 97.1 | 89.7 | 87.9 |
| 20 | 0.05 | 92.8 | 92.5 | 93.4 | 94.9 | 77.6 | 76.0 |
| 20 | 0.2 | 92.8 | 92.8 | 94.3 | 94.6 | 54.3 | 53.5 |
| 20 | 0.5 | 92.9 | 92.5 | 94.4 | 94.5 | 34.0 | 33.6 |

### G5. RevMan's decision rule (post hoc)

Added after review. Plan: SIMULATION_PLAN_4.md (its hash was saved before the run). The rule of Figure 1 of the Technical Supplement [11] was applied to exactly the data sets of the 16 normal-effects and 18 binary settings (same seeds); the coverage of unfloored and floored HKSJ was recounted in the same run and equalled the saved results in every setting. No Cochrane data were used.

**Table S13.** RevMan's decision rule from Figure 1 of the Technical Supplement [11] (post hoc; plan SIMULATION_PLAN_4.md, written before the run): Wald-type interval with REML variance if the estimated variance is zero or there are two studies, otherwise unfloored HKSJ. Same simulated data sets as Tables 3 and S10 (same seeds); coverage (%) of the 95% interval for the true effect, power (%; true effect 0.3 for normal effects, true log odds ratio 0.7 for binary outcomes) and percentage of replications in which the rule used the Wald-type interval. 10,000 replications per row.

| Design | Control risk | Studies | True τ² | Coverage | Power | Wald-type used, % |
|---|---|---|---|---|---|---|
| normal | not applicable | 3 | 0 | 96.7 | 29.2 | 64.6 |
| normal | not applicable | 3 | 0.05 | 93.5 | 22.7 | 49.2 |
| normal | not applicable | 3 | 0.2 | 91.7 | 14.0 | 28.2 |
| normal | not applicable | 3 | 0.5 | 92.1 | 10.5 | 16.0 |
| normal | not applicable | 5 | 0 | 96.9 | 46.6 | 61.2 |
| normal | not applicable | 5 | 0.05 | 94.2 | 31.9 | 37.9 |
| normal | not applicable | 5 | 0.2 | 93.3 | 17.8 | 15.2 |
| normal | not applicable | 5 | 0.5 | 94.2 | 11.3 | 5.1 |
| normal | not applicable | 10 | 0 | 96.6 | 82.2 | 58.2 |
| normal | not applicable | 10 | 0.05 | 94.2 | 61.8 | 24.3 |
| normal | not applicable | 10 | 0.2 | 94.7 | 34.1 | 3.6 |
| normal | not applicable | 10 | 0.5 | 94.7 | 18.9 | 0.4 |
| normal | not applicable | 20 | 0 | 96.2 | 99.0 | 56.0 |
| normal | not applicable | 20 | 0.05 | 94.6 | 91.6 | 11.5 |
| normal | not applicable | 20 | 0.2 | 94.6 | 64.3 | 0.3 |
| normal | not applicable | 20 | 0.5 | 95.0 | 36.9 | 0.0 |
| binary | 0.02 | 3 | 0 | 98.4 | 19.7 | 82.5 |
| binary | 0.02 | 3 | 0.1 | 97.5 | 21.3 | 79.2 |
| binary | 0.02 | 3 | 0.4 | 95.1 | 21.8 | 71.7 |
| binary | 0.02 | 5 | 0 | 98.2 | 33.2 | 77.7 |
| binary | 0.02 | 5 | 0.1 | 97.5 | 33.2 | 71.7 |
| binary | 0.02 | 5 | 0.4 | 94.5 | 30.9 | 59.4 |
| binary | 0.02 | 10 | 0 | 98.1 | 65.1 | 80.9 |
| binary | 0.02 | 10 | 0.1 | 97.2 | 63.2 | 71.6 |
| binary | 0.02 | 10 | 0.4 | 93.4 | 58.8 | 51.3 |
| binary | 0.1 | 3 | 0 | 97.2 | 56.6 | 68.0 |
| binary | 0.1 | 3 | 0.1 | 93.1 | 41.1 | 54.5 |
| binary | 0.1 | 3 | 0.4 | 90.0 | 25.9 | 37.9 |
| binary | 0.1 | 5 | 0 | 97.0 | 83.1 | 66.4 |
| binary | 0.1 | 5 | 0.1 | 93.7 | 65.0 | 46.4 |
| binary | 0.1 | 5 | 0.4 | 91.2 | 41.0 | 23.8 |
| binary | 0.1 | 10 | 0 | 96.8 | 99.3 | 64.9 |
| binary | 0.1 | 10 | 0.1 | 93.7 | 95.4 | 31.7 |
| binary | 0.1 | 10 | 0.4 | 92.0 | 76.2 | 9.1 |

## H. Reporting guidance, item by item

Murad and Wang [16] adapted the PRISMA items to meta-epidemiological studies (their Table 1, 24 items). Each item is listed with its status in this paper: Met, Partly met or Not met (with the reason), or Not applicable (with the reason). This is our own assessment, not a checklist verified by anyone else.

| # | Murad and Wang item | Status | Where, or reason |
|---|---|---|---|
| 1 | Title: identify the report as a meta-epidemiological study | Partly met | Not in the title; stated in the Abstract (Methods) and the article type line |
| 2 | Structured summary (background, goal, data sources, selection, synthesis methods, results, limitations, conclusions, implications) | Partly met | Structured abstract with background, objective, methods, results, conclusions; limitations are not in the abstract because of the 350-word limit |
| 3 | Rationale in the context of what is known | Met | Introduction |
| 4 | Explicit goal and the hypothesis tested | Partly met | Aims stated (Introduction, last paragraph); no formal hypothesis was tested, the primary outcome is a descriptive percentage |
| 5 | Protocol: whether one exists and where | Partly met | Analysis plan and simulation plans exist (Methods: Design and plan; section A); no external time stamp; not registered |
| 6 | Eligibility criteria with rationale | Met | Methods: Data; rationale for the single-overall-estimate restriction given there |
| 7 | Information sources, dates of coverage, search date | Partly met | Source (Pairwise70, commit) stated; retrieval dates [OWNER TO CONFIRM] |
| 8 | Full search strategy | Not applicable | No search was run; the whole collection was analysed (Methods: Data; Limitations) |
| 9 | Study selection process (reviewers, duplicate) | Not applicable | Eligibility was applied by code, not by reviewers; Figure 1 gives the counts |
| 10 | Data collection process, manipulation and confirmation of data | Partly met | Automated reading and recomputation of study estimates; metafor re-fit of all 9,363 (section F); stored study data were not compared with trial reports (Limitations) |
| 11 | Data items, assumptions and imputations | Met | Methods: Data (effect measures, half-unit correction, exclusions) |
| 12 | Risk of bias assessment, if relevant | Not applicable | Not assessed: the comparison is of arithmetic on the same stored data |
| 13 | Principal summary measures and their meaning and direction | Met | Methods: Intervals and Outcomes (change = unfloored interval excludes no effect and floored includes it) |
| 14 | Synthesis methods, assumptions, simulation modelling, prespecified or not | Met | Methods: Intervals, Outcomes and analysis, Simulation; section A lists what was post hoc |
| 15 | Study selection results with reasons, flow diagram, inter-reviewer agreement | Partly met | Figure 1 and the added exclusion analysis (section D); agreement not applicable (no human selection) |
| 16 | Characteristics of each study, with citations | Partly met | Table 1 gives characteristics of the meta-analyses in aggregate; per-analysis lists are not distributed (Cochrane content) [OWNER TO CONFIRM] |
| 17 | Risk of bias within studies | Not applicable | See item 12 |
| 18 | Data elements from each study | Not met | Not distributed (Cochrane content; permission scope open); aggregate results only |
| 19 | Results of synthesis with precision, consistency, validity of assumptions | Met | Results; Tables 2, S1 to S13; section F checks |
| 20 | Additional analyses, sensitivity, subgroup | Met | Sections C, D, E, G; post hoc analyses labelled |
| 21 | Summary of evidence, comparison with existing knowledge, certainty | Partly met | Discussion; certainty given narratively, no formal grading |
| 22 | Limitations at research-methodology level, such as reporting or publication bias | Partly met | Limitations; publication bias was not assessed because the files are not a sample of the Library and no inference to a population is made |
| 23 | Interpretation and implications for research and practice | Met | Discussion (authors and software should state the variant used) |
| 24 | Funding and the role of funders | Partly met | Declarations; funding [OWNER TO CONFIRM] |

Count: Met 8 (items 3, 6, 11, 13, 14, 19, 20, 23), Partly met 11 (1, 2, 4, 5, 7, 10, 15, 16, 21, 22, 24), Not applicable 4 (8, 9, 12, 17), Not met 1 (18).

### Simulation reporting (ADEMP, Morris, White and Crowther [21])

| ADEMP element | Content | Where |
|---|---|---|
| Aims | Compare the coverage of the Wald-type, unfloored HKSJ and floored HKSJ intervals when the true effect is known | Methods: Simulations |
| Data-generating mechanisms | Normal effects (k = 3, 5, 10, 20; tau2 = 0, 0.05, 0.2, 0.5); binary outcomes (k = 3, 5, 10; tau2 = 0, 0.1, 0.4; control risk 0.10 or 0.02); post hoc: k = 2, one large study, RevMan rule applied to the planned data sets | Methods: Simulations; section G |
| Estimand | The true average effect (zero; 0.3 or 0.7 for power) | Methods: Simulations |
| Methods | Wald-type interval with REML and with DerSimonian-Laird variance; unfloored and floored HKSJ with REML variance; RevMan decision rule (post hoc) | Methods: Simulations |
| Performance measures | Coverage with Monte Carlo standard error (primary); power; percentage discarded (binary); post hoc: distance from 95%, count of settings differing by more than 1.96 Monte Carlo standard errors, and coverage no worse than nominal (not below 95% by more than 1.96 Monte Carlo standard errors) | Methods: Simulations; Results; Tables 3, S10 to S13 |

## I. Earlier public note

An earlier note by the same author in a public code repository reported a median width ratio of 3.64 among meta-analyses with no estimated heterogeneity and said that the Handbook requires the floor; both statements are wrong (a data-loading fault; the Handbook text describes no floor). On the corrected data the median is 1.52 (4,108 analyses) and the conclusion changes in 13.3%.
