# hksj-q-floor-atlas

**Status:** Analysis complete; manuscript draft in [journal-issue1/15-hksj-floor](journal-issue1/15-hksj-floor/manuscript.md). Not peer reviewed; declarations and author details are still to be confirmed by the author.

Quantifies the internal impact of the HKSJ Q-floor (`max(1, Q/(k−1))`) across 9,363 Cochrane meta-analyses from 534 reviews in the Pairwise70 files (REML refit). Sister project to `cochrane-modern-re`, `repro-floor-atlas`, `responder-floor-atlas`.

**Correction (12 December 2026): the floor is not a Cochrane requirement.** Earlier text in this repository said the Cochrane Handbook or RevMan requires the HKSJ Q-floor. That was wrong. The [Handbook, chapter 10](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10) (version 6.5.1, read 9-10 December 2026) says RevMan's default summary interval is Wald-type, says when to use HKSJ, and describes no floor. A [2023 Cochrane Statistical Methods Group presentation](https://methods.cochrane.org/statistics/sites/methods.cochrane.org.statistics/files/uploads/2023_colloquium_smgmeeting/smg-re-updates-v2.pdf) lists the modified (floored) HKSJ but does not include it in its recommendations. The floor is an optional modification. The numbers here describe how much it changes intervals; they do not show which interval is correct. Sources: `journal-issue1/15-hksj-floor/results/web_sources/`.

See [`docs/spec.md`](docs/spec.md) for the full design spec (pre-registered and left unedited; see Amendment 2 in [`docs/AMENDMENTS.md`](docs/AMENDMENTS.md)).

## Headline result (current manuscript)

In a REML refit of 9,363 meta-analyses from 534 Cochrane reviews, applying the floor changed the conclusion about no effect in 626 meta-analyses (6.7%; 95% CI 6.0 to 7.4), i.e. 626 of the 2,564 whose unfloored interval excluded no effect. Source: `journal-issue1/15-hksj-floor/results/analyses.csv`; checked by `journal-issue1/15-hksj-floor/code/verify_numbers.py`. Figures from the earlier analysis (v0.1.0 in the changelog) are superseded and should not be cited. Simulation results are in the manuscript.

## License

MIT.

<!-- journal-issue1:start -->
## Journal paper(s) from this project

This project has journal paper work in [journal-issue1/](journal-issue1/README.md). Read it before starting new analysis or writing. Nothing is peer reviewed or accepted. Status on 16 December 2026:

- `15-hksj-floor`: REVISED 12 Dec; AI review: minor revision in all three roles, no blocking items; fresh independent AI review 22 Dec: minor revision (fixes applied, not re-reviewed; AI review is not peer review)

Portfolio target: 40 papers at PMC flagship quality.
<!-- journal-issue1:end -->
