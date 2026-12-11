# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.196 | 0.538 | 0.291 | 0.971 | 0.98 | 242/330 | 58.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.627 | 0.221 | 1.000 | 1.00 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (cck35): Brier 0.0850, ECE 0.0755, reservoir fraction 0.101.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 37 | 0.04 | 0.00 |
| 0.1-0.2 | 41 | 0.14 | 0.00 |
| 0.2-0.3 | 9 | 0.25 | 0.00 |
| 0.3-0.4 | 1 | 0.31 | 0.00 |
| 0.4-0.5 | 6 | 0.44 | 0.00 |
| 0.5-0.6 | 46 | 0.55 | 0.00 |
| 0.6-0.7 | 61 | 0.66 | 0.08 |
| 0.7-0.8 | 36 | 0.75 | 0.28 |
| 0.8-0.9 | 38 | 0.84 | 0.71 |
| 0.9-1.0 | 55 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1673 [-0.0005, +0.3023]
- lineament_between_candidate_and_nearest_well: -0.0190 [-0.0250, +0.0451]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0475 [-0.5456, +0.2945]
- lineament_between_candidate_and_nearest_well: +0.0424 [-0.0061, +0.0879]

**cck35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2147 [-0.2925, +0.8055]
- lineament_between_candidate_and_nearest_well: -0.0614 [-0.0778, +0.0104]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
