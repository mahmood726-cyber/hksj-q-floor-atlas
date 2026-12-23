# Does a floor on the Hartung-Knapp variance change conclusions? Evidence from 9,363 meta-analyses in 534 Cochrane reviews and simulations

**Article type:** Research (methods; meta-epidemiological study).

**Author:** Mahmood Ahmad [OWNER TO CONFIRM: full author list and order]

**Affiliations:** Royal Free Hospital, London, United Kingdom; Tahir Heart Institute, Rabwah, Pakistan [OWNER TO CONFIRM]

**Keywords:** Meta-Analysis as Topic; Confidence Intervals; Systematic Reviews as Topic; Models, Statistical; Research Design

## Abstract

**Background:** A meta-analysis combines trials into an average effect with a 95% interval. The Hartung-Knapp-Sidik-Jonkman (HKSJ) method can make this interval narrow when trials agree closely; a "floor" prevents this. The Cochrane Handbook describes no floor.

**Objective:** To measure how often the floor changes whether an interval includes "no effect", and how often intervals contain a known true effect.

**Methods:** In a meta-epidemiological study we reanalysed 9,363 meta-analyses from 534 Cochrane reviews, refitting each with random effects with and without the floor, and ran simulations with a known true effect (normal and binary outcomes). The analysis plan has no external time stamp; it followed earlier analyses of the same question.

**Results:** In a REML refit, the floor changed the conclusion in 626 meta-analyses (6.7%; 95% confidence interval 6.0 to 7.4), that is, 626 of the 2,564 (24%) whose unfloored interval excluded no effect. The change occurred in 9.9% of meta-analyses with two studies and in 12.0% of those with three or more studies and no estimated between-study variance (partly mechanical; see Methods); in the remaining 4,096 it was 1.4% (post hoc). Of the 626 changes, 570 (91%) were in two-study analyses or analyses with the variance estimated as zero, where RevMan's recommended rule uses the usual interval. In 34 planned simulation settings (16 normal, 18 binary; 3 to 20 studies), coverage was 93.9% to 95.1% (normal) and 92.4% to 95.7% (binary) for unfloored HKSJ, and 94.8% to 100% and 93.4% to 100% for the floored interval. Unfloored HKSJ was below 95% coverage in 29 of the 34 planned settings (lowest 92.4%); the floored interval in 2.

**Conclusions:** Unfloored HKSJ was closer to 95% coverage in 25 of 34 settings and the floored interval closer in 9, all with five or more studies; with one dominant study the floored interval was closer in 11 of 16. Judged by coverage not below 95% beyond Monte Carlo error (post hoc), the floored interval met this in 33 of 34 settings and unfloored HKSJ in 16. Unfloored HKSJ usually erred below 95% and the floored interval above. Authors should state which variant they used.

## Introduction

In a random-effects meta-analysis the usual 95% confidence interval for the combined effect ignores uncertainty in the estimated between-study variance (τ², the real differences between trials) and can be too narrow, especially with few studies [1]. The method of Hartung and Knapp and of Sidik and Jonkman (HKSJ) rescales the variance of the combined estimate by a factor q, computed from the scatter of the study results, and uses a t-distribution [2-4]. In plain terms, q is the sum of squared differences between study results and the combined result, weighted as in the random-effects analysis (so that the weights include the estimated τ²), divided by the number of studies minus one. It is about 1 when the studies scatter as much as their variances and the estimated τ² predict. Cochran's Q uses weights without τ², so q equals Q divided by the number of studies minus one only when τ² is estimated as zero. In simulations HKSJ controls error rates better than the DerSimonian-Laird method with the usual interval, and in 689 Cochrane meta-analyses with three or more studies 25.1% of the findings that were significant with DerSimonian-Laird were not significant with HKSJ [5].

When study results agree more closely than expected, q is below 1 and HKSJ shrinks the interval; it can then be narrower than the usual interval [6,7]. A simple remedy replaces q by the larger of q and 1, so that the HKSJ interval is never narrower than the usual one with the same variance estimate; we call this the floor (the modified or ad hoc Knapp-Hartung method). Röver and colleagues recommended it, especially when few studies of varying precision contribute [8]. It is usually traced to Knapp and Hartung's work on meta-regression [9].

The Cochrane Handbook (version 6.5.1) states that RevMan's default is the usual Wald-type interval, that HKSJ can give overly narrow intervals when the between-study variance is estimated as zero, and that "users are prompted to use the HKSJ method when the between-study estimate is greater than zero and the number of study results is greater than two". It adds that HKSJ can give excessively wide intervals with two or three studies and advises comparing methods in that case [10]. By "the Handbook text selects HKSJ" we mean the meta-analyses with three or more studies and a between-study variance estimate above zero, where, as the text describes it, RevMan prompts users to use HKSJ (with a caution about three studies). It describes no floor. The Technical Supplement to that chapter gives RevMan's HKSJ calculation with no floor and states that the resulting interval can be narrower than the Wald-type interval. Figure 1 of the same document sets out a decision rule: the Wald-type interval if the between-study variance is estimated as zero or there are two studies, and HKSJ, recommended, if the variance is above zero and there are more than two studies [11]. A 2023 presentation of the Cochrane Statistical Methods Group described the floored method: with three or four studies and observed heterogeneity, one of its slides states, it outperforms both unfloored HKSJ and Wald-type intervals in coverage, and with five or more studies it is overly conservative compared with unfloored HKSJ. The presentation did not include it among its recommendations [12].

Empirical work has shown that q is often below 1 and that HKSJ is sometimes narrower than conventional intervals [6,7]. A weighted least squares argument lends support to never letting the HKSJ interval be narrower than the conventional one [13], and simulations with few studies have examined the modified method [14,15]. In targeted searches we found no study that measured how often the floor changes the conclusion about the null across Cochrane meta-analyses of different outcome types. Our aims were to measure this and to compare the intervals' coverage in simulated data with a known truth.

## Methods

### Design and plan

This is a meta-epidemiological secondary analysis with a simulation. We followed the reporting guidance for meta-epidemiological methodology research of Murad and Wang, which is adapted from PRISMA [16], and checked each of its 24 items in the Supplement; items that do not fit this design, or are only partly met, are marked with the reason. An analysis plan dated before any estimate was computed named the percentage of all eligible meta-analyses in which the floor changes the conclusion as the primary outcome; that is the primary result here. The plan was written knowing the results of an earlier, faulty analysis by the same author of the same question on the same files, and of a rough partial re-check. The analysis of the situation in which the Handbook text selects HKSJ was added after the results were seen and is post hoc. The simulation has its own plan, written before the first simulated data set (Supplement). No version-control record or external time stamp establishes when the plan was written; the same applies to the simulation plans.

### Data

The study-level data are the 595 review data files (591 distinct Cochrane review numbers) of Pairwise70, an R data package (version 2.0.0, public commit c9115b3, https://github.com/mahmood726-cyber/Pairwise70). The data were used with Cochrane's permission. The files were downloaded with an automated (Selenium) web browser using the author's access as a Cochrane review author. The package's public README instead describes extraction through the Cochrane Library's "official API and data export functionality"; it counts 501 unique datasets and notes that the data folder holds 595 files. All 595 files were read here.

A meta-analysis was one analysis (outcome) within one comparison of one review. Where two versions of a review were present we kept the later one. We included a meta-analysis if the review showed one overall pooled estimate (stored study weights summing to 99% to 101%), the data were binary, continuous or generic inverse-variance, at least two studies had an estimable effect, and the review's effect measure could be recovered. We recovered the measure (risk ratio, odds ratio, Peto odds ratio, risk difference, mean difference or standardised mean difference) by recomputing study estimates and matching them to the stored values. Ratios were analysed on the log scale; half a unit was added to all cells of a study only when a cell was zero, and studies with no events, or only events, in both arms were excluded. The primary analysis is limited to reviews that show one overall pooled estimate because the floor concerns the interval around such an estimate; the effect of this restriction is examined in the Results (post hoc).

A companion manuscript, not yet published ("Prediction intervals in Cochrane meta-analyses: how often they include no effect depends on how they are calculated"), uses the same 595 files to ask how often a prediction interval includes no effect. Its main analysis set differs (5,049 analyses with at least three studies, whether or not the review showed a pooled estimate; 4,610 of them are also in the present set). One of its sensitivity rows uses floored Hartung-Knapp intervals (1,330 analyses significant, against 1,591 unfloored). That row concerns the present question in a different set and is not counted here.

### Intervals

For k studies with estimates y and variances v, we estimated τ² by restricted maximum likelihood (REML), set w = 1/(v + τ²), and let μ be the weighted mean and q = Σw(y − μ)²/(k − 1). We computed three 95% intervals: unfloored HKSJ, μ ± t × √(q/Σw) with t from the t-distribution on k − 1 degrees of freedom; floored HKSJ, the same with max(1, q) in place of q; and the Wald-type interval, μ ± 1.96 × √(1/Σw). The floor acts when q is below 1 (coded as q < 1 − 10⁻⁸, because with two studies q equals 1 apart from rounding). It can only widen an interval, so it can remove but not create an exclusion of the null. When τ² is estimated as zero, every weight is 1/v and the floored interval, where it acts (q < 1), is the Wald-type interval with the t critical value on k − 1 degrees of freedom in place of 1.96 (for two studies 12.71 instead of 1.96), so it is always wider than the Wald-type interval. The share of changes in that group (12.0%, and 9.9% for two studies) is therefore partly mechanical: it reflects the larger critical value as well as the data.

### RevMan's documented decision rule

Figure 1 of the Technical Supplement to chapter 10 [11] gives this rule for the interval, which we call the Handbook rule:

- τ² estimated as zero: the Wald-type interval;
- τ² above zero and two studies: the Wald-type interval;
- τ² above zero and more than two studies: HKSJ (recommended), which the same document defines without a floor.

The analysis that uses this rule was added after the results were seen and is post hoc. We call the meta-analyses for which the rule selects HKSJ the Handbook-selected situation. The chapter also warns that HKSJ intervals can be very wide with two or three studies and advises comparing methods, so other conventions are tested in the Supplement. One of them uses the Wald-type interval for three studies as well (with that reading the Handbook-selected situation has 3,374 meta-analyses and 53 changes, 1.6%).

### Outcomes and analysis

The primary outcome was the percentage of all eligible meta-analyses in which the unfloored interval excluded the null and the floored interval included it. Secondary outcomes were how often the floor acts, the ratio of floored to unfloored interval width, the distribution of q, and the same percentage in the Handbook-selected situation. Because analyses within a review share studies and authors, we give 95% confidence intervals from 2,000 bootstrap samples of whole reviews, with bias-corrected and accelerated (BCa) intervals alongside. No hypothesis tests were done. Two-sided p-values for the changed analyses came from the stored estimate and interval widths on a t-distribution.

### Simulations

Normal effects. We simulated meta-analyses with k = 3, 5, 10 or 20 studies and true τ² = 0, 0.05, 0.2 or 0.5 (16 settings). Within-study variances were drawn uniformly between 0.02 and 0.2 and study effects from a normal distribution around a true effect of zero (0.3 for power), with 10,000 replications per setting and a fixed seed.

Binary outcomes. We simulated odds ratios with k = 3, 5 or 10 studies, true τ² of the log odds ratio = 0, 0.1 or 0.4, control-group risk 0.10 or 0.02 (sparse events), unequal study sizes (20 to 400 per arm, log-uniform), a true log odds ratio of 0 (0.7 for power), 10,000 replications per setting and a fixed seed. As in the data analysis, 0.5 was added to all four cells of a study only if a cell was zero, and studies with no events (or only events) in both arms were excluded.

We report the simulations with the ADEMP framework (aims, data-generating mechanisms, estimands, methods, performance measures) [21]. Aims: to compare the coverage of the Wald-type, unfloored HKSJ and floored HKSJ intervals when the true effect is known. Data-generating mechanisms: the normal-effects and binary-outcome designs above (and, below, k = 2 and one-large-study designs). Estimand: the true average effect (zero; 0.3 or 0.7 for power). Methods: the intervals in the next sentence. Performance measures: coverage of the true effect with its Monte Carlo standard error (primary), power (the percentage of intervals excluding no effect when the effect is non-zero), and, for binary data, the percentage of replications discarded.

In both we compared the Wald-type interval with REML and with DerSimonian-Laird [17] variance, and unfloored and floored HKSJ with REML variance, by coverage of the true effect. Each simulation had a written plan dated before the first simulated data set. The code of the first was checked against metafor on three small data sets (agreement to 5 × 10⁻¹²). Post hoc (without a separate plan), both designs were also run with k = 2, with new seeds (Table S11). Post hoc, with a short plan written before the run, RevMan's decision rule was applied to the same simulated data sets as the 34 planned settings (Table S13).

A third design was added after review (post hoc, with a short plan written before its first data set): normal effects with one large study (within-study variance 0.02) and the others small (0.2), a setting in which Röver and colleagues found unfloored HKSJ weakest [8]; k = 3, 5, 10 or 20 and the same four values of τ², with 10,000 replications each (Table S12). For the 34 planned settings we also counted, post hoc, where the difference between the two intervals in distance from 95% coverage exceeded 1.96 Monte Carlo standard errors. Because closeness to 95% treats under- and over-coverage alike, we added, post hoc, a second criterion: whether coverage was no worse than nominal, meaning not below 95% by more than 1.96 Monte Carlo standard errors.

### Checks

Every eligible meta-analysis was refitted in R with the metafor package [18] (Wald-type, unfloored and floored Hartung-Knapp options); the intervals agreed with ours to a relative difference of 10⁻⁶ or less in 9,360 of 9,363. The three exceptions did not change any conclusion: in CD011689 (analysis 10.11) and CD011778 (analysis 2.3) the likelihood has more than one peak and our estimate had the higher likelihood; in CD014594 (analysis 8.2) metafor stopped at a variance of 4 × 10⁻¹¹ instead of zero. Sensitivity analyses used the DerSimonian-Laird and Paule-Mandel [19] variance estimators and analyses whose stored weights matched a standard model.

### Use of AI

AI assistance is described under Declarations. No person has independently re-run the analysis.

## Results

### Meta-analyses included

Of 21,288 meta-analyses in 595 review files, 9,363 from 534 reviews were eligible (Figure 1, Table 1). For all of them the review's effect measure was recovered with every estimable study estimate matching the stored value. Of the 5,542 meta-analyses excluded because the review showed no single overall estimate (mostly separate subgroup totals, or no stored weights), 3,264 from 287 reviews otherwise met the criteria. Refitted in the same way (post hoc), the floor changed the conclusion in 268 of them (8.2%); with them added the figure would be 894 of 12,627 (7.1%) instead of 6.7%, so the exclusion does not change the headline materially, though these rows are not single pooled estimates and the 8.2% is descriptive only.

![Flow diagram. 21,288 meta-analyses in 595 review files; 188 from older review versions removed; 5,542 without a single overall estimate removed; 2 with observed-minus-expected data and 6,193 with fewer than two estimable studies removed; none lost for an unrecovered effect measure; 9,363 from 534 reviews analysed.](figures/figure1_flow.png)

**Figure 1.** Selection of meta-analyses.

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

### Primary result: all meta-analyses

The floor acted in 5,856 of 9,363 (62.5%), mostly where τ² was estimated as zero (3,762 of 4,143, 90.8%). Where it acted, the median ratio of floored to unfloored width was 1.26 (interquartile range, IQR, 1.07 to 1.96).

The floor changed whether the interval included the null in 626 meta-analyses (6.7%; 95% confidence interval, CI, 6.0 to 7.4; BCa 6.0 to 7.4; leave-one-review-out range 6.6 to 6.7) (Table 2, Figure 2). The change was commoner with two studies (9.9%) and with three or more studies and τ² estimated as zero (12.0%) than in the Handbook-selected situation (1.4%, post hoc). Half the reviews (268 of 534) had at least one changed analysis. Ten reviews supplied 20.4% of the 626; without them the figure was 6.2%. Giving each review equal weight it was 7.6%, and one analysis per review 7.5% (random) to 8.2% (first). Among the 626 the floored p-value was below 0.10 in 35%.

**Table 2.** Effect of the floor on the 95% interval, by situation. The first row is all meta-analyses; the other three rows partition it. Width ratio: floored ÷ unfloored width, median (interquartile range), where q < 1. Excludes null: the 95% interval excludes the null. Changed: unfloored interval excludes the null and floored does not. 95% CI from resampling reviews.

| Situation | n | Floor acts, n (%) | Width ratio | Unfloored excludes null, n | Floored excludes null, n | Changed, n (%) | 95% CI |
|---|---|---|---|---|---|---|---|
| All meta-analyses | 9,363 | 5,856 (62.5) | 1.26 (1.07–1.96) | 2,564 | 1,938 | 626 (6.7) | 6.0–7.4 |
| Handbook text selects HKSJ (variance above zero, 3 or more studies) | 4,096 | 2,094 (51.1) | 1.06 (1.02–1.12) | 1,508 | 1,452 | 56 (1.4) | 0.8–2.0 |
| Two studies | 2,900 | 1,776 (61.2) | 2.27 (1.40–4.84) | 304 | 18 | 286 (9.9) | 8.7–11.0 |
| 3 or more studies, variance estimated as zero | 2,367 | 1,986 (83.9) | 1.44 (1.20–1.92) | 752 | 468 | 284 (12.0) | 10.2–13.9 |

![Bar chart with four bars. All meta-analyses 6.7 per cent (626 of 9,363). Handbook text selects HKSJ 1.4 per cent (56 of 4,096). Two studies 9.9 per cent (286 of 2,900). Three or more studies with variance estimated as zero 12.0 per cent (284 of 2,367).](figures/figure2_regime.png)

**Figure 2.** Percentage of meta-analyses in which the floor changes whether the 95% interval includes the null, with 95% intervals from resampling reviews, for all meta-analyses and for three groups that together make up all of them.

### Why the floor acts so often when τ² is zero

With the DerSimonian-Laird or Paule-Mandel estimator, a between-study variance estimate of zero means that Cochran's Q is at or below k − 1, so q is at or below 1. This does not hold in general for REML, used here: whether its estimate is zero depends on the squared differences weighted by the squares of the inverse variances, compared with a quantity that depends only on the weights, so q can then be above 1. In these data q was nevertheless usually below 1 when the estimate was zero: among analyses with three or more studies and τ² estimated as zero, the floor acted in 1,986 of 2,367 (83.9%) and not in the other 381 (16.1%). Across all two-study analyses it acted in 61.2%. Conversely, choosing meta-analyses with τ² above zero keeps those where q is near or above 1, where the floor has least to do. In the Handbook-selected situation it acted in 51.1% and the median q was 1.00 (Table S2).

### Post hoc: where the Handbook text selects HKSJ

This situation contained 4,096 meta-analyses from 416 reviews. The floor changed the conclusion in 56 (1.4%; 95% CI 0.8 to 2.0; BCa 0.9 to 2.2), and only 33 reviews contributed any change (at most 8 in one review). Because of how q behaves (above), this low figure follows largely from how the situation is defined; it is not independent evidence that the floor seldom matters. With DerSimonian-Laird variances and with the weight checks the figure was 1.3%; with Paule-Mandel it is zero by construction, because that estimator solves for the variance at which q equals 1 exactly whenever the estimate is above zero, so the floor never acts, and that is not a robustness result (Supplement). Where the floor acted the median width ratio was 1.06, and across the whole situation 1.00. The floored p-value was below 0.10 in 46 of the 56 (82%), so these changes were mostly near misses, unlike the 626 as a whole.

Of the 626 changes in all meta-analyses, 570 (91%) were among the 5,267 analyses for which the Handbook rule selects the Wald-type interval (two studies, or τ² estimated as zero), so a user who follows the rule would not meet the floor there. With two studies the floored interval excluded no effect in only 18 of 2,900 analyses. Floored HKSJ and the Handbook rule disagreed about the null in 1,041 meta-analyses (11.1%), mostly because the rule uses the Wald-type interval for two studies and for τ² estimated as zero; other conventions gave 7.3% to 12.6% (Supplement).

### Which meta-analyses the 6.7% applies to

The 6.7% applies to all 9,363 meta-analyses refitted with REML, whatever model the review authors used. Judged by the stored study weights, the change rate was 0.8% (32 of 4,230) where the weights matched only a random-effects model, 5.7% (64 of 1,128) where they matched only a common-effect model, 14.5% (481 of 3,313) where they matched both (typically τ² near zero), and 7.1% (49 of 692) where they matched neither. The low figure for random-effects-only weights largely reflects that such analyses have τ² above zero. The percentage is therefore not a count of published conclusions that would change.

### Simulations

With normal effects (Table 3), unfloored HKSJ had coverage between 93.9% and 95.1% in all 16 settings (Monte Carlo standard error 0.2 percentage points or less). The Wald-type interval under-covered when τ² was above zero and studies were few: 85.9% with REML and 86.2% with DerSimonian-Laird for 3 studies and τ² of 0.2. The floored interval over-covered, most with few studies (100% with 3 studies and τ² of 0); with 3 studies its power against an effect of 0.3 was 0.7% to 4.3%, against 7.7% to 20.4% for unfloored HKSJ.

With binary outcomes and sparse events (Table S10), unfloored HKSJ had coverage between 92.4% and 95.7% (lowest, 92.4%, with 10 studies and τ² of 0.4). The floored interval had coverage of 93.4% to 100%, and 99.1% or more with a control risk of 0.02 and τ² up to 0.1. With a control risk of 0.02 the Wald-type interval over-covered when τ² was 0.1 or less (up to 98.4%) and was at or below nominal when τ² was 0.4 (down to 92.5%); with a risk of 0.10 it under-covered with few studies and heterogeneity (86.1% with REML for 3 studies and τ² of 0.4).

With two studies (post hoc; Table S11), unfloored HKSJ had coverage of 94.3% to 95.3% with normal effects and 93.1% to 95.9% with binary outcomes, and the Wald-type interval 77.8% to 96.1% and 84.5% to 98.6%. The floored interval covered the true value in 100.0% of replications in all ten settings and excluded no effect in at most 0.03% of replications when there was an effect, against 6.5% to 15.2% for unfloored HKSJ. About one binary replication in five was discarded at a control risk of 0.02 because fewer than two studies were usable.

Across the 34 planned settings with 3 to 20 studies, unfloored HKSJ was closer to 95% coverage in 25, by more than Monte Carlo error in 22; the floored interval was closer in 9, by more than Monte Carlo error in 4. The direction of the error differed. Unfloored HKSJ was below 95% coverage in 29 of the 34 settings and below 94% in 11 (minimum 92.4%); the floored interval was below 95% in 2 and below 94% in 1 (minimum 93.4%). The mean absolute distance from 95% was 0.8 percentage points for unfloored HKSJ and 3.0 for the floored interval. By the no-worse-than-nominal criterion (post hoc) the order reverses: coverage was not below 95% beyond Monte Carlo error in 33 of the 34 settings for the floored interval (the exception: binary outcomes, control risk 0.10, 10 studies, τ² of 0.4; 93.4%), 16 for unfloored HKSJ (9 of 16 normal and 7 of 18 binary settings), and 14 for the Wald-type interval with REML (4 and 10).

With one large study among small ones (post hoc; Table S12), unfloored HKSJ had coverage of 89.6% to 95.1% and the floored interval 93.8% to 100%. The floored interval was closer to 95% in 11 of the 16 settings, including 11 of the 12 with τ² above zero; unfloored HKSJ was closer in all 4 with τ² of 0.

RevMan's decision rule (post hoc; Table S13, on the same simulated data sets as the 34 planned settings) had coverage of 90.0% to 98.4%: below 95% in 20 of the 34 settings and below 94% in 11 (lowest 90.0%, with binary outcomes, control risk 0.10, 3 studies and τ² of 0.4), and above 95% in the other 14. Its mean absolute distance from 95% was 1.8 percentage points, between 0.8 for unfloored HKSJ and 3.0 for the floored interval. The rule used the Wald-type interval in 0% to 83% of replications, depending on the setting.

**Table 3.** Simulation with known truth: coverage (%) of the 95% interval for the true effect, 10,000 replications per row (Monte Carlo standard error 0.2 percentage points or less). Nominal coverage is 95%.

| Studies | True τ² | Wald-type, REML | Wald-type, DerSimonian-Laird | HKSJ unfloored | HKSJ floored |
|---|---|---|---|---|---|
| 3 | 0 | 96.0 | 96.1 | 95.0 | 100.0 |
| 3 | 0.05 | 91.5 | 91.5 | 94.2 | 100.0 |
| 3 | 0.2 | 85.9 | 86.2 | 94.5 | 99.2 |
| 3 | 0.5 | 83.1 | 83.0 | 94.2 | 97.6 |
| 5 | 0 | 96.3 | 96.4 | 95.1 | 99.6 |
| 5 | 0.05 | 91.8 | 91.9 | 94.1 | 98.3 |
| 5 | 0.2 | 88.6 | 88.7 | 94.0 | 96.2 |
| 5 | 0.5 | 87.8 | 87.4 | 94.5 | 95.3 |
| 10 | 0 | 96.0 | 96.1 | 95.0 | 98.2 |
| 10 | 0.05 | 92.7 | 92.6 | 93.9 | 95.9 |
| 10 | 0.2 | 92.0 | 92.0 | 94.8 | 95.4 |
| 10 | 0.5 | 91.5 | 91.2 | 94.8 | 95.0 |
| 20 | 0 | 95.9 | 96.0 | 95.0 | 97.3 |
| 20 | 0.05 | 93.5 | 93.7 | 94.6 | 95.3 |
| 20 | 0.2 | 93.3 | 93.3 | 94.6 | 94.8 |
| 20 | 0.5 | 93.5 | 93.4 | 95.0 | 95.2 |

## Discussion

The floor changed whether the 95% interval included the null in 6.7% of these Cochrane meta-analyses, about one in ten with two studies or with τ² estimated as zero. The low figure of 1.4% where the Handbook text selects HKSJ is largely a consequence of the Handbook rule, which keeps analyses with q near or above 1. In the two planned simulations the floored interval was mostly above nominal coverage, with low power when studies were few. With 3 to 20 studies, unfloored HKSJ was at most 2.6 percentage points below nominal and was closer to 95% in 25 of 34 settings; the floored interval was closer in 9, all with five or more studies (most of the margins exceeded Monte Carlo error for the unfloored interval, 22 of 25, and fewer than half for the floored one, 4 of 9). Closeness to 95% is not the only criterion: the unfloored interval mostly erred below nominal coverage and the floored interval above it. By a criterion of coverage no worse than nominal (not below 95% beyond Monte Carlo error; post hoc) the floored interval met it in 33 of 34 settings and unfloored HKSJ in 16, so a reader who wants at least 95% coverage would choose the floored interval, and one who wants the closest coverage would choose the unfloored one.

The pattern of closeness did not hold with one dominant study: there unfloored HKSJ fell to 89.6% coverage and the floored interval was closer in most settings, as Röver and colleagues' findings would suggest [8]. The conclusion that the floor is conservative therefore depends on the studies being of similar precision or on τ² being small.

Across all 9,363, the floor removed about one in four (626 of 2,564) of the exclusions of the null found with unfloored HKSJ in this refit. How much this matters for published conclusions depends on the model the review authors used (Results). RevMan's recommended rule, which sends analyses with τ² estimated as zero to the Wald-type interval, was further from nominal coverage on average than unfloored HKSJ in the same simulated data sets (1.8 against 0.8 percentage points) and was below nominal in 20 of 34.

The floor has also been defended on theoretical grounds [13], which our simulations do not address. Authors and software should say which variant was used.

These findings add a count of conclusion changes and a small simulation to what is known: that HKSJ is sometimes narrower than the usual interval is established [6,7], and the floor is an existing proposal [8].

### Limitations

- The simulations show which interval is closer to nominal coverage in the stated settings (normal effects, binary data with equal arms and fixed control risk, and one imbalance pattern added after review). They do not show which interval is correct for real data with other features, and a conclusion about the null says nothing about clinical importance.
- The 6.7% is driven by two strata where the floor usually applies (two studies, and τ² estimated as zero); elsewhere it is about 1%. The 1.4% is partly a consequence of defining that stratum by τ² above zero.
- The 595 review files are not a documented or random sample of the Cochrane Library, so percentages describe this collection and the intervals are descriptive. 
- The Handbook-selected situation was analysed because of results already seen. RevMan's documented rule and HKSJ calculation [11] were applied; the software itself was not run. With few studies the τ² estimate is imprecise, so membership of that situation is uncertain.
- The author maintains the collection, is an editor of the journal and wrote an earlier article on the same collection that used a data loader later found faulty [20]. Whether the present data are clean rests on checks by the author only.
- Study data were taken as stored and not compared with trial reports. Stored weights could not be reproduced by a standard model for 692 meta-analyses (7%); the main results hold without them.
- No second person has re-run the code or checked the numbers, and no statistician other than the author has reviewed the methods.
- The restriction to meta-analyses with a single overall estimate (9,363 of the 12,627 that otherwise qualified) shifts the headline only from 6.7% to 7.1% when the excluded ones are added (post hoc).
- Class X (cannot be removed by more analysis): the 6.7% counts changes in a REML refit of stored study data, not changes in the published conclusions of reviews, which used other models and software.
- Open items that need a person rather than more analysis (class H): no external time stamp for the analysis plan (H1); no independent re-run by a second statistician (H2); the permission scope and assembly of the data files (H3); the earlier article [20] that is under correction (H4); the independent handling editor (H5); owner facts marked [OWNER TO CONFIRM] (H6); a check of the quoted Handbook, Technical Supplement and slide wording against the live pages (H7).
- The no-worse-than-nominal criterion was added after the closeness results were known (post hoc); it favours conservative intervals by design, so it is reported beside, not instead of, closeness to 95%.
- Prediction intervals, meta-regression and Bayesian methods were not studied.

## Declarations

**Funding:** [OWNER TO CONFIRM: funding, or "No specific funding was received."]

**Competing interests:** The sole author works for Cochrane [OWNER TO CONFIRM: role title]. This article examines Cochrane guidance and uses Cochrane review data, with Cochrane's permission. The author is an editor of the journal to which this article is submitted and [OWNER TO CONFIRM] maintains the collection analysed here. The author also wrote an earlier article on the same collection [20], which used a data loader that was later found to misread some analyses. That article carried no correction when its page was checked on 17 December 2026; a correction and re-analysis manuscript has been written but not published [OWNER TO CONFIRM: publish the correction before this article and cite it]. The companion prediction-interval manuscript is named in Methods. The article is to be handled by an independent editor outside the editorial team, with outside peer review [OWNER TO CONFIRM: arrangement]. [OWNER TO CONFIRM: any other interests.]

**Data source, to be confirmed:** [OWNER TO CONFIRM: retrieval dates; who assembled the files; how they were selected; which description of the download is correct; and that Cochrane's permission covers automated download, publication of derived results and the public copy of the data files.]

**Ethics approval and consent:** The study used aggregate data from published reviews; no individual participant data were used and ethics approval was not sought [OWNER TO CONFIRM]. Consent for publication: not applicable.

**Data availability:** The study-level data are Cochrane content. The 595 review data files that hold them are in the public Pairwise70 repository (https://github.com/mahmood726-cyber/Pairwise70, commit c9115b3). The package description gives its licence as MIT; its README applies that licence to the code and says that the data are derived from Cochrane reviews published under various Cochrane licences. The reviews can also be obtained from the Cochrane Library through their identifiers. No study-level rows and no per-meta-analysis result files are distributed with this article. Aggregate results (summary counts and percentages) and the simulation results are supplied as supplementary material. [OWNER TO CONFIRM: whether to share the derived per-analysis results; repository, archived DOI and licence for the supplementary material.]

**Code availability:** The analysis, simulation and figure code, with the analysis and simulation plans, is supplied as supplementary material. [OWNER TO CONFIRM: public repository and archived DOI.]

**Author contributions (CRediT):** [OWNER TO CONFIRM: roles actually performed by the author.]

**Use of artificial intelligence:** An AI system (Claude, Anthropic, accessed through Claude Code) was used to draft the analysis plans, write and run the analysis and simulation code, search the literature and draft the text. It is not an author. The author is responsible for the content [OWNER TO CONFIRM]. No human has yet independently re-run the analysis or checked the numbers line by line.

**Author information:** ORCID [OWNER TO CONFIRM]. Corresponding author and e-mail [OWNER TO CONFIRM].

**Acknowledgements:** [OWNER TO CONFIRM, or "None."]

## References

1. Veroniki AA, Jackson D, Bender R, Kuss O, Langan D, Higgins JPT, et al. Methods to calculate uncertainty in the estimated overall effect size from a random-effects meta-analysis. Res Synth Methods. 2019;10:23-43. doi:10.1002/jrsm.1319. PMID: 30129707.
2. Hartung J, Knapp G. On tests of the overall treatment effect in meta-analysis with normally distributed responses. Stat Med. 2001;20:1771-1782. doi:10.1002/sim.791. PMID: 11406840.
3. Hartung J, Knapp G. A refined method for the meta-analysis of controlled clinical trials with binary outcome. Stat Med. 2001;20:3875-3889. doi:10.1002/sim.1009. PMID: 11782040.
4. Sidik K, Jonkman JN. A simple confidence interval for meta-analysis. Stat Med. 2002;21:3153-3159. doi:10.1002/sim.1262. PMID: 12375296.
5. IntHout J, Ioannidis JPA, Borm GF. The Hartung-Knapp-Sidik-Jonkman method for random effects meta-analysis is straightforward and considerably outperforms the standard DerSimonian-Laird method. BMC Med Res Methodol. 2014;14:25. doi:10.1186/1471-2288-14-25. PMID: 24548571.
6. Wiksten A, Rücker G, Schwarzer G. Hartung-Knapp method is not always conservative compared with fixed-effect meta-analysis. Stat Med. 2016;35:2503-2515. doi:10.1002/sim.6879. PMID: 26842654.
7. Jackson D, Law M, Rücker G, Schwarzer G. The Hartung-Knapp modification for random-effects meta-analysis: a useful refinement but are there any residual concerns? Stat Med. 2017;36:3923-3934. doi:10.1002/sim.7411. PMID: 28748567.
8. Röver C, Knapp G, Friede T. Hartung-Knapp-Sidik-Jonkman approach and its modification for random-effects meta-analysis with few studies. BMC Med Res Methodol. 2015;15:99. doi:10.1186/s12874-015-0091-1. PMID: 26573817.
9. Knapp G, Hartung J. Improved tests for a random effects meta-regression with a single covariate. Stat Med. 2003;22:2693-2710. doi:10.1002/sim.1482. PMID: 12939780.
10. Deeks JJ, Higgins JPT, Altman DG, McKenzie JE, Veroniki AA, Simmonds M, editors. Chapter 10: Analysing data and undertaking meta-analyses [last updated November 2026]. In: Higgins JPT, Thomas J, Chandler J, Cumpston M, Li T, Page MJ, et al., editors. Cochrane Handbook for Systematic Reviews of Interventions, version 6.5.1. Cochrane; 2026. https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10 (accessed 10 December 2026).
11. McKenzie JE, Veroniki AA, van Valkenhoef G, Higgins JPT, Deeks JJ. Technical Supplement to Chapter 10: Statistical algorithms in Review Manager [last updated October 2026]. In: Higgins JPT, Thomas J, Chandler J, Cumpston M, Li T, Page MJ, Welch VA, editors. Cochrane Handbook for Systematic Reviews of Interventions, version 6.5.1. Cochrane; 2026. https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/technical-supplement-chapter-10-statistical-algorithms (accessed 17 December 2026).
12. Veroniki AA. Changes to RevMan in terms of random-effects methods [presentation, Cochrane Statistical Methods Group]. 2023. https://methods.cochrane.org/statistics/sites/methods.cochrane.org.statistics/files/uploads/2023_colloquium_smgmeeting/smg-re-updates-v2.pdf (accessed 10 December 2026).
13. van Aert RCM, Jackson D. A new justification of the Hartung-Knapp method for random-effects meta-analysis based on weighted least squares regression. Res Synth Methods. 2019;10:515-527. doi:10.1002/jrsm.1356. PMID: 31111673.
14. Mathes T, Kuss O. A comparison of methods for meta-analysis of a small number of studies with binary outcomes. Res Synth Methods. 2018;9:366-381. doi:10.1002/jrsm.1296. PMID: 29573180.
15. Seide SE, Röver C, Friede T. Likelihood-based random-effects meta-analysis with few studies: empirical and simulation studies. BMC Med Res Methodol. 2019;19:16. doi:10.1186/s12874-018-0618-3. PMID: 30634920.
16. Murad MH, Wang Z. Guidelines for reporting meta-epidemiological methodology research. Evid Based Med. 2017;22:139-142. doi:10.1136/ebmed-2017-110713. PMID: 28701372.
17. DerSimonian R, Laird N. Meta-analysis in clinical trials. Control Clin Trials. 1986;7:177-188. doi:10.1016/0197-2456(86)90046-2. PMID: 3802833.
18. Viechtbauer W. Conducting meta-analyses in R with the metafor package. J Stat Softw. 2010;36(3):1-48. doi:10.18637/jss.v036.i03.
19. Paule RC, Mandel J. Consensus values and weighting factors. J Res Natl Bur Stand. 1982;87:377-385. doi:10.6028/jres.087.022. PMID: 34566088.
20. Ahmad M. Modern random-effects methods change the significance judgement of Cochrane pairwise meta-analyses in 8.2% of cases. Synthēsis. 2026;2(6). https://synthesis-medicine.org/index.php/journal/article/view/cochrane-modern-re (accessed 10 December 2026).
21. Morris TP, White IR, Crowther MJ. Using simulation studies to evaluate statistical methods. Stat Med. 2019;38:2074-2102. doi:10.1002/sim.8086. PMID: 30652356.
