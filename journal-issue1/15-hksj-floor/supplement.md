# Supplement to: Does a floor on the Hartung-Knapp variance change conclusions? Evidence from Cochrane meta-analyses

Reference numbers are those of the main article. Table and figure numbers here carry the prefix S.

## A. Analysis plan and what changed after results were seen

A written analysis plan (`ANALYSIS_PLAN.md`) was dated 9 December 2026, about 00:11 UTC, before any estimate for this analysis was computed. It is not a registration. It was written after an earlier, faulty analysis by the same author of the same collection, knowing that analysis' results, a rough partial re-check, the results of Jackson and colleagues [7], the Handbook text, and the structure (file and row counts, column names, data types) of the data. The plan's primary outcome was the percentage of all eligible meta-analyses in which the floor changes the conclusion about the null.

Changes and additions after results were seen (all listed with their reasons in the plan file): the split by what the Handbook text selects; the subset whose stored weights match only a fixed-effect model; exclusion of rows marked as subgroup-only from the overall pool; coding "q < 1" as q < 1 − 10⁻⁸; solving REML by a grid search followed by bisection; refitting Paule-Mandel in metafor at a tighter tolerance; four further sensitivity analyses (only-event studies kept for risk ratios; identical study data counted once within a review; no study label shared within a review; zero-width intervals removed); alternative readings of the Handbook rule; and, in later versions, the analysis of the Handbook-selected situation as a secondary analysis, its variance-estimator, weights-matching and tolerance checks (Table S7), the distribution of q by situation, the leave-ten-reviews-out analysis, bias-corrected and accelerated intervals, and the p-value analysis. These are post hoc. The primary outcome (all eligible meta-analyses) and the eligibility rules of the plan were not changed. Two simulation plans (`SIMULATION_PLAN.md` and, for binary outcomes, `SIMULATION_PLAN_2.md`, file hashes in `results/plan_sim_sha256_before_run.txt` and `results/plan2_sha256_before_run.txt`) were each written before the first simulated data set of that simulation; both designs were run as written. The binary simulation was added after an editor's report pointed out that normal-effects settings do not represent sparse binary data.

## B. What the Handbook and related sources say, and what we did not find

Sources were read on 9 and 10 December 2026; short quotations, URLs and access dates are in `results/web_sources/web_sources.md`.

- Cochrane Handbook version 6.5.1, chapter 10 (last updated November 2026; version line and section headings re-read on 10 December 2026): section 10.10.4.3 is titled "Prediction intervals from a random-effects meta-analysis" and is not about HKSJ; the sections on HKSJ are 10.10.4.4, "Implementing random-effects meta-analyses", and 10.10.4.5, "Interpretation of random-effects meta-analysis with few studies". The whole page text was passed through a web-text tool in two parts. Section 10.10.4.4 says the RevMan default is the Wald-type interval, that HKSJ can give overly narrow intervals when the between-study variance is estimated as zero, and that "users are prompted to use the HKSJ method when the between-study estimate is greater than zero". Section 10.10.4.5 says "Excessively wide confidence intervals are not uncommon when using the HKSJ method with two (or even three) studies." We found no floor, no max(1, q) form, and no use of "ad hoc" or "modified" for HKSJ. This is a negative finding from a tool summary of the page, not a character-level search.
- The 2023 Cochrane Statistical Methods Group presentation [11]: slide 13 tabulates "modified HKSJ with q* = max{q, 1}" beside the Wald-type and HKSJ methods; slide 15 recommends HKSJ as the default when there are more than two studies and the heterogeneity variance is above zero, the Wald-type method in the absence of heterogeneity, and both methods for two studies. The modified method is not among the recommendations.
- RevMan's own computational documentation was not found. What RevMan's software calculates is therefore not established by this study (a short test is in the human steps file).
- metafor documentation: `test="adhoc"` is the Knapp-Hartung method with the restriction that the adjustment can never give standard errors smaller than the unadjusted ones, citing section 4.3 of Jackson et al. [7]; `test="knha"` has no such restriction. The page does not mention max(1, q).
- Röver et al. [8] (abstract): "Use of the modified mKH procedure is recommended, especially when only a few studies contribute to the meta-analysis and the involved studies' precisions (standard errors) vary." The attribution of the modification to Knapp and Hartung [9] was taken from secondary sources; the abstract of [9] does not mention it and its full text was not read.
- Searches: targeted PubMed, Europe PMC and web searches only, not systematic. An independent editor-panel search (PubMed) found two methods papers on HKSJ performance (PMIDs 24548571 and 26573817) and no study measuring the floor's effect across Cochrane data.

## C. Handbook-selected situation (post hoc): sensitivity

**Table S7.** Handbook-selected situation (variance above zero, three or more studies): sensitivity of the number of meta-analyses and of the change in conclusion to the variance estimator, to the convergence tolerance, to stored weights, to number of studies and to data type.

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

With the DerSimonian-Laird estimator 53 of 4,170 (1.3%) changed; with analyses whose stored weights matched a standard model 50 of 3,827 (1.3%); at metafor's default convergence tolerance 58 of 4,633 (1.3%). Under Paule-Mandel estimation q equals 1 whenever τ² is above zero, so the floor cannot act.

Intervals for the headline percentages. All meta-analyses: 6.69% (percentile 6.01 to 7.37; BCa 6.01 to 7.36; leave-one-review-out range 6.60 to 6.75). Handbook-selected situation: 1.37% (percentile 0.82 to 1.99; BCa 0.91 to 2.17; leave-one-review-out range 1.21 to 1.39); 33 of 416 reviews contribute any change (at most 8 in one review), against 268 of 534 reviews (at most 41) for all meta-analyses. The intervals describe this collection; they do not estimate a population rate, and they do not reflect the post hoc choice of the Handbook-selected situation (`results/round6.json`).

Under Paule-Mandel estimation q equals 1 whenever τ² is above zero, so the floor cannot act in that situation and the result is zero by construction. The p-values of the 56 changed meta-analyses (unfloored median 0.039; floored median 0.066; below 0.10 in 46) were computed from the stored estimates and half-widths on a t-distribution with k − 1 degrees of freedom (`code/round5.py`). The 692 meta-analyses whose stored weights no standard model reproduced had a change rate of 7.1% (49 of 692) in the all-analyses comparison, close to the 6.7% overall.

## D. All-analyses results

**Table S1.** How often the floor acts, how much it widens the interval, and the primary outcome. Width ratio: floored ÷ unfloored width, median (IQR), where q < 1. Primary outcome: the floor removes exclusion of the null; 95% CI from resampling reviews.

| Group | n | Floor acts, n (%) | Width ratio | Unfloored narrower than Wald, n (%) | Primary outcome, n (%) | 95% CI |
|---|---|---|---|---|---|---|
| All | 9,363 | 5,856 (62.5) | 1.26 (1.07–1.96) | 1,516 (16.2) | 626 (6.7) | 6.0–7.4 |
| 2 studies | 2,900 | 1,776 (61.2) | 2.27 (1.40–4.84) | 318 (11.0) | 286 (9.9) | 8.6–11.1 |
| 3–4 studies | 2,471 | 1,781 (72.1) | 1.28 (1.08–1.79) | 404 (16.3) | 203 (8.2) | 6.9–9.6 |
| 5–9 studies | 2,182 | 1,374 (63.0) | 1.13 (1.04–1.34) | 395 (18.1) | 93 (4.3) | 3.4–5.3 |
| ≥10 studies | 1,810 | 925 (51.1) | 1.07 (1.03–1.17) | 399 (22.0) | 44 (2.4) | 1.3–3.6 |
| Binary | 5,252 | 3,523 (67.1) | 1.32 (1.10–2.03) | 1,025 (19.5) | 402 (7.7) | 6.7–8.6 |
| Continuous | 3,250 | 1,844 (56.7) | 1.16 (1.04–1.92) | 345 (10.6) | 182 (5.6) | 4.5–6.9 |
| Generic inverse variance | 861 | 489 (56.8) | 1.20 (1.06–1.76) | 146 (17.0) | 42 (4.9) | 3.0–6.8 |
| Between-study variance zero | 4,143 | 3,762 (90.8) | 1.63 (1.26–2.89) | 1,289 (31.1) | 570 (13.8) | 12.4–15.2 |
| Between-study variance above zero | 5,220 | 2,094 (40.1) | 1.06 (1.02–1.12) | 227 (4.3) | 56 (1.1) | 0.7–1.6 |

**Table S2.** Meta-analyses whose 95% interval excludes the null, by method, n (%).

| Group | n | HKSJ unfloored | HKSJ floored | Wald-type | Handbook rule | Floored and Handbook disagree |
|---|---|---|---|---|---|---|
| All | 9,363 | 2,564 (27.4) | 1,938 (20.7) | 3,485 (37.2) | 2,979 (31.8) | 1,041 (11.1) |
| 2 studies | 2,900 | 304 (10.5) | 18 (0.6) | 661 (22.8) | 661 (22.8) | 643 (22.2) |
| 3–4 studies | 2,471 | 416 (16.8) | 213 (8.6) | 713 (28.9) | 481 (19.5) | 268 (10.8) |
| 5–9 studies | 2,182 | 708 (32.4) | 615 (28.2) | 930 (42.6) | 712 (32.6) | 97 (4.4) |
| ≥10 studies | 1,810 | 1,136 (62.8) | 1,092 (60.3) | 1,181 (65.2) | 1,125 (62.2) | 33 (1.8) |
| Handbook selects HKSJ | 4,096 | 1,508 (36.8) | 1,452 (35.4) | 2,014 (49.2) | 1,508 (36.8) | 56 (1.4) |
| Handbook selects Wald-type | 5,267 | 1,056 (20.0) | 486 (9.2) | 1,471 (27.9) | 1,471 (27.9) | 985 (18.7) |

**Table S3.** Disagreement about the null between floored HKSJ and the Handbook rule under four conventions for turning the Handbook text into one interval per analysis, n (%) of 9,363.

| Convention | Disagree, n (%) |
|---|---|
| HKSJ for all two-study analyses; otherwise as the main rule | 684 (7.3) |
| Main rule: Wald-type for two studies; HKSJ if variance above zero and three or more studies | 1,041 (11.1) |
| Main rule, with the zero-variance call made at metafor default tolerance | 957 (10.2) |
| Wald-type for two and three studies; HKSJ if variance above zero and four or more | 1,179 (12.6) |

Between-study variance estimated as zero is common here (44.2% of meta-analyses), and where it occurs 90.8% have q below 1; the figure of 62.5% for the floor acting mostly reflects this. Quantiles of the width ratio use the inverted-distribution-function definition without interpolation; the 35 meta-analyses with q = 0 have an infinite ratio that is kept at the top of the ordering. With interpolated quantiles the median among the 626 changed meta-analyses is 4.33 rather than 4.31, and the median where the floor acted is 1.264 with the infinite ratios kept and 1.259 with them dropped.

**Table S4.** The same results per meta-analysis and per review.

| Measure | Per meta-analysis, % (n = 9,363) | Reviews with at least one, n (%) | Mean within-review % | One analysis per review, n (%) |
|---|---|---|---|---|
| Floor changes conclusion (primary) | 6.7 | 268 (50.2) | 7.6 | 44 (8.2) |
| Floor acts | 62.5 | 511 (95.7) | 62.9 | 336 (62.9) |
| Unfloored narrower than Wald | 16.2 | 357 (66.9) | 15.4 | 76 (14.2) |
| Floored and Handbook disagree | 11.1 | 332 (62.2) | 12.9 | 74 (13.9) |

Ten reviews supplied 128 of the 626 changed meta-analyses (20.4%), from 1,315 of the 9,363 analyses. Without them the figure was 498 of 8,048 (6.2%; bootstrap 95% CI 5.5 to 6.9). A randomly chosen analysis per review gave a mean of 7.5% over 2,000 draws (2.5th to 97.5th percentile of draws 5.6 to 9.6); equal weighting of reviews gave 7.6%; the first analysis per review gave 8.2%. Among the 603 of the 626 with a finite unfloored interval, the unfloored p-value had quartiles 0.011, 0.025 and 0.038 (460, or 76.3%, between 0.01 and 0.05), and the floored p-value had quartiles 0.083, 0.143 and 0.291 (below 0.10 in 208, 34.5%; below 0.20 in 363; 0.5 or more in 55).

**Table S5.** Sensitivity analyses.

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

**Table S6.** Comparison with Jackson et al. [7] (first binary meta-analysis per review, odds ratio, REML), % of meta-analyses. Three or more studies: Jackson n = 1,376, present study n = 305. Two studies: n = 602 and 134. Jackson's groups 7 and 8 are combined. Last column: the present analyses refitted with metafor at its default convergence setting.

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

Design as in the main text and in `SIMULATION_PLAN.md`: k in {3, 5, 10, 20}, true τ² in {0, 0.05, 0.2, 0.5}, within-study variances uniform on 0.02 to 0.2, normal effects, true effect 0 for coverage and 0.3 for power, 10,000 replications per setting, seed 20261211. REML is solved by Brent root finding on the restricted-likelihood score (estimate zero if the score at zero is not positive), so a setting with several likelihood peaks would take one root. The simulation code and metafor agree to 5 × 10⁻¹² on three toy data sets (`results/toy_check.txt`). Limits: normal effects and normal within-study variability, known variances unrelated to effects, one variance distribution, no sparse binary data, no small-study effects. It answers which interval is closer to nominal in these settings and nothing more.

**Table S8.** Simulation: power (% rejecting a null effect when the true effect is 0.3), median interval width relative to the Wald-type REML interval, and the percentage of replications with q below 1 and with estimated τ² equal to zero.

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

Plan: `SIMULATION_PLAN_2.md` (hash in `results/plan2_sha256_before_run.txt`, written before the run; run as written, seed 20261212, code `code/simulate2.py`, output `results/simulation2.csv`). Control risk 0.10 or 0.02, k in {3, 5, 10}, true τ² of the log odds ratio in {0, 0.1, 0.4}, per-arm size log-uniform from 20 to 400, equal arms and fixed control risk across studies, 0.5 added to every cell of a study only if a cell is zero, studies with no events or only events in both arms excluded, replications with fewer than two usable studies discarded (at most 3.0%, only with k = 3 and risk 0.02). Limits: no baseline-risk variation, no small-study effects, no exact or beta-binomial methods; the intervals use the continuity-corrected log odds ratio, as in the data analysis. The Wald-type interval over-covers under sparse events here, which is why a conservative floor looks less costly there than with normal effects.

**Table S9.** Binary-outcome simulation (log odds ratio; unequal study sizes): coverage (%) of the 95% interval for the true effect, power (%) against a true log odds ratio of 0.7, percentage of replications with a zero cell (0.5 added) and percentage discarded (fewer than two usable studies). 10,000 replications per row; Monte Carlo standard error 0.4 percentage points or less.

| Control risk | Studies | True τ² | Cov: Wald REML | Cov: Wald DL | Cov: HKSJ unfloored | Cov: HKSJ floored | Power: unfloored | Power: floored | Zero cell, % | Discarded, % |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 3 | 0 | 98.4 | 98.4 | 94.3 | 100.0 | 15.2 | 0.0 | 8 | 0.0 |
| 0.02 | 3 | 0.1 | 97.4 | 97.4 | 93.8 | 100.0 | 15.8 | 0.1 | 60 | 2.9 |
| 0.02 | 3 | 0.4 | 94.7 | 94.8 | 93.6 | 100.0 | 14.8 | 1.1 | 8 | 0.0 |
| 0.02 | 5 | 0 | 98.2 | 98.1 | 94.8 | 99.9 | 33.0 | 9.2 | 61 | 3.0 |
| 0.02 | 5 | 0.1 | 97.4 | 97.5 | 94.7 | 99.9 | 30.6 | 11.9 | 12 | 0.0 |
| 0.02 | 5 | 0.4 | 93.7 | 94.0 | 93.8 | 99.2 | 28.1 | 15.8 | 64 | 3.0 |
| 0.02 | 10 | 0 | 98.0 | 98.0 | 95.7 | 99.4 | 68.5 | 53.1 | 12 | 0.0 |
| 0.02 | 10 | 0.1 | 97.0 | 97.0 | 94.9 | 99.1 | 64.2 | 52.5 | 78 | 0.1 |
| 0.02 | 10 | 0.4 | 92.5 | 92.5 | 92.5 | 96.2 | 58.3 | 51.6 | 14 | 0.0 |
| 0.1 | 3 | 0 | 96.9 | 97.0 | 95.5 | 100.0 | 39.7 | 10.0 | 79 | 0.0 |
| 0.1 | 3 | 0.1 | 91.8 | 92.1 | 94.3 | 99.9 | 29.6 | 12.2 | 18 | 0.0 |
| 0.1 | 3 | 0.4 | 86.1 | 86.7 | 93.6 | 99.2 | 19.4 | 11.0 | 80 | 0.0 |
| 0.1 | 5 | 0 | 96.7 | 96.7 | 95.0 | 99.7 | 80.0 | 73.3 | 24 | 0.0 |
| 0.1 | 5 | 0.1 | 92.0 | 92.2 | 93.6 | 98.3 | 62.5 | 56.3 | 95 | 0.0 |
| 0.1 | 5 | 0.4 | 87.3 | 87.6 | 92.5 | 95.6 | 39.6 | 36.2 | 27 | 0.0 |
| 0.1 | 10 | 0 | 96.6 | 96.7 | 95.2 | 98.6 | 99.2 | 99.0 | 95 | 0.0 |
| 0.1 | 10 | 0.1 | 92.8 | 92.9 | 93.6 | 96.1 | 95.3 | 94.7 | 33 | 0.0 |
| 0.1 | 10 | 0.4 | 89.3 | 89.6 | 92.4 | 93.4 | 76.1 | 75.1 | 96 | 0.0 |

## H. Reporting topics

No published reporting checklist fits this design. The topics below follow Murad and Wang [13], which was adapted from PRISMA; STROBE fits poorly because the unit of analysis is a meta-analysis. The wording is ours and this table is a transparency aid, not a completed published checklist.

| Topic | Where reported |
|---|---|
| Title and abstract identify a methodological secondary analysis | Title; Abstract |
| Rationale and existing evidence | Introduction |
| Objective | Introduction, last paragraph; Abstract |
| Protocol or plan, and its timing | Methods: Design and plan; Supplement section A |
| Source of data (no literature search for reviews was run) | Methods: Data; Limitations |
| Eligibility of meta-analyses | Methods: Data |
| Selection flow | Figure 1 |
| Data handling and effect measures | Methods: Data |
| Statistical methods and outcomes | Methods: Intervals; Outcomes and analysis; Simulation |
| Non-independence within reviews | Methods: Outcomes and analysis; Supplement section D |
| Sensitivity and subgroup analyses, planned or not | Methods; Supplement sections A, C, D |
| Checks of calculations | Methods: Checks; Supplement section F |
| Risk of bias of reviews or studies | Not assessed; the comparison is of arithmetic on the same data |
| Characteristics of included material | Table 1 |
| Results with uncertainty | Results; Tables 2 and S1 to S7 |
| Limitations and bounds of interpretation | Discussion |
| Funding, interests, data and code | Declarations |

## I. Limitations: how each referee-level limitation is handled

F = addressed here by further analysis; H = a short human step is prepared in the human-steps file; X = fundamental, stated as a limit on the claim.

| Limitation | Class | What was done or what remains |
|---|---|---|
| Sample of 595 files not documented or random | H, X | Representativeness cannot be fixed by analysis. Step: map the files to Cochrane review groups and years. Percentages are stated to describe this collection |
| 692 meta-analyses with unreproduced weights | F | Main results repeated without them (Table S7); change rate 1.3% in the Handbook-selected situation, 6.7% overall |
| Study data not checked against trial reports or RevMan outputs | H | Step: check 30 random analyses against the Cochrane Library |
| No second person repeated the work | H | Step: independent re-run (human-steps file) |
| Handbook rule is our reading | F, H | Alternative readings reported (Table S3). Step: a second statistician confirms the reading |
| What RevMan's software calculates | H | Step: run 10 chosen meta-analyses in RevMan and compare with the floored and unfloored intervals |
| Zero call for τ² depends on tolerance | F | Handbook-selected situation recomputed at metafor's default tolerance (58 of 4,633; main text; Table S7) |
| Handbook-selected situation partly follows from its definition | F | Distribution of q by situation (Table 3); the 6.7% all-analyses figure is primary |
| Percentile bootstrap on a clustered, heavy-tailed count | F | BCa and leave-one-review-out intervals (section C) |
| Three analyses where metafor differs at 10⁻⁶ | F, H | Named and explained in the main text; step 10 of the human steps |
| Analyses within a review overlap | F | Review-resampled intervals; equal weighting; one analysis per review; ten largest reviews removed; identical data counted once |
| Exclusion of the null is a dichotomy | F | Distribution of p-values for the changed analyses |
| Which interval is correct | F, X | Two simulations with known truth were run (normal effects; binary with sparse events): unfloored HKSJ closest to nominal in those settings. It does not settle the question for Cochrane data (baseline-risk variation, non-normal effects, bias): X |
| Plan was post hoc and not registered | X | Reported as post hoc; the headline choice is labelled post hoc |
| Sample size of two-study analyses (31%) | F | Reported separately; the Handbook-selected situation excludes them |
| Effect measure inferred from stored values | F | Every estimable study estimate matched the stored value in all 9,363 |
| Licence and terms for the source collection | H | Owner to confirm with the rights holder; no study-level rows are shipped |
| Earlier article on the collection used a faulty loader | H | Owner decision on a correction notice |
| Prediction intervals, meta-regression, Bayesian methods not studied | X | Outside scope |

## J. Earlier version of this work

An earlier note by the same author in a public code repository reported a median width ratio of 3.64 among meta-analyses with no estimated heterogeneity and that the Handbook requires the floor. Both statements are wrong. Of the 3,677 analyses it used, 1,616 were continuous or generic inverse-variance data read as binary data with no events, and 1,925 combined more than one comparison. Applying its definition to the corrected data gives a median of 1.52 (4,108 analyses), with the conclusion changed in 13.3%. The Handbook text describes no floor (section B).
