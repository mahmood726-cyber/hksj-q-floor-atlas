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

{{S7}}

With the DerSimonian-Laird estimator 53 of 4,170 (1.3%) changed; with analyses whose stored weights matched a standard model 50 of 3,827 (1.3%); at metafor's default convergence tolerance 58 of 4,633 (1.3%).

Intervals for the headline percentages. All meta-analyses: 6.69% (percentile 6.01 to 7.37; BCa 6.01 to 7.36; leave-one-review-out range 6.60 to 6.75). Handbook-selected situation: 1.37% (percentile 0.82 to 1.99; BCa 0.91 to 2.17; leave-one-review-out range 1.21 to 1.39); 33 of 416 reviews contribute any change (at most 8 in one review), against 268 of 534 reviews (at most 41) for all meta-analyses. The intervals describe this collection; they do not estimate a population rate, and they do not reflect the post hoc choice of the Handbook-selected situation.

Under Paule-Mandel estimation q equals 1 whenever τ² is above zero, so the floor cannot act in that situation and the result is zero by construction. The p-values of the 56 changed meta-analyses (unfloored median 0.039; floored median 0.066; below 0.10 in 46) were computed from the stored estimates and half-widths on a t-distribution with k − 1 degrees of freedom. The 692 meta-analyses whose stored weights no standard model reproduced had a change rate of 7.1% (49 of 692) in the all-analyses comparison, close to the 6.7% overall.

## D. All-analyses results

{{S10}}

Excluded for lack of a single overall estimate (post hoc, `code/exclusion_sensitivity.py`, `results/exclusion_sensitivity.json`): 5,542 of 21,100 meta-analyses in the latest review versions, of which 3,264 (287 reviews) were identified, had two or more estimable studies and no observed-minus-expected data. The floor changed the conclusion in 268 of the 3,264 (8.2%); 1,049 had an unfloored interval that excluded no effect. Adding them to the 9,363 gives 894 of 12,627 (7.1%). Four meta-analyses in the latest versions have observed-minus-expected data; two of them had a single overall estimate and were excluded for that reason.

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

Design as in the main text and the first simulation plan: k in {3, 5, 10, 20}, true τ² in {0, 0.05, 0.2, 0.5}, within-study variances uniform on 0.02 to 0.2, normal effects, true effect 0 for coverage and 0.3 for power, 10,000 replications per setting, seed 20261211. REML is solved by Brent root finding on the restricted-likelihood score (estimate zero if the score at zero is not positive), so a setting with several likelihood peaks would take one root. The simulation code and metafor agree to 5 × 10⁻¹² on three toy data sets (a small script comparison). Limits: normal effects and normal within-study variability, known variances unrelated to effects, one variance distribution, no sparse binary data, no small-study effects. It answers which interval is closer to nominal in these settings and nothing more.

{{S8}}

### G2. Binary-outcome simulation

The second simulation plan was written, and its file hash saved, before the run; it was run as written (seed 20261212). Control risk 0.10 or 0.02, k in {3, 5, 10}, true τ² of the log odds ratio in {0, 0.1, 0.4}, per-arm size log-uniform from 20 to 400, equal arms and fixed control risk across studies, 0.5 added to every cell of a study only if a cell is zero, studies with no events or only events in both arms excluded, replications with fewer than two usable studies discarded (at most 3.0%, with k = 3 and risk 0.02; 0.1% or less with more studies). Limits: no baseline-risk variation, no small-study effects, no exact or beta-binomial methods; the intervals use the continuity-corrected log odds ratio, as in the data analysis. The Wald-type interval over-covers here under sparse events with little heterogeneity, which is why a conservative floor looks less costly there than with normal effects.

{{S9}}

### G3. Two studies (post hoc)

Added post hoc on 12 December 2026, because two-study analyses supply 286 of the 626 changed meta-analyses. These runs used the generating models, estimators and 10,000 replications of G and G2, with k = 2 and new seeds. There was no separate written plan.

{{S11}}

### G4. One large study among small ones (post hoc)

Added after review. Plan: normal effects; within-study variance 0.02 for one study and 0.2 for the other k − 1; k = 3, 5, 10 or 20; true τ² = 0, 0.05, 0.2 or 0.5; true effect 0 (0.3 for power); 10,000 replications per setting; seed 20261217. All 16 settings are shown. They are not included in the count of 34 settings in the main text.

{{S12}}

### G5. RevMan's decision rule (post hoc)

Added after review. Plan: SIMULATION_PLAN_4.md (its hash was saved before the run). The rule of Figure 1 of the Technical Supplement [11] was applied to exactly the data sets of the 16 normal-effects and 18 binary settings (same seeds); the coverage of unfloored and floored HKSJ was recounted in the same run and equalled the saved results in every setting. No Cochrane data were used.

{{S13}}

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
