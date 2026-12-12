# Second check added at statistical review (9 December 2026): rebuild the eligible set and the
# headline counts straight from the review files, without the Python loader or its outputs.
# Fits use metafor at its DEFAULT convergence settings, to show what depends on the tolerance.
# The script was written by an AI reviewer and corrected after comparing its eligible set
# with the main one, so it is a second implementation, not a blind replication.
# Usage: Rscript review_check.R <Pairwise70/data> <results dir>     (about 15 minutes)
suppressMessages(library(metafor))
args <- commandArgs(trailingOnly = TRUE)
nz <- function(v) ifelse(is.na(v), 0, v)

files <- list.files(args[1], pattern = "rda$", full.names = TRUE)
all <- lapply(files, function(p) {
  e <- new.env(); load(p, e); x <- get(ls(e)[1], e); x$file <- sub("_data.rda$", "", basename(p))
  for (n in names(x)) if (is.logical(x[[n]])) x[[n]] <- as.numeric(x[[n]])
  x
})
cols <- unique(unlist(lapply(all, names)))
D <- do.call(rbind, lapply(all, function(x) { for (n in setdiff(cols, names(x))) x[[n]] <- NA; x[cols] }))
D$cd <- sub("_.*", "", D$file)
D$pub <- 1L
has <- grepl("_pub", D$file)
D$pub[has] <- as.integer(gsub("[^0-9]", "", sub(".*_pub", "", D$file[has])))
D$ma <- paste(D$file, D$Analysis.group, D$Analysis.number)
loaded <- length(unique(D$ma))
D <- D[D$pub == tapply(D$pub, D$cd, max)[D$cd], ]
mixed_names <- sum(tapply(D$Analysis.name, D$ma, function(z) length(unique(z))) > 1)

clean <- function(y, v) { b <- !is.finite(y) | !is.finite(v) | v <= 0; y[b] <- NA; v[b] <- NA; list(y = y, v = v) }
binary <- function(x, m, drop00 = TRUE) {
  a <- x$Experimental.cases; n1 <- x$Experimental.N; c <- x$Control.cases; n2 <- x$Control.N
  ok <- !is.na(a + n1 + c + n2) & n1 > 0 & n2 > 0
  y <- v <- rep(NA_real_, nrow(x))
  if (m %in% c("RR", "OR")) {
    if (any(ok)) {
      e <- suppressWarnings(escalc(m, ai = a[ok], n1i = n1[ok], ci = c[ok], n2i = n2[ok],
                                   add = 0.5, to = "only0", drop00 = drop00))
      y[ok] <- e$yi; v[ok] <- e$vi
    }
  } else if (m == "PETO") {
    N <- n1 + n2; t <- a + c; V <- n1 * n2 * t * (N - t) / (N^2 * (N - 1))
    y <- (a - n1 * t / N) / V; v <- 1 / V
  } else {
    y <- a / n1 - c / n2; v <- a / n1 * (1 - a / n1) / n1 + c / n2 * (1 - c / n2) / n2
    p <- (a + .5) / (n1 + 1); q <- (c + .5) / (n2 + 1)
    v <- ifelse(!is.na(v) & v > 0, v, p * (1 - p) / (n1 + 1) + q * (1 - q) / (n2 + 1))
    y[!ok] <- NA
  }
  clean(y, v)
}
effects <- function(x) {
  out <- list()
  sds <- any(nz(x$Experimental.SD) > 0 | nz(x$Control.SD) > 0)
  if (!sds && any(!is.na(x$Experimental.cases) & nz(x$Experimental.N) > 0))
    for (m in c("RR", "OR", "PETO", "RD")) out[[m]] <- binary(x, m)
  if (sds) {
    m1 <- x$Experimental.mean; s1 <- x$Experimental.SD; n1 <- x$Experimental.N
    m2 <- x$Control.mean; s2 <- x$Control.SD; n2 <- x$Control.N
    ok <- !is.na(m1 + s1 + n1 + m2 + s2 + n2) & s1 > 0 & s2 > 0 & n1 > 0 & n2 > 0
    out$MD <- clean(ifelse(ok, m1 - m2, NA), s1^2 / n1 + s2^2 / n2)
    N <- n1 + n2
    g <- (m1 - m2) / sqrt(((n1 - 1) * s1^2 + (n2 - 1) * s2^2) / (N - 2)) * (1 - 3 / (4 * N - 9))
    out$SMD <- clean(ifelse(ok & N > 3.94, g, NA), N / (n1 * n2) + g^2 / (2 * (N - 3.94)))
  }
  if (any(nz(x$GIV.SE) > 0) && (any(nz(x$GIV.Mean) != 0) || !any(nz(x$Experimental.N) > 0)))
    out$GIVD <- out$GIVR <- clean(ifelse(nz(x$GIV.SE) > 0, x$GIV.Mean, NA), x$GIV.SE^2)
  out
}

fit <- function(y, v, test) {
  f <- function(ctl) suppressWarnings(rma(yi = y, vi = v, method = "REML", test = test, control = ctl))
  tryCatch(f(list()), error = function(e) f(list(stepadj = 0.3, maxiter = 100000)))
}
excl <- function(m) m$ci.lb > 1e-12 | m$ci.ub < -1e-12
gen_q <- function(y, v, t2) {
  if (diff(range(y)) <= 1e-12 * max(1, abs(y))) return(0)
  w <- 1 / (v + t2); sum(w * (y - sum(w * y) / sum(w))^2) / (length(y) - 1)
}

rows <- list(); first_binary <- list()
sp <- split(D, D$ma)
sp <- sp[order(sapply(sp, function(x) x$cd[1]), sapply(sp, function(x) x$Analysis.group[1]),
               sapply(sp, function(x) x$Analysis.number[1]))]
for (id in names(sp)) {
  x <- sp[[id]]
  ws <- sum(x$Weight, na.rm = TRUE)
  x <- x[is.na(x$Applicability) | x$Applicability != "SUBGROUP_ONLY", ]
  if (!(ws >= 99 && ws <= 101) || any(nz(x$O.E) != 0)) next
  E <- effects(x); if (!length(E)) next
  sc <- sapply(names(E), function(m) {
    y <- E[[m]]$y; sh <- if (m %in% c("RR", "OR", "PETO", "GIVR")) exp(y) else y
    u <- is.finite(y) & is.finite(x$Mean); if (!any(u)) return(c(0, -Inf))
    d <- abs(sh[u] - x$Mean[u])
    c(mean(d <= pmax(2e-6, 2e-5 * abs(x$Mean[u]))), -median(d / (abs(x$Mean[u]) + 1e-6)))
  })
  best <- names(E)[order(-sc[1, ], -sc[2, ])][1]
  # first binary analysis of each review, odds ratio (comparison with Jackson et al.)
  if (!is.null(E$OR) && any(nz(x$Experimental.cases) > 0 | nz(x$Control.cases) > 0 | best %in% c("RR", "OR", "PETO", "RD")) &&
      sum(is.finite(E$OR$y)) >= 2 && is.null(first_binary[[x$cd[1]]]))
    first_binary[[x$cd[1]]] <- list(y = E$OR$y[is.finite(E$OR$y)], v = E$OR$v[is.finite(E$OR$y)])
  y <- E[[best]]$y; v <- E[[best]]$v; ok <- is.finite(y)
  if (sum(ok) < 2 || sc[1, best] < 0.9) next
  y <- y[ok]; v <- v[ok]
  a <- fit(y, v, "z"); b <- fit(y, v, "knha"); f <- fit(y, v, "adhoc")
  rows[[id]] <- data.frame(cd = x$cd[1], k = length(y), t0 = a$tau2 <= 1e-10, q = gen_q(y, v, a$tau2),
                           sw = excl(a), su = excl(b), sf = excl(f))
}
R <- do.call(rbind, rows)
hb <- ifelse(!R$t0 & R$k >= 3, R$su, R$sw)
reg <- !R$t0 & R$k >= 3   # the regime in which the Handbook text selects HKSJ, at the fitted tolerance

groups <- function(S) {
  s <- do.call(rbind, lapply(S, function(d) {
    m <- fit(d$y, d$v, "knha"); w <- 1 / (d$v + m$tau2)
    data.frame(k = length(d$y), t0 = m$tau2 <= 1e-10, q = gen_q(d$y, d$v, m$tau2),
               wide = (m$ci.ub - m$ci.lb) > 2 * qnorm(.975) * sqrt(1 / sum(w)))
  }))
  g <- function(z) {
    p <- !z$t0; big <- z$q > 1 + 1e-8
    100 * c(g1 = mean(p & big), g5 = mean(p & !big & z$wide), g7_8 = mean(p & !big & !z$wide),
            g9 = mean(!p & big), g13 = mean(!p & !big & z$wide), g16 = mean(!p & !big & !z$wide), pos = mean(p))
  }
  list(k3_n = sum(s$k >= 3), k3 = g(s[s$k >= 3, ]), k2_n = sum(s$k == 2), k2 = g(s[s$k == 2, ]))
}
j <- groups(first_binary)

num <- function(x) paste(sprintf('"%s": %s', names(x), signif(x, 6)), collapse = ", ")
out <- sprintf(paste0('{"metafor": "%s", "loaded": %d, "analyses_with_two_names": %d, "eligible": %d, ',
  '"reviews": %d, "studies": %d, "primary": %d, "excl_unfloored": %d, "excl_floored": %d, "excl_wald": %d, ',
  '"floor_acts": %d, "tau2_zero_default": %d, "excl_handbook_default": %d, "floored_vs_handbook_default": %d, ',
  '"regime_default_n": %d, "regime_default_changes": %d, "regime_default_floor_acts": %d, ',
  '"jackson_default": {"k3_n": %d, "k2_n": %d, "k3": {%s}, "k2": {%s}}}'),
  as.character(packageVersion("metafor")), loaded, mixed_names, nrow(R), length(unique(R$cd)), sum(R$k),
  sum(R$su & !R$sf), sum(R$su), sum(R$sf), sum(R$sw), sum(R$q < 1 - 1e-8), sum(R$t0), sum(hb), sum(R$sf != hb),
  sum(reg), sum(reg & R$su & !R$sf), sum(reg & R$q < 1 - 1e-8),
  j$k3_n, j$k2_n, num(j$k3), num(j$k2))
writeLines(out, file.path(args[2], "review_check.json"))
cat(out, "\n")
