# Simulation plan: coverage of Wald-type, DerSimonian-Laird, unfloored HKSJ and floored HKSJ intervals

Written 10 December 2026, before any simulated data set was generated. Not a registration; the hash of this file is stored in `results/plan_sim_sha256_before_run.txt` before the run.

## Question

In simple settings with a known true effect, which of four 95% confidence intervals for the combined effect is closest to its nominal coverage: (1) Wald-type with REML between-study variance; (2) Wald-type with the DerSimonian-Laird variance; (3) HKSJ with REML variance, unfloored; (4) HKSJ with REML variance, floored at max(1, q)? This is the "which interval is closer to nominal in these settings" question only. It does not show which interval is better in Cochrane data.

## Design (fixed here)

- Number of studies k in {3, 5, 10, 20}.
- True between-study variance tau2 in {0, 0.05, 0.2, 0.5}. Sixteen scenarios.
- Within-study variances v_i drawn independently for each study from Uniform(0.02, 0.2) (so study precisions differ by up to ten-fold). Effects y_i ~ Normal(mu, v_i + tau2).
- True effect mu = 0 (coverage of mu equals one minus the rejection rate of the null) and, in the same data sets shifted by 0.3, mu = 0.3 for power against the null.
- 10,000 replications per scenario; random generator numpy PCG64 with seed 20261211, one stream per scenario (spawned from that seed in the order k then tau2).
- Estimators: REML solved by Brent root finding on the restricted-likelihood score, with estimate zero if the score at zero is not positive; DerSimonian-Laird by the moment formula truncated at zero. q = sum w (y - mu_hat)^2 / (k - 1) with the corresponding weights. Intervals as in the main article: Wald-type mu_hat +- 1.96 sqrt(1/sum w); HKSJ mu_hat +- t_{k-1} sqrt(q/sum w); floored HKSJ with max(1, q) in place of q. The DerSimonian-Laird interval is Wald-type.

## Outcomes

Coverage of mu = 0 (percent), with Monte Carlo standard error; rejection rate of mu = 0 when mu = 0.3 (power); median interval width relative to the Wald-type REML interval; percentage of replications with q < 1 and with estimated tau2 = 0. Primary summary: absolute difference between coverage and 95%, by method and scenario.

## Checks before running

Three small hand-built data sets (one with q well below 1, one with q just above 1, one with q just below 1), for which the REML estimate, the unfloored and the floored HKSJ intervals are computed by hand and with metafor 5.0.1 (`test="knha"` and `test="adhoc"`); the simulation code must agree with metafor to 1e-6 on all three before the run. Retries: at most three.

## Limits stated in advance

Normal effects and normal within-study variability; variances known and independent of the effects (so no bias from estimating them); one variance distribution; no zero cells, no small-study effects, no non-normality; mu fixed rather than varying. The results say nothing about binary data with sparse events or about publication bias.

## Deviations

Any change after the run starts is recorded below with its reason.
