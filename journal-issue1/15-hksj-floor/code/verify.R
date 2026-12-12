# Independent check of the Python pooling against metafor on every eligible meta-analysis.
# Usage: Rscript verify.R <work dir> <results dir>
suppressMessages(library(metafor))
args <- commandArgs(trailingOnly = TRUE)
st <- read.csv(file.path(args[1], "study_effects.csv"))
a <- read.csv(file.path(args[2], "analyses.csv"))
elig <- with(a, overall_pooled == "True" & oe_data == "False" & latest_version == "True" &
               identified == "True" & !is.na(k) & k >= 2)
ids <- a$ma_id[elig]
sp <- split(st[st$ma_id %in% ids, ], st$ma_id[st$ma_id %in% ids])
fit <- function(d, test, method) {
  ctl <- list(stepadj = 0.5, maxiter = 10000, threshold = 1e-10)
  tryCatch(suppressWarnings(rma(yi = d$y, vi = d$v, method = method, test = test,
                                control = if (method == "REML") ctl else list())),
           error = function(e) NULL)
}
out <- vector("list", length(ids))
for (i in seq_along(ids)) {
  d <- sp[[ids[i]]]
  z <- fit(d, "z", "REML"); h <- fit(d, "knha", "REML"); f <- fit(d, "adhoc", "REML")
  dl <- fit(d, "knha", "DL"); pm <- fit(d, "knha", "PM")
  g <- function(m, what) if (is.null(m)) NA_real_ else as.numeric(m[[what]])[1]
  out[[i]] <- data.frame(ma_id = ids[i], tau2 = g(z, "tau2"), mu = g(z, "beta"),
    z_lb = g(z, "ci.lb"), z_ub = g(z, "ci.ub"), h_lb = g(h, "ci.lb"), h_ub = g(h, "ci.ub"),
    f_lb = g(f, "ci.lb"), f_ub = g(f, "ci.ub"),
    dl_tau2 = g(dl, "tau2"), dl_lb = g(dl, "ci.lb"), dl_ub = g(dl, "ci.ub"),
    pm_tau2 = g(pm, "tau2"), pm_lb = g(pm, "ci.lb"), pm_ub = g(pm, "ci.ub"))
}
write.csv(do.call(rbind, out), file.path(args[2], "metafor.csv"), row.names = FALSE)
cat("metafor", as.character(packageVersion("metafor")), "R", as.character(getRversion()),
    "fitted", length(ids), "\n")
