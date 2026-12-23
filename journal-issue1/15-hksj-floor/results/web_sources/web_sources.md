# Web sources cited in the manuscript: short quotes, URLs and access dates

Not whole pages. Each quote is a short excerpt taken on the access date shown, through a web-text fetch tool (not a browser snapshot). No Wayback or Zenodo copy has been made; that is an owner or production step.

## [10] Cochrane Handbook for Systematic Reviews of Interventions, chapter 10

- URL: https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10
- Accessed: 9 and 10 December 2026. The whole page text (about 184,000 characters) was passed through the fetch tool in two parts.
- Citation line on the page: "(last updated November 2026)", "Version 6.5.1 Cochrane, 2026".
- Section 10.10.4.4: "In RevMan, the default confidence interval method for the summary effect is the Wald-type method."
- Section 10.10.4.4 (sentence in full, re-read 17 December 2026): "However, users are prompted to use the HKSJ method when the between-study estimate is greater than zero and the number of study results is greater than two (full details are provided in the online Technical Supplement for Chapter 10)."
- Section 10.10.4.4: "When no heterogeneity is observed (the between-study variance is estimated to be 0)" ... "the HKSJ method can yield overly narrow confidence intervals"
- Section 10.10.4.5: "Excessively wide confidence intervals are not uncommon when using the HKSJ method with two (or even three) studies."
- Not found in either part of the page text: any floor, truncation, max(1, ...), the words "ad hoc" or "modified" applied to HKSJ, or "scale factor". (The fetch tool answers questions about the page with a small model, so this is a negative finding from a tool summary, not a character-level search by us.)

## [11] Technical Supplement to chapter 10: Statistical algorithms in Review Manager

- URL: https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/technical-supplement-chapter-10-statistical-algorithms
- Accessed: 17 December 2026; PDF downloaded, text extracted with pdftotext.
- Authors McKenzie JE, Veroniki AA, van Valkenhoef G, Higgins JPT, Deeks JJ; last updated October 2026.
- HKSJ interval: variance multiplied by q; t-distribution with k - 1 degrees of freedom; no floor or max(1, q) appears.
- "the HKSJ confidence interval will be narrower than the Wald-type confidence interval" (when q is small enough).
- Figure 1 (Appendix, PDF page 20), "Random-effects meta-analysis methods implemented in RevMan", read as a rendered page image on 17 December 2026: box 4 marks as "(Recommended)" the Wald-type method if estimated Tau2 = 0; the Wald-type method if Tau2 > 0 and k = 2; the HKSJ method if Tau2 > 0 and k > 2.
- Prediction interval: standard normal quantile when the Wald-type interval is selected; t with k - 1 degrees of freedom when HKSJ is selected.

## [12] Veroniki AA. Changes to RevMan in terms of random-effects methods (Cochrane Statistical Methods Group colloquium, 2023)

- URL: https://methods.cochrane.org/statistics/sites/methods.cochrane.org.statistics/files/uploads/2023_colloquium_smgmeeting/smg-re-updates-v2.pdf
- Accessed: 10 December 2026; text extracted from the PDF with pypdf.
- Slide 13 (table of properties of Wald-type, HKSJ and modified HKSJ): "* modified HKSJ with q*=max{q, 1}".
- Slide 15, "SMG Recommendations": HKSJ "as the default option when: the number of studies in the meta-analysis is >2, and the estimated heterogeneity variance is >0"; "the Wald-type (z-test) in the absence of heterogeneity"; for two studies "both HKSJ and Wald-type (z-test) methods". The modified HKSJ is not among the recommendations.

## metafor reference page, rma.uni (cited as [19] for the settings)

- URL: https://wviechtb.github.io/metafor/reference/rma.uni.html
- Accessed: 10 December 2026.
- test="adhoc": "the Knapp-Hartung method is used, but with the restriction that the adjustment to the standard errors can never result in adjusted standard errors that are smaller than the unadjusted ones (see Jackson et al., 2017, section 4.3)". The page does not mention max(1, ...).
- REML convergence threshold: default 10^-5.

## [7] Jackson et al. 2017, Stat Med 36:3923-3934 (open access, PMC5628734)

- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC5628734/
- Accessed: 10 December 2026.
- Section 6: "the first reported binary outcome meta-analysis within each of the 1991 Cochrane reviews"; 13 removed; for 6 of these the REML estimator failed to converge "using the metafor default settings"; 1,978 left.
- Table 3, REML, n >= 3 (1,376): group 9 (tau2 = 0, H* > 1) 10 (0.7%); group 13 215 (15.6%); group 16 309 (22.5%).

## [9] Roever, Knapp, Friede 2015 (PubMed 26573817, abstract)

- "Use of the modified mKH procedure is recommended, especially when only a few studies contribute to the meta-analysis and the involved studies' precisions (standard errors) vary."

## [18] Ahmad M. Synthesis 2026;2(6) (author's own article)

- URL: https://synthesis-medicine.org/index.php/journal/article/view/cochrane-modern-re
- Accessed: 10 December 2026. Page shows Vol. 2, No. 6 (August 2026), date published 2026-06-20, no DOI. It describes a "Q*/(k-1) floor".
