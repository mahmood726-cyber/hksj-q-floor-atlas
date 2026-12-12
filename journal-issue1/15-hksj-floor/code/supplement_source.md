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

{{S7}}

With the DerSimonian-Laird estimator 53 of 4,170 (1.3%) changed; with analyses whose stored weights matched a standard model 50 of 3,827 (1.3%); at metafor's default convergence tolerance 58 of 4,633 (1.3%). Under Paule-Mandel estimation q equals 1 whenever τ² is above zero, so the floor cannot act.

Intervals for the headline percentages. All meta-analyses: 6.69% (percentile 6.01 to 7.37; BCa 6.01 to 7.36; leave-one-review-out range 6.60 to 6.75). Handbook-selected situation: 1.37% (percentile 0.82 to 1.99; BCa 0.91 to 2.17; leave-one-review-out range 1.21 to 1.39); 33 of 416 reviews contribute any change (at most 8 in one review), against 268 of 534 reviews (at most 41) for all meta-analyses. The intervals describe this collection; they do not estimate a population rate, and they do not reflect the post hoc choice of the Handbook-selected situation (`results/round6.json`).

Under Paule-Mandel estimation q equals 1 whenever τ² is above zero, so the floor cannot act in that situation and the result is zero by construction. The p-values of the 56 changed meta-analyses (unfloored median 0.039; floored median 0.066; below 0.10 in 46) were computed from the stored estimates and half-widths on a t-distribution with k − 1 degrees of freedom (`code/round5.py`). The 692 meta-analyses whose stored weights no standard model reproduced had a change rate of 7.1% (49 of 692) in the all-analyses comparison, close to the 6.7% overall.

## D. All-analyses results

{{S1}}

{{S2}}

{{S3}}

Between-study variance estimated as zero is common here (44.2% of meta-analyses), and where it occurs 90.8% have q below 1; the figure of 62.5% for the floor acting mostly reflects this. Quantiles of the width ratio use the inverted-distribution-function definition without interpolation; the 35 meta-analyses with q = 0 have an infinite ratio that is kept at the top of the ordering. With interpolated quantiles the median among the 626 changed meta-analyses is 4.33 rather than 4.31, and the median where the floor acted is 1.264 with the infinite ratios kept and 1.259 with them dropped.

{{S4}}

Ten reviews supplied 128 of the 626 changed meta-analyses (20.4%), from 1,315 of the 9,363 analyses. Without them the figure was 498 of 8,048 (6.2%; bootstrap 95% CI 5.5 to 6.9). A randomly chosen analysis per review gave a mean of 7.5% over 2,000 draws (2.5th to 97.5th percentile of draws 5.6 to 9.6); equal weighting of reviews gave 7.6%; the first analysis per review gave 8.2%. Among the 603 of the 626 with a finite unfloored interval, the unfloored p-value had quartiles 0.011, 0.025 and 0.038 (460, or 76.3%, between 0.01 and 0.05), and the floored p-value had quartiles 0.083, 0.143 and 0.291 (below 0.10 in 208, 34.5%; below 0.20 in 363; 0.5 or more in 55).

{{S5}}

{{FIGS}}

## E. Comparison with Jackson et al.

To check that our data behave like an earlier large sample, we took the first binary meta-analysis of each review with an overall estimate, used odds ratios and classified it as Jackson and colleagues did [7].

{{S6}}

The largest difference, a variance estimate of zero with q above 1 (8.5% against 0.7%), arose from numerical tolerance. Jackson and colleagues state that for six meta-analyses the REML estimator did not converge "using the metafor default settings", so they used those settings. At metafor's default convergence threshold (10⁻⁵), estimates that belong at zero can stop at a very small positive value; refitting our 305 analyses that way put 0.7% in this group.

## F. Software checks

Every eligible meta-analysis was refitted with metafor 5.0.1 in R 4.6.0 (REML with the convergence threshold tightened from 10⁻⁵ to 10⁻¹⁰). Unfloored and floored limits agreed with ours to a relative difference of 10⁻⁶ or less in 9,360 of 9,363 and 10⁻⁴ or less in 9,361; in the other two the likelihood had more than one peak and ours was the higher. The primary count from metafor output alone was also 626. DerSimonian-Laird results agreed throughout; Paule-Mandel variance estimates agreed after tightening metafor's root-finding tolerance. A second R script rebuilt the eligible set from the review files and refitted at metafor's default settings: it obtained the same 9,363 meta-analyses, 534 reviews and 63,284 study results and the same counts excluding the null (2,564 unfloored; 1,938 floored; 3,485 Wald-type; 626 changed). At default settings metafor estimated τ² as zero in 3,606 meta-analyses rather than 4,143; in the 538 where it left a very small positive value, the restricted likelihood was at least as high at zero. Study standard errors agreed with stored confidence limits within 0.1% for 63,126 of 63,282 study results (two had no usable limits).

## G. Simulation with known truth

Design as in the main text and in `SIMULATION_PLAN.md`: k in {3, 5, 10, 20}, true τ² in {0, 0.05, 0.2, 0.5}, within-study variances uniform on 0.02 to 0.2, normal effects, true effect 0 for coverage and 0.3 for power, 10,000 replications per setting, seed 20261211. REML is solved by Brent root finding on the restricted-likelihood score (estimate zero if the score at zero is not positive), so a setting with several likelihood peaks would take one root. The simulation code and metafor agree to 5 × 10⁻¹² on three toy data sets (`results/toy_check.txt`). Limits: normal effects and normal within-study variability, known variances unrelated to effects, one variance distribution, no sparse binary data, no small-study effects. It answers which interval is closer to nominal in these settings and nothing more.

{{S8}}

### G2. Binary-outcome simulation

Plan: `SIMULATION_PLAN_2.md` (hash in `results/plan2_sha256_before_run.txt`, written before the run; run as written, seed 20261212, code `code/simulate2.py`, output `results/simulation2.csv`). Control risk 0.10 or 0.02, k in {3, 5, 10}, true τ² of the log odds ratio in {0, 0.1, 0.4}, per-arm size log-uniform from 20 to 400, equal arms and fixed control risk across studies, 0.5 added to every cell of a study only if a cell is zero, studies with no events or only events in both arms excluded, replications with fewer than two usable studies discarded (at most 3.0%, only with k = 3 and risk 0.02). Limits: no baseline-risk variation, no small-study effects, no exact or beta-binomial methods; the intervals use the continuity-corrected log odds ratio, as in the data analysis. The Wald-type interval over-covers under sparse events here, which is why a conservative floor looks less costly there than with normal effects.

{{S9}}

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
