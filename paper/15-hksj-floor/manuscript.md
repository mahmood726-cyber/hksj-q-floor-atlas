# How much does a floor on the Hartung-Knapp-Sidik-Jonkman confidence interval matter? A re-analysis of 9,363 Cochrane meta-analyses

**Article type:** Research (methods; meta-epidemiological study).

**Author:** Mahmood Ahmad [OWNER TO CONFIRM: full author list and order; as a journal editor the author should consider not being sole or senior author]

**Affiliations:** Royal Free Hospital, London, United Kingdom; Tahir Heart Institute, Rabwah, Pakistan [OWNER TO CONFIRM]

**ORCID:** [OWNER TO CONFIRM: 0000-0001-9107-3704 or 0009-0003-7781-4478]

**Correspondence:** [OWNER TO CONFIRM: name and e-mail address to publish]

**Running head:** The HKSJ floor in Cochrane meta-analyses

**Keywords:** Meta-Analysis as Topic; Confidence Intervals; Systematic Reviews as Topic; Models, Statistical; Research Design

## Abstract

**Background:** The Hartung-Knapp-Sidik-Jonkman (HKSJ) confidence interval for a random-effects meta-analysis can be narrower than the Wald-type interval. A "floor" that stops its scale factor falling below 1 prevents this. We measured how often the floor changes the conclusion about the null in Cochrane meta-analyses, and how it relates to the Cochrane Handbook rule, whose text describes no floor.

**Methods:** Post hoc re-analysis, under a timestamped plan, of study-level data from a collection of Cochrane reviews. We included every meta-analysis with one overall pooled estimate and at least two estimable studies, using each review's own effect measure and restricted maximum likelihood. The primary outcome was the percentage of meta-analyses whose 95% interval excluded the null without the floor but included it with the floor. Intervals for percentages came from resampling whole reviews.

**Results:** Of 9,363 meta-analyses from 534 reviews (median 4 studies), the floor acted (scale factor below 1) in 62.5%, with a median width ratio of 1.26 (interquartile range 1.07 to 1.96). It changed whether the interval included the null in 626 (6.7%; 95% confidence interval 6.0 to 7.4): 13.8% where the between-study variance was estimated as zero and 1.1% elsewhere. With one analysis per review the figure was 8.2% (44/534). Where the Handbook rule selects HKSJ it was 1.4%; elsewhere 10.8%. Floored HKSJ and the Handbook rule, as we applied it, disagreed about the null in 11.1%.

**Conclusions:** In these data the floor altered the conclusion about the null in about 1 in 15 meta-analyses, mostly where the Handbook rule does not select HKSJ. Using the floor is not the same as following that rule. Authors should state which interval they used. These data cannot show which interval is correct.

## Introduction

In random-effects meta-analysis, the usual Wald-type confidence interval does not allow for uncertainty in the between-study variance and can be too narrow, especially with few studies [1]. The method of Hartung and Knapp and of Sidik and Jonkman (HKSJ) rescales the variance of the summary estimate by a factor, q, estimated from the data, and uses a t-distribution [2-4]. In simulations it has controlled error rates better than the DerSimonian-Laird method with a Wald-type interval [5].

When the study results agree more closely than expected, q is below 1 and the rescaling shrinks the standard error. The HKSJ interval can then be narrower than the Wald-type or common-effect interval [6,7]. One remedy replaces q by the larger of q and 1. It is called the modified or ad hoc Knapp-Hartung method; here we call it the floor. Röver and colleagues found it more conservative and recommended it, especially when few studies of varying precision contribute [9]. The modification is usually traced to Knapp and Hartung's work on meta-regression [8]; we read only the abstract of that paper, which does not mention it, so we cite it for that attribution only. Jackson and colleagues set out variants of the method and the objections to them [7], and a weighted least squares view of HKSJ gives some support to adjustments of this kind [10].

Cochrane guidance takes another route. The current Handbook notes that HKSJ can give overly narrow intervals when the estimated between-study variance is zero and overly wide ones with very few studies. RevMan's default is the Wald-type interval, and users are prompted to use HKSJ when the variance estimate is above zero and there are more than two studies. With only two or three studies the Handbook advises a sensitivity analysis comparing the methods; in its two-study and three-study examples it says the Wald-type interval might be preferred, although likely to be too narrow [11]. We searched the full text of Handbook chapter 10, version 6.5.1, for the HKSJ passages (section 10.10.4.4 describes the method and RevMan's default and prompt; section 10.10.4.5 covers few studies). Nowhere did we find a floor, a max(1, q) form, or the words "ad hoc" or "modified" applied to HKSJ. A 2023 presentation of the Cochrane Statistical Methods Group's recommendations tabulated the modified HKSJ (q* = max{q, 1}) beside the other two methods in a summary of their properties; the recommendations on that and a later slide (HKSJ as the default when there are more than two studies and the heterogeneity variance is above zero, Wald-type when there is none, both methods for two studies) did not include it [12]. We did not find RevMan's own computational documentation, so what RevMan's software calculates is not established here; we know only what the Handbook and the recommendations say.

How often these situations arise in Cochrane data is partly known. Among 1,978 meta-analyses of binary outcomes taken from the 2008 Cochrane Database, one per review, Jackson and colleagues found that q at or below 1 was common, and counted how often the unfloored HKSJ interval was shorter than the conventional ones [7]. Wiksten and colleagues examined 157 meta-analyses [6], and others have compared HKSJ with conventional methods on Cochrane or specialty data [5,13]. In the work we found, we did not see a report of how often the floor itself changes the conclusion across all outcome types, or how it compares with the present Handbook rule. We did not search systematically, so we do not claim that no such report exists.

Our aims were to estimate how often the floor acts, how much it widens the interval, how often it changes whether the interval includes the null, and how it compares with the Wald-type interval and the Handbook rule.

## Methods

### Design and plan

This is a meta-epidemiological re-analysis; the reporting follows the topics proposed by Murad and Wang [14] where they apply (Appendix 1). A short analysis plan was written and timestamped before any pooled estimate for this re-analysis was computed (supplementary file ANALYSIS_PLAN.md). It is **post hoc**: it followed an earlier note by the author, was not registered, and was written knowing that note's results, a rough partial re-check, the results of Jackson and colleagues, the Handbook text, and a structural description of the data.

### Data

We used Pairwise70, a collection of study-level data from 595 Cochrane review files [OWNER TO CONFIRM: how and when the files were obtained, and the terms of use]. A meta-analysis was one analysis (outcome) within one comparison of one review, identified by review, comparison number and analysis number. Its data type was judged from the values held, not from which columns were filled, because unused columns often hold zeros. Where two versions of a review were present we kept the later one.

The data were read with the MetaAudit loader after correction. The previous version grouped analyses by analysis number alone, which merged different comparisons, and read many continuous and generic inverse-variance analyses as binary outcomes with no events.

### Eligibility

We included a meta-analysis if (a) the review showed one overall pooled estimate, identified by stored study weights summing to 99% to 101%; (b) data were binary, continuous or generic inverse-variance; (c) at least two studies had an estimable effect; and (d) the review's effect measure could be recovered. Rule (a) leaves out analyses the authors did not pool and those totalled only within subgroups.

### Effect measures

We identified each analysis's measure by recomputing study estimates and matching them to the stored values: risk ratio, odds ratio, Peto odds ratio, risk difference, mean difference or standardised mean difference. Generic inverse-variance estimates and standard errors were used as stored, with ratio or difference decided by matching the stored values. The standardised mean difference was Hedges' adjusted g with variance N/(n₁n₂) + g²/(2(N − 3.94)), N being the total sample size; the Peto odds ratio used the one-step estimate; the risk difference was uncorrected, with 0.5 added only when its variance would otherwise be zero. Ratios were analysed on the log scale. For risk and odds ratios, 0.5 was added to all four cells of a study only if a cell was zero, and studies with no events, or only events, in both arms were excluded. We found during statistical review that the reviews had kept studies with only events in both arms in risk-ratio analyses, and added a sensitivity analysis that does the same.

### Intervals

For k studies with estimates y, variances v and between-study variance τ² estimated by restricted maximum likelihood, let w = 1/(v + τ²), μ the weighted mean, and q = Σw(y − μ)²/(k − 1). We computed:

- **unfloored HKSJ:** μ ± t × √(q/Σw), with t the 97.5th percentile of the t-distribution with k − 1 degrees of freedom;
- **floored HKSJ:** the same with max(1, q) in place of q;
- **Wald-type:** μ ± 1.96 × √(1/Σw);
- **Handbook rule:** unfloored HKSJ if τ² > 0 and k ≥ 3, otherwise Wald-type. This is our reduction of the Handbook text to one interval per analysis. For two studies, where it advises comparing both methods, we used Wald-type; we also report the result with HKSJ for all two-study analyses, and with Wald-type for three studies as well as two.

The between-study variance was solved to its boundary, so that an estimate of zero is exactly zero. The floor "acts" when q < 1 (coded as q < 1 − 10⁻⁸, because with two studies and a positive variance q equals 1 apart from rounding error); the ratio of floored to unfloored width is then 1/√q. The floor can only widen an interval, so it can remove but never create an exclusion of the null.

### Outcomes and clustering

The primary outcome was the percentage of all eligible meta-analyses in which the unfloored interval excluded the null and the floored one did not. Secondary outcomes were the percentage with q < 1, the width ratio, the percentage in which unfloored HKSJ was narrower than Wald-type, and agreement between methods about the null. We stratified by number of studies and data type. The splits by the Handbook rule and by zero or positive between-study variance were not listed as strata in the plan and are exploratory.

Meta-analyses from one review share studies and authors. We therefore give percentile 95% intervals from 2,000 bootstrap samples of whole reviews, and also report results per review (any affected analysis; mean within-review percentage) and for the first eligible analysis of each review. The intervals describe variation between reviews in this collection; they do not make it a random sample of Cochrane. No hypothesis tests were done.

### Sensitivity analyses and checks

We repeated the analysis with the DerSimonian-Laird [15] and Paule-Mandel [16] estimators; with odds ratios for all binary data; without analyses containing a repeated study label; with three or more studies; ignoring the overall-estimate rule; and in the subsets whose stored weights matched only a random-effects or only a fixed-effect model. After statistical review we added four more: keeping only-event studies in risk-ratio analyses; counting identical study data once within a review; keeping, in order of comparison and analysis number, only analyses that shared no study label with one already kept from the same review; and removing zero-width intervals. To compare with Jackson and colleagues [7] we took the first binary meta-analysis of each review with an overall estimate, used odds ratios, and classified it as they did.

Calculations were in Python. In metafor, `test="knha"` gives the unfloored interval and `test="adhoc"` the floored one; the unfloored form is what a parity check against metafor must use. Every eligible meta-analysis was refitted with metafor 5.0.1 [17] in R 4.6.0 using Wald-type, HKSJ (`test="knha"`) and floored (`test="adhoc"`) intervals, with the REML convergence threshold tightened from its default of 10⁻⁵ to 10⁻¹⁰. A second script, written during an AI statistical review, rebuilt the eligible set from the review files in R and refitted it at metafor's default settings. It was corrected after its eligible set was compared with the main one, so it is not a blind replication.

## Results

### Meta-analyses included

Of 21,288 meta-analyses in 595 review files, 9,363 from 534 reviews were eligible (Figure 1, Table 1). Reviews contributed a median of 11 meta-analyses (interquartile range 5 to 21; maximum 525). The review's effect measure was recovered for all eligible analyses, with every estimable study estimate matching the stored value. Study standard errors agreed with the stored confidence limits within 0.1% for 63,126 of 63,282 studies checked (99.8%). The other two of the 63,284 study results had no usable stored limits.

**Table 1.** Meta-analyses analysed.

| Characteristic | n (%) |
|---|---|
| Reviews | 534 |
| Meta-analyses | 9,363 |
| Study results | 63,284 |
| Studies per meta-analysis, median (IQR; maximum) | 4 (2–8; 122) |
| Meta-analyses with 2 studies | 2,900 (31.0) |
| Meta-analyses with 3–4 studies | 2,471 (26.4) |
| Meta-analyses with 5–9 studies | 2,182 (23.3) |
| Meta-analyses with ≥10 studies | 1,810 (19.3) |
| Binary: risk ratio | 4,754 (50.8) |
| Binary: odds ratio | 338 (3.6) |
| Binary: Peto odds ratio | 80 (0.9) |
| Binary: risk difference | 80 (0.9) |
| Continuous: mean difference | 2,242 (23.9) |
| Continuous: standardised mean difference | 1,008 (10.8) |
| Generic inverse variance: ratio | 518 (5.5) |
| Generic inverse variance: difference | 343 (3.7) |
| Between-study variance estimated as zero | 4,143 (44.2) |
| A study label appears more than once | 1,053 (11.2) |

### How often the floor acts, and by how much

q was below 1 in 5,856 meta-analyses (62.5%; 95% CI 60.7 to 64.3) (Table 2). Cochran's Q divided by k − 1, which uses common-effect weights, was below 1 in 43.5%, compared with 61.7% expected if all studies in each meta-analysis shared one effect (Figure 2A). q is below 1 more often than this because adding a between-study variance to the weights can only lower it. Where the floor acted, the median width ratio was 1.26 (interquartile range 1.07 to 1.96; 95% CI for the median 1.23 to 1.30). The ratio exceeded 2 in 24.5% and 10 in 4.3% of these. It was much larger with few studies (Figure 3): median 2.27 with two studies and 1.07 with ten or more. In 35 meta-analyses all study estimates were identical, q was zero and the unfloored interval had no width; 23 of these are among the primary-outcome cases.

Unfloored HKSJ was narrower than the Wald-type interval in 1,516 meta-analyses (16.2%; 95% CI 14.7 to 17.9). The floored interval is never narrower than the Wald-type interval; its median width was 1.65 times the Wald-type width, and 6.48 times with two studies.

**Table 2.** How often the floor acts, how much it widens the interval, and the primary outcome. Width ratio: floored ÷ unfloored width, median (IQR), where q < 1. Primary outcome: the floor removes exclusion of the null; 95% CI from resampling reviews.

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

### Conclusions about the null

The 95% interval excluded the null in 27.4% of meta-analyses with unfloored HKSJ, 20.7% with floored HKSJ, 37.2% with the Wald-type interval and 31.8% under the Handbook rule (Table 3, Figure 4). The floor removed the exclusion in 626 meta-analyses: 6.7% of all (95% CI 6.0 to 7.4), or 24.4% of the 2,564 that excluded the null without it. Among these 626, the median width ratio was 4.31, and the Wald-type interval also excluded the null in 380. The change occurred in 570 of 4,143 meta-analyses with between-study variance estimated as zero (13.8%; 95% CI 12.4 to 15.2) and in 56 of 5,220 with a positive estimate (1.1%; 0.7 to 1.6) (Table 2).

With two studies the floored interval excluded the null in only 0.6% of meta-analyses. Unfloored HKSJ excluded it while the Wald-type interval did not in 246 meta-analyses overall (2.6%).

**Table 3.** Meta-analyses whose 95% interval excludes the null, by method, n (%).

| Group | n | HKSJ unfloored | HKSJ floored | Wald-type | Handbook rule | Floored and Handbook disagree |
|---|---|---|---|---|---|---|
| All | 9,363 | 2,564 (27.4) | 1,938 (20.7) | 3,485 (37.2) | 2,979 (31.8) | 1,041 (11.1) |
| 2 studies | 2,900 | 304 (10.5) | 18 (0.6) | 661 (22.8) | 661 (22.8) | 643 (22.2) |
| 3–4 studies | 2,471 | 416 (16.8) | 213 (8.6) | 713 (28.9) | 481 (19.5) | 268 (10.8) |
| 5–9 studies | 2,182 | 708 (32.4) | 615 (28.2) | 930 (42.6) | 712 (32.6) | 97 (4.4) |
| ≥10 studies | 1,810 | 1,136 (62.8) | 1,092 (60.3) | 1,181 (65.2) | 1,125 (62.2) | 33 (1.8) |
| Handbook selects HKSJ | 4,096 | 1,508 (36.8) | 1,452 (35.4) | 2,014 (49.2) | 1,508 (36.8) | 56 (1.4) |
| Handbook selects Wald-type | 5,267 | 1,056 (20.0) | 486 (9.2) | 1,471 (27.9) | 1,471 (27.9) | 985 (18.7) |

### Relation to the Handbook rule

The Handbook rule selects HKSJ for 4,096 meta-analyses (τ² > 0 and three or more studies). There the floor acted in 51.1% but usually had little effect (median width ratio 1.06), and changed the conclusion in 56 (1.4%; 95% CI 0.8 to 2.0). In the other 5,267, where the rule as applied here selects Wald-type, the floor would have changed an HKSJ conclusion in 570 (10.8%; 95% CI 9.8 to 11.8).

Floored HKSJ and the Handbook rule disagreed about the null in 1,041 meta-analyses (11.1%; 95% CI 10.0 to 12.2). Unfloored HKSJ applied to everything disagreed with the rule in 881 (9.4%). The first figure depends on how two and three studies are handled: it was 684 (7.3%) with HKSJ for all two-study analyses, and 1,179 (12.6%) with Wald-type for three studies as well as two.

### Review level

Half of the reviews (268/534; 50.2%) had at least one meta-analysis whose conclusion the floor changed (Table 4). This figure rises with the number of analyses in a review, so it is not a rate per conclusion. Giving each review equal weight, the mean percentage of affected analyses was 7.6%. With one analysis per review it was 8.2% (44/534; 95% CI 6.0 to 10.7). Ten reviews supplied 20.4% of all affected analyses. Overlap within reviews was common: 2,270 analyses had study data identical to those of at least one other analysis in the same review, 1,495 of them surplus copies.

**Table 4.** The same results per meta-analysis and per review.

| Measure | Per meta-analysis, % (n = 9,363) | Reviews with at least one, n (%) | Mean within-review % | One analysis per review, n (%) |
|---|---|---|---|---|
| Floor changes conclusion (primary) | 6.7 | 268 (50.2) | 7.6 | 44 (8.2) |
| Floor acts | 62.5 | 511 (95.7) | 62.9 | 336 (62.9) |
| Unfloored narrower than Wald | 16.2 | 357 (66.9) | 15.4 | 76 (14.2) |
| Floored and Handbook disagree | 11.1 | 332 (62.2) | 12.9 | 74 (13.9) |

### Sensitivity analyses

The primary outcome was 6.2% to 7.1% under the other variance estimators, odds ratios, removal of repeated study labels and removal of the overall-estimate rule (Table 5). It was 5.3% with three or more studies and 5.7% where the weights showed a fixed-effect model. Counting identical data once gave 6.8%, and keeping only analyses with no study label in common within a review gave 9.1% of 1,345. Keeping only-event studies in risk-ratio analyses (65 studies in 38 analyses, 9 of them newly eligible) gave 624 of 9,372 (6.7%), and removing zero-width intervals gave 6.5%. In analyses whose weights could only have come from a random-effects model it was 0.8%. That subset must have a between-study variance above zero (otherwise random-effects and common-effect weights coincide), so this reflects heterogeneity rather than anything about the authors' choice.

**Table 5.** Sensitivity analyses.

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

For the first binary meta-analysis per review we compared our results with those of Jackson and colleagues (Table 6). The largest difference, a variance estimate of zero with q above 1 (8.5% against 0.7%), arose from numerical tolerance. At metafor's default convergence setting, which their report indicates they used, estimates that belong at zero can stop at a very small positive value; refitting our 305 analyses that way put 0.7% in this group. The two samples also differ in date, selection and size.

**Table 6.** Comparison with Jackson et al. [7] (first binary meta-analysis per review, odds ratio, REML), % of meta-analyses. Three or more studies: Jackson n = 1,376, present study n = 305. Two studies: n = 602 and 134. Jackson's groups 7 and 8 are combined. Last column: the present analyses refitted with metafor at its default convergence setting.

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

### Software check

metafor agreed with our restricted maximum likelihood intervals to a relative difference of 0.000001 or less in 9,360 of 9,363 meta-analyses and 0.0001 or less in 9,361. In the other two the likelihood had more than one peak and our estimate had the higher likelihood. The primary count computed from metafor output alone was also 626. DerSimonian-Laird results agreed throughout; Paule-Mandel variance estimates agreed after tightening metafor's root-finding tolerance.

The second script obtained the same 9,363 meta-analyses, 534 reviews and 63,284 study results, and the same primary count (626) and numbers excluding the null with unfloored HKSJ (2,564), floored HKSJ (1,938) and the Wald-type interval (3,485). At default settings, however, metafor estimated the between-study variance as zero in only 3,606 meta-analyses, against 4,143. In the 538 analyses where it left a very small positive value and we had zero, the restricted likelihood was at least as high at zero, and a tighter threshold returned zero. Because the Handbook rule switches on whether the variance is above zero, floored HKSJ then disagreed with it in 957 (10.2%) rather than 1,041 (11.1%).

## Discussion

The floor acted in most of these meta-analyses but usually changed little. It nevertheless changed whether the 95% interval included the null in about 1 in 15, and in about a quarter of those that excluded the null with unfloored HKSJ. These changes were concentrated where studies were few and where the between-study variance was estimated as zero.

The practical point is that three defensible intervals (Wald-type, and HKSJ with or without the floor), and rules for choosing among them, give different answers from the same data. The Handbook handles the narrow-interval problem mainly by using the Wald-type interval, which excluded the null more often than the other options here. The floor handles it by keeping the t-distribution and never going below the Wald-type standard error, which with two studies makes an exclusion of the null very rare. Where the Handbook rule selects HKSJ, the choice about the floor seldom mattered. A rule that switches on whether the between-study variance is zero also depends on how the software decides that it is zero; we did not examine how RevMan does this, and our statements about RevMan rest on the Handbook text only. A report that says only "Hartung-Knapp" may therefore not say what was done: metafor, for example, offers the two versions as different settings [17].

Our frequencies of q below 1 are consistent with those of Jackson and colleagues, who used an earlier and different sample [7]. That HKSJ is sometimes narrower than the conventional interval is long established [6,7,9]. What we add is a measure of consequences across outcome types, using each review's own effect measure, set against current guidance. This is an incremental, descriptive addition.

### What this study does not show

We did not observe the truth, so we cannot say which interval has the right coverage or which conclusion is correct. That needs simulation, and the published recommendations differ [7,9,11]. Exclusion of the null is a crude summary: small movements of an interval limit change it, and it says nothing about clinical importance. We applied random-effects methods to every eligible analysis, including those the authors analysed with a common-effect model, so the results are not a count of published Cochrane conclusions that are wrong.

### Limitations

The collection is not a random or documented sample of the Cochrane Library, and its coverage of review groups and publication dates has not been assessed. Study data were taken as stored and not checked against trial reports. The overall-estimate rule relies on stored weights. The effect measure was inferred, although every study estimate matched. Stored study weights were reproduced by a standard model in 8,671 of 9,363 meta-analyses; the other 692 were not investigated. Analyses within a review often repeat or overlap, and study labels are an imperfect way to detect this. Zero-cell handling affects sparse binary data. Prediction intervals, meta-regression, network meta-analysis and Bayesian methods were not studied. The plan was post hoc and not registered, and no second person repeated the work [OWNER TO CONFIRM]; the second script was also written by an AI system. The Handbook and the Statistical Methods Group slides were read through web text extraction, not in an archived copy; version and access date are given in the references. The pyreadr step that reads the review files could not be re-run in the final checking session because the machine blocked its library, so the final checks re-ran the summary from the committed per-analysis file (identical output) and recounted the main figures from it independently.

### Earlier versions of this work

An earlier note by the author, posted in a public code repository in May 2026, reported a median width ratio of 3.64 among meta-analyses with no estimated heterogeneity. That figure is wrong and should not be cited. Of the 3,677 analyses it used, 1,616 were continuous or generic inverse-variance data read as binary data with no events, and 1,925 combined more than one comparison (the two groups can overlap). Applying its definition to the corrected and now eligible data gives a median of 1.52 (4,108 analyses), with the null conclusion changed in 13.3%. That note also presented the floor as required by the Cochrane Handbook and by RevMan; the Handbook text we read does not say so [11], and we found no source that does. A related article by the author on the same collection, which used the floor and the earlier loader [18], is affected by the same data fault [OWNER TO CONFIRM: correction or notice on that article before this one is published].

## Conclusions

In these Cochrane data a floor on the HKSJ scale factor changed the conclusion about the null in 6.7% of meta-analyses, more often where studies were few, and far more often where the between-study variance was estimated as zero. Using the floor is not the same as following the Cochrane Handbook rule; the two disagreed in 11.1%. Authors should state the variance estimator, the interval method and whether a floor was applied, and show a sensitivity analysis when studies are few.

## Abbreviations

CI, confidence interval; HKSJ, Hartung-Knapp-Sidik-Jonkman; IQR, interquartile range; REML, restricted maximum likelihood.

## Declarations

**Author contributions (CRediT):** Mahmood Ahmad: conceptualization, supervision, writing (review and editing) [OWNER TO CONFIRM; add only roles actually performed].

**Funding:** [OWNER TO CONFIRM: funding, or "No specific funding was received."]

**Competing interests:** The author is an editor of the journal to which this paper is submitted. The paper must be handled by an independent editor, with outside peer review, and the author must take no part in editorial decisions about it. The author also wrote the earlier note and the related article described above, and may be the maintainer of the Pairwise70 package (its description file names a maintainer, "Mahmood Arai", which is not identical to the author name used here) [OWNER TO CONFIRM identity and any other interests, including any role in the Cochrane Library or its methods groups].

**Ethics approval and consent:** The study used aggregate data from published reviews. No individual participant data were used; ethics committee approval was not sought [OWNER TO CONFIRM].

**Consent for publication:** Not applicable.

**Data availability:** Results for each meta-analysis (identifiers and computed statistics; `results/analyses.csv`, 21,288 rows) and the summary file behind every table and figure accompany this article as supplementary data. The study-level data come from Cochrane reviews through the Pairwise70 collection and are not redistributed here; each review can be found through its identifier in the Cochrane Library. The terms under which the collection was assembled and may be reused have not been settled. [OWNER TO CONFIRM: repository, DOI and licence for the supplementary files, and whether Pairwise70 may be cited or shared.]

**Code availability:** Analysis, checking and figure code accompany this article; the loader is a verbatim copy of the MetaAudit loader at commit 18a3559. Reproduction commands are in the supplementary checks file. [OWNER TO CONFIRM: public repository and archived DOI.]

**Use of AI:** An AI system (Claude, through Claude Code) wrote the analysis plan and code, ran the analyses, searched and checked the literature, and drafted this manuscript. The comparison with metafor was also run by the same system; it is a software check, not independent human verification. A further AI review of the statistics, by the same kind of system, led to added analyses and corrections. No human peer review has taken place. AI is not an author. The author is responsible for the content [OWNER TO CONFIRM that they have checked it].

**Acknowledgements:** [OWNER TO CONFIRM, or "None."]

## Supplementary material

- ANALYSIS_PLAN.md: the timestamped analysis plan and later changes.
- results/analyses.csv: one row per meta-analysis loaded, with eligibility fields and results.
- results/summary.json: the numbers behind the tables and figures.
- results/metafor.csv and results/metafor_comparison.json: the software check.
- results/review_check.json: counts from the second R script.
- code/: loader, analysis, summary, check and figure scripts.

## Figure legends and figures

![Flow diagram. 21,288 meta-analyses in 595 review files; 188 from older review versions removed; 5,542 without a single overall estimate removed; 2 with observed-minus-expected data and 6,193 with fewer than two estimable studies removed; none lost for an unrecovered effect measure; 9,363 from 534 reviews analysed.](figures/figure1_flow.png)

**Figure 1.** Selection of meta-analyses.

*Alt text:* Flow diagram. 21,288 meta-analyses in 595 review files; 188 from older review versions removed; 5,542 without a single overall estimate removed; 2 with observed-minus-expected data and 6,193 with fewer than two estimable studies removed; none lost for an unrecovered effect measure; 9,363 from 534 reviews analysed.

![Two panels. Panel A: the floor acts in 61, 72, 63 and 51 per cent of meta-analyses with 2, 3 to 4, 5 to 9 and 10 or more studies; Cochran's Q divided by k minus 1 is below 1 in 61, 49, 33 and 20 per cent, against 68, 62, 58 and 55 expected without heterogeneity; unfloored HKSJ is narrower than Wald-type in 11, 16, 18 and 22 per cent. Panel B: the floor changes the conclusion in 9.9, 8.2, 4.3 and 2.4 per cent.](figures/figure2_frequency.png)

**Figure 2.** By number of studies. A: percentage in which the floor acts (q < 1); percentage in which Cochran's Q/(k − 1) is below 1, with the percentage expected if there were no heterogeneity (chi-square reference); and percentage in which unfloored HKSJ is narrower than the Wald-type interval. B: percentage in which the floor removes exclusion of the null, with 95% intervals from resampling reviews.

*Alt text:* Two panels. Panel A: the floor acts in 61, 72, 63 and 51 per cent of meta-analyses with 2, 3 to 4, 5 to 9 and 10 or more studies; Cochran's Q divided by k minus 1 is below 1 in 61, 49, 33 and 20 per cent, against 68, 62, 58 and 55 expected without heterogeneity; unfloored HKSJ is narrower than Wald-type in 11, 16, 18 and 22 per cent. Panel B: the floor changes the conclusion in 9.9, 8.2, 4.3 and 2.4 per cent.

![Four cumulative curves on a log scale. The curve for 10 or more studies rises fastest, with a median ratio near 1.07; 5 to 9 studies near 1.13; 3 to 4 studies near 1.28; two studies far slower, with a median near 2.3 and a long tail beyond 10.](figures/figure3_width_ratio.png)

**Figure 3.** Cumulative distribution of the ratio of floored to unfloored interval width, among meta-analyses where the floor acts. The axis stops at 100; some two-study analyses lie beyond it, including those with identical estimates (infinite ratio).

*Alt text:* Four cumulative curves on a log scale. The curve for 10 or more studies rises fastest, with a median ratio near 1.07; 5 to 9 studies near 1.13; 3 to 4 studies near 1.28; two studies far slower, with a median near 2.3 and a long tail beyond 10.

![Grouped bars. With two studies: unfloored 10 per cent, floored under 1, Wald-type and Handbook rule 23. With 3 to 4 studies: 17, 9, 29 and 19. With 5 to 9: 32, 28, 43 and 33. With 10 or more: 63, 60, 65 and 62.](figures/figure4_methods.png)

**Figure 4.** Percentage of meta-analyses whose 95% interval excludes the null, by method and number of studies.

*Alt text:* Grouped bars. With two studies: unfloored 10 per cent, floored under 1, Wald-type and Handbook rule 23. With 3 to 4 studies: 17, 9, 29 and 19. With 5 to 9: 32, 28, 43 and 33. With 10 or more: 63, 60, 65 and 62.

## References

1. Veroniki AA, Jackson D, Bender R, Kuss O, Langan D, Higgins JPT, et al. Methods to calculate uncertainty in the estimated overall effect size from a random-effects meta-analysis. Res Synth Methods. 2019;10:23-43. doi:10.1002/jrsm.1319. PMID: 30129707.
2. Hartung J, Knapp G. On tests of the overall treatment effect in meta-analysis with normally distributed responses. Stat Med. 2001;20:1771-1782. doi:10.1002/sim.791. PMID: 11406840.
3. Hartung J, Knapp G. A refined method for the meta-analysis of controlled clinical trials with binary outcome. Stat Med. 2001;20:3875-3889. doi:10.1002/sim.1009. PMID: 11782040.
4. Sidik K, Jonkman JN. A simple confidence interval for meta-analysis. Stat Med. 2002;21:3153-3159. doi:10.1002/sim.1262. PMID: 12375296.
5. IntHout J, Ioannidis JPA, Borm GF. The Hartung-Knapp-Sidik-Jonkman method for random effects meta-analysis is straightforward and considerably outperforms the standard DerSimonian-Laird method. BMC Med Res Methodol. 2014;14:25. doi:10.1186/1471-2288-14-25. PMID: 24548571.
6. Wiksten A, Rücker G, Schwarzer G. Hartung-Knapp method is not always conservative compared with fixed-effect meta-analysis. Stat Med. 2016;35:2503-2515. doi:10.1002/sim.6879. PMID: 26842654.
7. Jackson D, Law M, Rücker G, Schwarzer G. The Hartung-Knapp modification for random-effects meta-analysis: a useful refinement but are there any residual concerns? Stat Med. 2017;36:3923-3934. doi:10.1002/sim.7411. PMID: 28748567.
8. Knapp G, Hartung J. Improved tests for a random effects meta-regression with a single covariate. Stat Med. 2003;22:2693-2710. doi:10.1002/sim.1482. PMID: 12939780.
9. Röver C, Knapp G, Friede T. Hartung-Knapp-Sidik-Jonkman approach and its modification for random-effects meta-analysis with few studies. BMC Med Res Methodol. 2015;15:99. doi:10.1186/s12874-015-0091-1. PMID: 26573817.
10. van Aert RCM, Jackson D. A new justification of the Hartung-Knapp method for random-effects meta-analysis based on weighted least squares regression. Res Synth Methods. 2019;10:515-527. doi:10.1002/jrsm.1356. PMID: 31111673.
11. Deeks JJ, Higgins JPT, Altman DG, McKenzie JE, Veroniki AA, Simmonds M, editors. Chapter 10: Analysing data and undertaking meta-analyses [last updated November 2026]. In: Higgins JPT, Thomas J, Chandler J, Cumpston M, Li T, Page MJ, et al., editors. Cochrane Handbook for Systematic Reviews of Interventions, version 6.5.1. Cochrane; 2026. https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10 (accessed 10 December 2026; the page was read in full on 9 and 10 December 2026).
12. Veroniki AA. Changes to RevMan in terms of random-effects methods [presentation, with the Cochrane Statistical Methods Group]. 2023. https://methods.cochrane.org/statistics/sites/methods.cochrane.org.statistics/files/uploads/2023_colloquium_smgmeeting/smg-re-updates-v2.pdf (accessed 10 December 2026).
13. Siemens W, Meerpohl JJ, Rohe MS, Buroh S, Schwarzer G, Becker G. Reevaluation of statistically significant meta-analyses in advanced cancer patients using the Hartung-Knapp method and prediction intervals: a methodological study. Res Synth Methods. 2022;13:330-341. doi:10.1002/jrsm.1543. PMID: 34932271.
14. Murad MH, Wang Z. Guidelines for reporting meta-epidemiological methodology research. Evid Based Med. 2017;22:139-142. doi:10.1136/ebmed-2017-110713. PMID: 28701372.
15. DerSimonian R, Laird N. Meta-analysis in clinical trials. Control Clin Trials. 1986;7:177-188. doi:10.1016/0197-2456(86)90046-2. PMID: 3802833.
16. Paule RC, Mandel J. Consensus values and weighting factors. J Res Natl Bur Stand. 1982;87:377-385. doi:10.6028/jres.087.022. PMID: 34566088.
17. Viechtbauer W. Conducting meta-analyses in R with the metafor package. J Stat Softw. 2010;36(3):1-48. doi:10.18637/jss.v036.i03.
18. Ahmad M. Modern random-effects methods change the significance judgement of Cochrane pairwise meta-analyses in 8.2% of cases. Synthēsis. 2026;2(6). https://synthesis-medicine.org/index.php/journal/article/view/cochrane-modern-re (published 20 June 2026 on the journal page; no DOI shown; accessed 10 December 2026).

## Appendix 1. Reporting checklist (our own list of topics, not a published checklist)

No reporting guideline is specific to this design. The topics below are those usually expected of meta-epidemiological research, informed by Murad and Wang [14]; the wording is ours and is not the published checklist.

**Table A1.** Reporting topics (our own list) and where each is reported.

| Item | Reported in |
|---|---|
| Title and abstract identify a methodological re-analysis | Title; Abstract |
| Rationale and existing evidence | Introduction |
| Objectives | Introduction, last paragraph |
| Protocol or plan, and its timing | Methods: Design and plan; supplementary plan |
| Source of data (no literature search for reviews was run) | Methods: Data; Limitations |
| Eligibility of meta-analyses | Methods: Eligibility |
| Selection flow | Figure 1 |
| Data handling and effect measures | Methods: Data; Effect measures |
| Statistical methods and outcomes | Methods: Intervals; Outcomes and clustering |
| Non-independence within reviews | Methods: Outcomes and clustering; Results: Review level; Table 4 |
| Sensitivity and subgroup analyses, planned or not | Methods; Results; plan deviations |
| Checks of calculations | Methods: Sensitivity analyses and checks; Results: Software check |
| Risk of bias of reviews or studies | Not assessed; the comparison is of arithmetic on the same data |
| Characteristics of included material | Table 1 |
| Results with uncertainty | Results; Tables 2 to 5 |
| Limitations and bounds of interpretation | Discussion |
| Funding, interests, data and code | Declarations |
