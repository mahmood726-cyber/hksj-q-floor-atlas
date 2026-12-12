# Simulation plan 2: binary outcomes (log odds ratio), unequal study sizes, low baseline risk and sparse events

Written 10 December 2026 after the first simulation (`SIMULATION_PLAN.md`) and before any binary data set was generated. Its hash is stored in `results/plan2_sha256_before_run.txt` before the run.

## Question
As in plan 1, which of four 95% intervals for the combined log odds ratio is closest to nominal coverage in simulated binary data: Wald-type with REML variance; Wald-type with DerSimonian-Laird variance; HKSJ with REML variance unfloored; HKSJ with REML variance floored at max(1, q)?

## Design (fixed here)
- Studies k in {3, 5, 10}; true between-study variance of the log odds ratio tau2 in {0, 0.1, 0.4}; control-group risk fixed per setting at 0.10 (low) or 0.02 (sparse): 18 settings.
- Per-arm sample size n_i = round(exp(U)), U uniform on [log 20, log 400] (unequal study sizes, equal arms). Study log odds ratio theta_i ~ Normal(mu, tau2); treated risk from logit(p0) + theta_i. Events ~ Binomial independently.
- True mu = 0 (coverage; one minus coverage is the null rejection rate) and mu = 0.7 (power against the null), using the same simulated study sizes and a new draw of events.
- 10,000 replications per setting, numpy PCG64, seed 20261212 spawned in order k, tau2, risk.
- Continuity rule, as in the Cochrane analysis: 0.5 is added to all four cells of a study only if at least one cell is zero; a study with no events in both arms or events in every participant in both arms is excluded. Variance 1/a + 1/b + 1/c + 1/d. A replication with fewer than 2 usable studies is discarded and counted. Estimators and intervals exactly as in plan 1 (same code functions, imported).

## Outcomes
Coverage of mu = 0, null rejection when mu = 0.7, percentage of replications with a zero cell, percentage discarded, percentage with q below 1, percentage with estimated tau2 zero. Primary summary: absolute distance of coverage from 95%.

## Limits stated in advance
Equal arms, constant control risk across studies, normal random effects on the log odds ratio, no small-study effects, one study-size distribution. The Wald and HKSJ intervals use the continuity-corrected log odds ratio and its approximate variance, which is the approach the data analysis used; exact or beta-binomial methods are not compared. Results apply to these settings only.

## Deviations
Recorded below with reasons.
