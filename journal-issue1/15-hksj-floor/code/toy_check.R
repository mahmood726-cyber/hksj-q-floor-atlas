# Compare the simulation code's three toy cases with metafor (see SIMULATION_PLAN.md). Usage: Rscript toy_check.R
suppressMessages(library(metafor))
toys <- list(A_q_0.004 = list(y = c(0.30, 0.31, 0.29, 0.32), v = c(0.04, 0.05, 0.03, 0.06)),
             B_q_1.23 = list(y = c(0.10, 0.55, 0.30, 0.78, 0.05), v = c(0.05, 0.08, 0.04, 0.10, 0.06)),
             C_q_0.38 = list(y = c(0.20, 0.45, 0.30, 0.55), v = c(0.05, 0.07, 0.06, 0.08)))
ctl <- list(threshold = 1e-12, stepadj = 0.5, maxiter = 10000)
out <- list()
for (n in names(toys)) {
  d <- toys[[n]]
  z <- rma(d$y, d$v, method = "REML", test = "z", control = ctl)
  h <- rma(d$y, d$v, method = "REML", test = "knha", control = ctl)
  f <- rma(d$y, d$v, method = "REML", test = "adhoc", control = ctl)
  dl <- rma(d$y, d$v, method = "DL", test = "z")
  out[[n]] <- list(tau2 = z$tau2, wald_reml = c(z$ci.lb, z$ci.ub), wald_dl = c(dl$ci.lb, dl$ci.ub),
                   hksj_unfloored = c(h$ci.lb, h$ci.ub), hksj_floored = c(f$ci.lb, f$ci.ub))
}
cat(jsonlite::toJSON(out, digits = 12, auto_unbox = TRUE, pretty = TRUE), "\n")
