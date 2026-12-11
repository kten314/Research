# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.218 | 0.989 | 0.241 | 0.861 | 0.67 | 211/330 | 46.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.237 | 0.668 | 0.173 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.173 | 0.818 | 0.56 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (cck35): Brier 0.0970, ECE 0.0936, reservoir fraction 0.101.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 90 | 0.01 | 0.00 |
| 0.1-0.2 | 12 | 0.15 | 0.08 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.3-0.4 | 15 | 0.35 | 0.00 |
| 0.4-0.5 | 7 | 0.44 | 0.00 |
| 0.5-0.6 | 26 | 0.55 | 0.15 |
| 0.6-0.7 | 40 | 0.67 | 0.25 |
| 0.7-0.8 | 12 | 0.75 | 0.42 |
| 0.8-0.9 | 56 | 0.85 | 0.57 |
| 0.9-1.0 | 70 | 0.97 | 0.64 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0033 [-0.0727, +0.1639]
- lineament_between_candidate_and_nearest_well: +0.0244 [-0.0053, +0.0372]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0016 [-0.0300, +0.0181]
- lineament_between_candidate_and_nearest_well: +0.0041 [+0.0013, +0.0350] *

**cck35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0018 [-0.0884, +0.1856]
- lineament_between_candidate_and_nearest_well: +0.0203 [-0.0102, +0.0340]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
