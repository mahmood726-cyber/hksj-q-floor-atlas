# hksj-q-floor-atlas

**Status:** Pre-registration in progress (spec under user review, no compute yet).

Quantifies the internal impact of the HKSJ Q-floor (`max(1, Q/(k−1))`) across the Pairwise70 Cochrane corpus (n = 6,386 MAs, REML τ²). Sister project to `cochrane-modern-re`, `repro-floor-atlas`, `responder-floor-atlas`.

**Correction (12 December 2026): the floor is not a Cochrane requirement.** Earlier text in this repository said the Cochrane Handbook or RevMan requires the HKSJ Q-floor. That was wrong. The [Handbook, chapter 10](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10) (version 6.5.1, read 9-10 December 2026) says RevMan's default summary interval is Wald-type, says when to use HKSJ, and describes no floor. A [2023 Cochrane Statistical Methods Group presentation](https://methods.cochrane.org/statistics/sites/methods.cochrane.org.statistics/files/uploads/2023_colloquium_smgmeeting/smg-re-updates-v2.pdf) lists the modified (floored) HKSJ but does not include it in its recommendations. The floor is an optional modification. The numbers here describe how much it changes intervals; they do not show which interval is correct. Sources: `journal-issue1/15-hksj-floor/results/web_sources/`.

See [`docs/spec.md`](docs/spec.md) for the full design spec (pre-registered and left unedited; see Amendment 2 in [`docs/AMENDMENTS.md`](docs/AMENDMENTS.md)).

## Headline question

Across the I²=0 subset of Pairwise70 (~3,500 MAs where `Q ≤ k−1` and HKSJ-no-floor narrows the SE below REML+Wald), what is the distribution of the precision overstatement and how often does applying the floor flip the significance verdict or directional conclusion?

## License

MIT.

<!-- journal-issue1:start -->
## Journal paper(s) from this project

This project has journal paper work in [journal-issue1/](journal-issue1/README.md). Read it before starting new analysis or writing. Nothing is peer reviewed or accepted. Status on 16 December 2026:

- `15-hksj-floor`: REVISED 12 Dec; AI review: minor revision in all three roles, no blocking items; fresh independent AI review 22 Dec: minor revision (fixes applied, not re-reviewed; AI review is not peer review)

Portfolio target: 40 papers at PMC flagship quality.
<!-- journal-issue1:end -->
