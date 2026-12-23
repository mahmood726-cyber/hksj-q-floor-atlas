# Simulation 3: one large study among small ones (POST HOC, requested by review)

Written 17 December 2026, before the first simulated data set of this design. All earlier results were known.

- Question: coverage of the same four 95% intervals when one study is much more precise than the rest (Roever 2015 reported that unfloored HKSJ exceeds its nominal error mainly with unequal precision).
- Data: normal effects as in the first simulation; one study with within-study variance 0.02, the other k-1 with 0.2 (ratio 10).
- Settings: k = 3, 5, 10, 20; true tau squared 0, 0.05, 0.2, 0.5; true effect 0 (0.3 for power).
- 10,000 replications per setting; seed 20261217 (spawned per setting).
- Estimators and intervals: the code of code/simulate.py, unchanged.
- Reporting: every setting is reported, whatever the result. These settings are not added to the count of 34 settings.
