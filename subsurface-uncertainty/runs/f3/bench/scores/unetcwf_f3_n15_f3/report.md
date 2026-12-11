# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf_f3 | 0.091 | 0.290 | 0.057 | 0.941 | 0.85 | 125/330 | 22.2 | unetcwf_f3: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (unetcwf_f3): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (unetcwf_f3):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 150 | 0.03 | 0.00 |
| 0.1-0.2 | 25 | 0.16 | 0.08 |
| 0.2-0.3 | 12 | 0.26 | 0.33 |
| 0.3-0.4 | 18 | 0.34 | 0.28 |
| 0.4-0.5 | 13 | 0.45 | 0.15 |
| 0.5-0.6 | 17 | 0.53 | 0.47 |
| 0.6-0.7 | 18 | 0.65 | 0.67 |
| 0.7-0.8 | 22 | 0.75 | 0.68 |
| 0.8-0.9 | 35 | 0.85 | 0.91 |
| 0.9-1.0 | 20 | 0.93 | 0.85 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf_f3** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0212 [-0.0100, +0.0768]
- lineament_between_candidate_and_nearest_well: -0.0291 [-0.0548, +0.0171]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**unetcwf_f3 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0667 [-0.0063, +0.1876]
- lineament_between_candidate_and_nearest_well: -0.0371 [-0.0637, +0.0268]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
