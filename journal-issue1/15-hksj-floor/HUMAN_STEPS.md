# Human steps for paper 15 (HKSJ floor): what a second person must re-run or check

Target: about 9 hours including steps 11 to 13 (step 13 depends on another person) for a statistician with R and Python, plus access to the Cochrane Library and RevMan Web. Nothing here needs the author. Record the result of each step (date, person, pass or fail, notes) at the bottom.

## Before starting (10 minutes)

Work in a copy of the paper folder. You need Python 3.13 with pandas, numpy, scipy, matplotlib and python-docx; R 4.6 with metafor 5.0.1 if you do step 6.

## Steps

| # | Step | Time | Pass criterion |
|---|---|---|---|
| 1 | Re-run the summary pipeline from the supplied per-analysis file: `python code/summarise.py`, `python code/round4.py`, `python code/round5.py`, `python code/round6.py`, `python code/figure_regime.py`, `python code/build.py`, `python code/verify_numbers.py` | 15 min | `results/summary.json` unchanged; `verify_numbers.py` prints 0 mismatches |
| 2 | Re-derive the headline counts yourself, without the code, from `results/analyses.csv`: keep rows with estimable intervals from the latest review version with an overall pooled estimate (expect 9,363 rows, 534 reviews); count rows where the unfloored REML interval excludes the null and the floored one does not (expect 626); restrict to REML tau² > 0 and k ≥ 3 (expect 4,096 rows and 56 changed) | 20 min | Counts match |
| 3 | Read Handbook chapter 10, sections 10.10.4.4 and 10.10.4.5, and the 2023 Methods Group slides cited as [11]. Decide whether "HKSJ when tau² > 0 and three or more studies; otherwise Wald-type" is a fair reading, and whether the floor is mentioned anywhere | 20 min | Written yes or no, with the alternative reading if no |
| 4 | Spot-check 30 analyses against the Cochrane Library: draw them with `python -c "import pandas as pd; a=pd.read_csv('results/analyses.csv'); e=a[a.reml_sig_un.notna()&(a.latest_version==True)&(a.overall_pooled==True)]; print(e.sample(30, random_state=1)[['ma_id','k','reml_mu','reml_h_wald']].to_string())"`. For each, open the review, find the analysis (review id, comparison number, analysis number), and compare the number of studies and the pooled estimate (log scale for ratios) | 80 min | Number of studies equal; pooled estimate equal after allowing for the random-effects method used in the review. Report any analysis that differs |
| 5 | Test what RevMan does. Pick 10 analyses with at least three studies where `reml_q` is below 0.7 (5 with `reml_tau2` above 0 and 5 with `reml_tau2` equal to 0). In RevMan Web set the random-effects method to REML with the HKSJ confidence interval; compare the interval with `reml_mu ± reml_h_un` (unfloored) and `reml_mu ± reml_h_fl` (floored) | 45 min | For each of the 10, say which interval RevMan reports. If RevMan reports the floored interval, the paper's reading of the Handbook-selected situation must be revised |
| 6 | Optional, if R and the source review files are available: re-run `Rscript code/review_check.R <Pairwise70/data> <output dir>` (about 15 minutes) and compare the output with `results/review_check.json` | 20 min | Identical |
| 7 | Optional, in an environment where the `pyreadr` package loads: re-run `python code/analyse.py --data <Pairwise70/data> --work <dir>` and compare `results/analyses.csv` (checksum) with the supplied file | 30 min | Identical |
| 8 | Read the main text against Tables 1 to 4 and Figure 2 once, checking each number in the Abstract and Results | 20 min | No discrepancy |
| 9 | Re-run the simulation: `python code/simulate.py` (a few minutes; fixed seed) and compare `results/simulation.csv` with the supplied file; separately run `Rscript code/toy_check.R` and confirm `results/toy_check.txt` (simulation code against metafor on three toy data sets, difference below 1e-6). Read `SIMULATION_PLAN.md` and confirm the design in the main text matches it, and that its hash in `results/plan_sim_sha256_before_run.txt` matches the file | 25 min | Identical CSV; toy check passes |
| 10 | Check that the three meta-analyses named in the main text where metafor differs at 1e-6 (two with more than one likelihood peak, one rounding) are correctly described: fit each in metafor and compare the restricted log-likelihood at both candidate variance estimates | 20 min | Our estimate has the higher likelihood in the first two |
| 11 | Independent re-run: a person other than the author runs steps 2, 6, 7 and 9 on a clean machine and records the result and date | 2 h | Identical outputs; name and date for the Declarations |
| 12 | Provenance: confirm how and when the Pairwise70 files were downloaded, who assembled them, the scope of Cochrane's permission (wording to be supplied), and the status of any correction to ref 17 (earlier loader bug); write the exact wording into Data availability and Competing interests | 30 min | Placeholders in the manuscript replaced |
| 13 | Statistician co-check: a statistician other than the author reads Methods and the two simulation plans, re-derives the three toy cases, and either joins as an author or is named in Acknowledgements with consent | 3 h | Written sign-off or list of corrections |
| 14 | Binary simulation: run `python code/simulate2.py` and compare `results/simulation2.csv`; check `SIMULATION_PLAN_2.md` hash against `results/plan2_sha256_before_run.txt` | 20 min | Identical |

## What each step closes

Steps 1, 2 and 8 close "no second person repeated the work". Step 4 closes "data not checked against trial reports". Step 3 closes "the Handbook rule is the author's own reading". Step 5 closes "what RevMan's software calculates". Steps 6 and 7 close reproducibility from the raw files. Steps 9 and 10 close the simulation and the three metafor disagreements.

## Not covered here (owner, not a statistician)

Provenance and terms of use of the source collection; licence of the supplementary data; correction decision for the author's earlier article on the same collection; authorship, funding, ethics and competing-interest facts; arrangement for an independent handling editor.

## Record

| Step | Date | Person | Result | Notes |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |
| 7 | | | | |
| 8 | | | | |
