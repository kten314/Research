# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.080 | 0.796 | 0.092 | 0.865 | 0.81 | 55/338 | 15.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.290 | 0.774 | 0.336 | 0.500 | 0.50 | 338/338 | 104.0 | constant = well success rate |
| nearest | 0.260 | 0.713 | 0.374 | 0.814 | 0.79 | 337/338 | 103.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs39): Brier 0.0220, ECE 0.0189, reservoir fraction 0.037.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 252 | 0.00 | 0.08 |
| 0.1-0.2 | 15 | 0.17 | 0.00 |
| 0.2-0.3 | 8 | 0.25 | 0.38 |
| 0.3-0.4 | 8 | 0.34 | 0.12 |
| 0.4-0.5 | 1 | 0.44 | 1.00 |
| 0.5-0.6 | 5 | 0.53 | 0.60 |
| 0.6-0.7 | 8 | 0.66 | 1.00 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 7 | 0.84 | 1.00 |
| 0.9-1.0 | 32 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0226 [-0.0466, +0.0131]
- lineament_between_candidate_and_nearest_well: +0.0320 [-0.0019, +0.0651]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0407 [+0.0253, +0.0516] *
- lineament_between_candidate_and_nearest_well: -0.0003 [-0.0108, +0.0014]

**ccs39 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0634 [-0.0839, -0.0369] *
- lineament_between_candidate_and_nearest_well: +0.0324 [+0.0010, +0.0654] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
