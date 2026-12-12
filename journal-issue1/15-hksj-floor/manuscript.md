# Does a floor on the Hartung-Knapp variance change conclusions? Evidence from 9,363 meta-analyses in 534 Cochrane reviews and two simulations

**Article type:** Research (methods; meta-epidemiological study).

**Author:** Mahmood Ahmad [OWNER TO CONFIRM: full author list and order]

**Affiliations:** Royal Free Hospital, London, United Kingdom; Tahir Heart Institute, Rabwah, Pakistan [OWNER TO CONFIRM]

**Keywords:** Meta-Analysis as Topic; Confidence Intervals; Systematic Reviews as Topic; Models, Statistical; Research Design

## Abstract

**Background:** Random-effects meta-analysis allows for real differences between trials. Its usual 95% confidence interval can be too narrow with few trials. The Hartung-Knapp-Sidik-Jonkman (HKSJ) method widens it using the scatter of the trial results, but when trials agree closely it can give a narrower interval than the usual one. A "floor" (using at least the usual variance) prevents this. The Cochrane Handbook recommends HKSJ in some situations and describes no floor.

**Objective:** To measure how often the floor changes whether a 95% interval includes "no effect" in Cochrane meta-analyses, and which interval is closest to its nominal coverage in simulated data.

**Methods:** We compared intervals with and without the floor in 9,363 meta-analyses from 534 Cochrane reviews, resampling whole reviews for uncertainty, and in two simulations with known truth (normally distributed effects, and binary outcomes with rare events; 3 to 20 studies).

**Results:** The floor changed the conclusion in 626 meta-analyses (6.7%; 95% confidence interval 6.0 to 7.4), that is, 626 of the 2,564 whose unfloored interval excluded no effect. The floor can only widen an interval. The change occurred in 9.9% of meta-analyses with two studies and in 12.0% of those with three or more studies and no estimated between-study variance, where the floor usually applies; in the remaining 4,096 it was 1.4% (grouping chosen after seeing results). In simulations with 3 to 20 studies, coverage of the nominal 95% interval was 92% to 96% for unfloored HKSJ, 93% to 100% for the floored interval and 83% to 98% for the usual interval. With two studies (simulated as a later addition), the floored interval covered the true value in all replications and almost never excluded no effect.

**Conclusions:** In these simulations the floored interval was conservative, markedly so with two or three studies. With 3 to 20 studies, unfloored HKSJ was closer to 95% coverage in 25 of 34 settings, but the floored interval was closer in 9, mostly with more studies and more heterogeneity. This does not show which interval is correct for real data. Authors should state which HKSJ variant they used.

## Introduction

In a random-effects meta-analysis the usual 95% confidence interval for the combined effect ignores uncertainty in the estimated between-study variance (τ², the real differences between trials) and can be too narrow, especially with few studies [1]. The method of Hartung and Knapp and of Sidik and Jonkman (HKSJ) rescales the variance of the combined estimate by a factor q, computed from the scatter of the study results, and uses a t-distribution [2-4]. In plain terms, q is Cochran's Q (the weighted sum of squared differences between study results and the combined result) divided by the number of studies minus one; it is about 1 when the studies scatter as much as chance alone would produce. In simulations it controls error rates better than the DerSimonian-Laird method with the usual interval [5].

When study results agree more closely than expected, q is below 1 and HKSJ shrinks the interval; it can then be narrower than the usual interval [6,7]. A simple remedy replaces q by the larger of q and 1, so that the HKSJ interval is never narrower than the usual one with the same variance estimate; we call this the floor (the modified or ad hoc Knapp-Hartung method). Röver and colleagues recommended it, especially when few studies of varying precision contribute [8]. It is usually traced to Knapp and Hartung's work on meta-regression [9].

The Cochrane Handbook (version 6.5.1) states that RevMan's default is the usual Wald-type interval, that HKSJ can give overly narrow intervals when the between-study variance is estimated as zero, and that users are prompted to use HKSJ when that estimate is above zero. It adds that HKSJ can give excessively wide intervals with two or three studies and advises comparing methods in that case [10]. By "the Handbook text selects HKSJ" we mean the meta-analyses with three or more studies and a between-study variance estimate above zero, where, as the text describes it, RevMan prompts users to use HKSJ (with a caution about three studies). It describes no floor. A 2023 presentation of the Cochrane Statistical Methods Group tabulated the floored method but did not recommend it [11].

Empirical work has shown that q is often below 1 and that HKSJ is sometimes narrower than conventional intervals [6,7,12]. A weighted least squares argument lends support to never letting the HKSJ interval be narrower than the conventional one [13], and simulations with few studies have examined the modified method [14,15]. In targeted searches we found no study that measured how often the floor changes the conclusion about the null across Cochrane meta-analyses of different outcome types. Our aims were to measure this and to compare the intervals' coverage in simulated data with a known truth.

## Methods

### Design and plan

This is a meta-epidemiological secondary analysis with a simulation. No reporting guideline exists for this design; we followed the topics in the guidance for meta-epidemiological methodology research of Murad and Wang, which is adapted from PRISMA [16], and list them in the Supplement. An analysis plan dated before any estimate was computed named the percentage of all eligible meta-analyses in which the floor changes the conclusion as the primary outcome; that is the primary result here. The analysis of the situation in which the Handbook text selects HKSJ was added after the results were seen and is post hoc. The simulation has its own plan, written before the first simulated data set (Supplement).

### Data

We used study-level data from 595 Cochrane review files in a collection named Pairwise70 (downloaded from the Cochrane Library with Cochrane's permission) [OWNER TO CONFIRM: how and when the files were obtained and who assembled them]. A meta-analysis was one analysis (outcome) within one comparison of one review. Where two versions of a review were present we kept the later one. We included a meta-analysis if the review showed one overall pooled estimate (stored study weights summing to 99% to 101%), the data were binary, continuous or generic inverse-variance, at least two studies had an estimable effect, and the review's effect measure could be recovered. We recovered the measure (risk ratio, odds ratio, Peto odds ratio, risk difference, mean difference or standardised mean difference) by recomputing study estimates and matching them to the stored values. Ratios were analysed on the log scale; half a unit was added to all cells of a study only when a cell was zero, and studies with no events, or only events, in both arms were excluded.

### Intervals

For k studies with estimates y and variances v, we estimated τ² by restricted maximum likelihood (REML), set w = 1/(v + τ²), and let μ be the weighted mean and q = Σw(y − μ)²/(k − 1). We computed three 95% intervals: unfloored HKSJ, μ ± t × √(q/Σw) with t from the t-distribution on k − 1 degrees of freedom; floored HKSJ, the same with max(1, q) in place of q; and the Wald-type interval, μ ± 1.96 × √(1/Σw). The floor acts when q is below 1 (coded as q < 1 − 10⁻⁸, because with two studies q equals 1 apart from rounding). It can only widen an interval, so it can remove but not create an exclusion of the null.

### The Handbook text as a rule

The Handbook does not state a single rule. For the post hoc analysis we summarised sections 10.10.4.4 and 10.10.4.5 [10] as follows:

- two or three studies: the Handbook warns that HKSJ intervals can be very wide and advises a sensitivity analysis comparing the methods. For two studies we used the Wald-type interval. For three studies we applied the two rules below; using the Wald-type interval for three studies as well is examined in the Supplement (with that reading the Handbook-selected situation has 3,374 meta-analyses and 53 changes, 1.6%);
- three or more studies and τ² estimated as zero: the Wald-type interval;
- three or more studies and τ² above zero: HKSJ.

We call the last group the Handbook-selected situation. Other readings are tested in the Supplement.

### Outcomes and analysis

The primary outcome was the percentage of all eligible meta-analyses in which the unfloored interval excluded the null and the floored interval included it. Secondary outcomes were how often the floor acts, the ratio of floored to unfloored interval width, the distribution of q, and the same percentage in the Handbook-selected situation. Because analyses within a review share studies and authors, we give 95% confidence intervals from 2,000 bootstrap samples of whole reviews, with bias-corrected and accelerated (BCa) intervals alongside. No hypothesis tests were done. Two-sided p-values for the changed analyses came from the stored estimate and interval widths on a t-distribution.

### Simulations

Normal effects. We simulated meta-analyses with k = 3, 5, 10 or 20 studies and true τ² = 0, 0.05, 0.2 or 0.5 (16 settings). Within-study variances were drawn uniformly between 0.02 and 0.2 and study effects from a normal distribution around a true effect of zero (0.3 for power), with 10,000 replications per setting and a fixed seed.

Binary outcomes. We simulated odds ratios with k = 3, 5 or 10 studies, true τ² of the log odds ratio = 0, 0.1 or 0.4, control-group risk 0.10 or 0.02 (sparse events), unequal study sizes (20 to 400 per arm, log-uniform), a true log odds ratio of 0 (0.7 for power), 10,000 replications per setting and a fixed seed. As in the data analysis, 0.5 was added to all four cells of a study only if a cell was zero, and studies with no events (or only events) in both arms were excluded.

In both we compared the Wald-type interval with REML and with DerSimonian-Laird [17] variance, and unfloored and floored HKSJ with REML variance, by coverage of the true effect. Each simulation had a written plan dated before the first simulated data set. The code of the first was checked against metafor on three small data sets (agreement to 5 × 10⁻¹²). Post hoc (without a separate plan), both designs were also run with k = 2, with new seeds (Table S11).

### Checks

Every eligible meta-analysis was refitted in R with the metafor package [18] (Wald-type, unfloored and floored Hartung-Knapp options); the intervals agreed with ours to a relative difference of 10⁻⁶ or less in 9,360 of 9,363. The three exceptions did not change any conclusion: in CD011689 (analysis 10.11) and CD011778 (analysis 2.3) the likelihood has more than one peak and our estimate had the higher likelihood; in CD014594 (analysis 8.2) metafor stopped at a variance of 4 × 10⁻¹¹ instead of zero. Sensitivity analyses used the DerSimonian-Laird and Paule-Mandel [19] variance estimators and analyses whose stored weights matched a standard model.

### Use of AI

An AI system (Claude, Anthropic, through Claude Code) drafted the analysis plans, wrote and ran the analysis and simulation code, searched the literature and drafted the text, under the author's direction. No person has independently re-run the analysis.

## Results

### Meta-analyses included

Of 21,288 meta-analyses in 595 review files, 9,363 from 534 reviews were eligible (Figure 1, Table 1). For all of them the review's effect measure was recovered with every estimable study estimate matching the stored value.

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

A between-study variance estimate of zero means Cochran's Q is at or below k − 1, so q is at or below 1 and the floor usually applies: it acted in 83.9% of analyses with three or more studies and τ² estimated as zero; across all two-study analyses it acted in 61.2%. Conversely, choosing meta-analyses with τ² above zero keeps those where q is near or above 1, where the floor has least to do. In the Handbook-selected situation it acted in 51.1% and the median q was 1.00 (Table S10).

### Post hoc: where the Handbook text selects HKSJ

This situation contained 4,096 meta-analyses from 416 reviews. The floor changed the conclusion in 56 (1.4%; 95% CI 0.8 to 2.0; BCa 0.9 to 2.2), and only 33 reviews contributed any change (at most 8 in one review). Because of how q behaves (above), this low figure follows largely from how the situation is defined; it is not independent evidence that the floor seldom matters. Alternative variance estimators and weight checks gave about the same figure (1.3%; Supplement). Where the floor acted the median width ratio was 1.06, and across the whole situation 1.00. The floored p-value was below 0.10 in 46 of the 56 (82%), so these changes were mostly near misses, unlike the 626 as a whole.

Under this reading of the Handbook text, floored HKSJ and the rule disagreed about the null in 1,041 meta-analyses (11.1%), mostly because the rule uses the Wald-type interval for two studies and for τ² estimated as zero; other readings gave 7.3% to 12.6% (Supplement).

### Which meta-analyses the 6.7% applies to

The 6.7% applies to all 9,363 meta-analyses refitted with REML, whatever model the review authors used. Judged by the stored study weights, the change rate was 0.8% (32 of 4,230) where the weights matched only a random-effects model, 5.7% (64 of 1,128) where they matched only a common-effect model, 14.5% (481 of 3,313) where they matched both (typically τ² near zero), and 7.1% (49 of 692) where they matched neither. The low figure for random-effects-only weights largely reflects that such analyses have τ² above zero. The percentage is therefore not a count of published conclusions that would change.

### Simulations

With normal effects (Table 3), unfloored HKSJ had coverage between 93.9% and 95.1% in all 16 settings (Monte Carlo standard error 0.2 percentage points or less). The Wald-type interval under-covered when τ² was above zero and studies were few: 85.9% with REML and 86.2% with DerSimonian-Laird for 3 studies and τ² of 0.2. The floored interval over-covered, most with few studies (100% with 3 studies and τ² of 0); with 3 studies its power against an effect of 0.3 was 0.7% to 4.3%, against 7.7% to 20.4% for unfloored HKSJ.

With binary outcomes and sparse events (Table S9), unfloored HKSJ had coverage between 92.4% and 95.7% (lowest, 92.4%, with 10 studies and τ² of 0.4). The floored interval had coverage of 93.4% to 100%, and 99.1% or more with a control risk of 0.02 and τ² up to 0.1. With a control risk of 0.02 the Wald-type interval over-covered when τ² was 0.1 or less (up to 98.4%) and was at or below nominal when τ² was 0.4 (down to 92.5%); with a risk of 0.10 it under-covered with few studies and heterogeneity (86.1% with REML for 3 studies and τ² of 0.4).

With two studies (post hoc; Table S11), unfloored HKSJ had coverage of 94.3% to 95.3% with normal effects and 93.1% to 95.9% with binary outcomes, and the Wald-type interval 77.8% to 96.1% and 84.5% to 98.6%. The floored interval covered the true value in 100.0% of replications in all ten settings and excluded no effect in at most 0.03% of replications when there was an effect, against 6.5% to 15.2% for unfloored HKSJ. About one binary replication in five was discarded at a control risk of 0.02 because fewer than two studies were usable.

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

The floor changed whether the 95% interval included the null in 6.7% of these Cochrane meta-analyses, about one in ten with two studies or with τ² estimated as zero. The low figure of 1.4% where the Handbook text selects HKSJ is largely a consequence of the Handbook rule, which keeps analyses with q near or above 1. In both simulations the floored interval was mostly above nominal coverage, with low power when studies were few. With 3 to 20 studies, unfloored HKSJ was at most 2.6 percentage points below nominal and was closer to 95% in 25 of 34 settings; the floored interval was closer in 9, all with five or more studies. Across all 9,363, the floor removed about one in four (626 of 2,564) of the exclusions of the null found with unfloored HKSJ. How much this matters for published conclusions depends on the model the review authors used (Results). The floor has also been defended on theoretical grounds [13], which our simulations do not address. Authors and software should say which variant was used.

These findings add a count of conclusion changes and a small simulation to what is known: that HKSJ is sometimes narrower than the usual interval is established [6,7,12], and the floor is an existing proposal [8].

### Limitations

- The simulations show which interval is closer to nominal coverage in the stated settings (normal effects, or binary data with equal arms and fixed control risk). They do not show which interval is correct for real data with other features, and a conclusion about the null says nothing about clinical importance.
- The 6.7% is driven by two strata where the floor usually applies (two studies, and τ² estimated as zero); elsewhere it is about 1%. The 1.4% is partly a consequence of defining that stratum by τ² above zero.
- The 595 review files are not a documented or random sample of the Cochrane Library, so percentages describe this collection and the intervals are descriptive. [OWNER TO CONFIRM: provenance and selection of the files.]
- The Handbook-selected situation is our summary of the text, defined after the results were seen. What RevMan's software calculates was not tested. With few studies the τ² estimate is imprecise, so membership of that situation is uncertain.
- The author maintains the collection, is an editor of the journal and wrote an earlier article on the same collection that used a data loader later found faulty [20]. Whether the present data are clean rests on checks by the author only.
- Study data were taken as stored and not compared with trial reports. Stored weights could not be reproduced by a standard model for 692 meta-analyses (7%); the main results hold without them.
- No second person has re-run the code or checked the numbers, and no statistician other than the author has reviewed the methods.
- Prediction intervals, meta-regression and Bayesian methods were not studied.

## Declarations

**Funding:** [OWNER TO CONFIRM: funding, or "No specific funding was received."]

**Competing interests:** The sole author is an editor of the journal to which this article is submitted and [OWNER TO CONFIRM] maintains the collection analysed here. The author also wrote an earlier article on the same collection [20], which used a data loader that was later found to misread some analyses; [OWNER TO CONFIRM: status of any correction]. The article is to be handled by an independent editor outside the editorial team, with outside peer review [OWNER TO CONFIRM: arrangement]. [OWNER TO CONFIRM: any other interests.]

**Ethics approval and consent:** The study used aggregate data from published reviews; no individual participant data were used and ethics approval was not sought [OWNER TO CONFIRM]. Consent for publication: not applicable.

**Data availability:** The study-level data were downloaded from the Cochrane Library with Cochrane's permission [OWNER TO CONFIRM: scope and wording of the permission]. No study-level rows are shipped. Per-meta-analysis results (review identifier, comparison and analysis numbers, number of studies, estimates and interval limits, and flags) and the simulation results are supplied as supplementary data. Each review can be found in the Cochrane Library through its identifier. [OWNER TO CONFIRM: repository, archived DOI and licence for the supplementary data.]

**Code availability:** The analysis, simulation and figure code is supplied as supplementary material. [OWNER TO CONFIRM: public repository and archived DOI.]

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
11. Veroniki AA. Changes to RevMan in terms of random-effects methods [presentation, Cochrane Statistical Methods Group]. 2023. https://methods.cochrane.org/statistics/sites/methods.cochrane.org.statistics/files/uploads/2023_colloquium_smgmeeting/smg-re-updates-v2.pdf (accessed 10 December 2026).
12. Siemens W, Meerpohl JJ, Rohe MS, Buroh S, Schwarzer G, Becker G. Reevaluation of statistically significant meta-analyses in advanced cancer patients using the Hartung-Knapp method and prediction intervals: a methodological study. Res Synth Methods. 2022;13:330-341. doi:10.1002/jrsm.1543. PMID: 34932271.
13. van Aert RCM, Jackson D. A new justification of the Hartung-Knapp method for random-effects meta-analysis based on weighted least squares regression. Res Synth Methods. 2019;10:515-527. doi:10.1002/jrsm.1356. PMID: 31111673.
14. Mathes T, Kuss O. A comparison of methods for meta-analysis of a small number of studies with binary outcomes. Res Synth Methods. 2018;9:366-381. doi:10.1002/jrsm.1296. PMID: 29573180.
15. Seide SE, Röver C, Friede T. Likelihood-based random-effects meta-analysis with few studies: empirical and simulation studies. BMC Med Res Methodol. 2019;19:16. doi:10.1186/s12874-018-0618-3. PMID: 30634920.
16. Murad MH, Wang Z. Guidelines for reporting meta-epidemiological methodology research. Evid Based Med. 2017;22:139-142. doi:10.1136/ebmed-2017-110713. PMID: 28701372.
17. DerSimonian R, Laird N. Meta-analysis in clinical trials. Control Clin Trials. 1986;7:177-188. doi:10.1016/0197-2456(86)90046-2. PMID: 3802833.
18. Viechtbauer W. Conducting meta-analyses in R with the metafor package. J Stat Softw. 2010;36(3):1-48. doi:10.18637/jss.v036.i03.
19. Paule RC, Mandel J. Consensus values and weighting factors. J Res Natl Bur Stand. 1982;87:377-385. doi:10.6028/jres.087.022. PMID: 34566088.
20. Ahmad M. Modern random-effects methods change the significance judgement of Cochrane pairwise meta-analyses in 8.2% of cases. Synthēsis. 2026;2(6). https://synthesis-medicine.org/index.php/journal/article/view/cochrane-modern-re (accessed 10 December 2026).
