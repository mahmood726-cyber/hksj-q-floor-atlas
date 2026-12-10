# Paule-Mandel again with a tight root-finding tolerance (metafor's default is coarse).
# Usage: Rscript verify_pm.R <work dir> <results dir>
suppressMessages(library(metafor))
args <- commandArgs(trailingOnly = TRUE)
st <- read.csv(file.path(args[1], "study_effects.csv"))
m <- read.csv(file.path(args[2], "metafor.csv"))
a <- read.csv(file.path(args[2], "analyses.csv"))
a <- a[match(m$ma_id, a$ma_id), ]
differ <- is.na(m$pm_tau2) | abs(m$pm_tau2 - a$pm_tau2) > 1e-6 * pmax(a$pm_tau2, 1e-6)
ids <- m$ma_id[differ]
sp <- split(st[st$ma_id %in% ids, ], st$ma_id[st$ma_id %in% ids])
bad <- 0; fail <- 0
for (i in ids) {
  x <- sp[[i]]
  top <- 10 * (var(x$y) + max(x$v))
  r <- tryCatch(rma(yi = x$y, vi = x$v, method = "PM", test = "knha",
                    control = list(tol = 1e-14, tau2.max = top, maxiter = 10000)),
                error = function(e) NULL)
  if (is.null(r)) { fail <- fail + 1; next }
  ref <- a$pm_tau2[a$ma_id == i]
  if (abs(r$tau2 - ref) > 1e-6 * max(ref, min(x$v))) bad <- bad + 1
}
cat("PM refits:", length(ids), "still differing:", bad, "failed:", fail, "\n")
