# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.227 | 0.809 | 0.117 | 0.491 | 0.35 | 8/330 | 60.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs38): Brier 0.0850, ECE 0.0593, reservoir fraction 0.101.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 37 | 0.05 | 0.41 |
| 0.1-0.2 | 165 | 0.16 | 0.28 |
| 0.2-0.3 | 63 | 0.25 | 0.22 |
| 0.3-0.4 | 57 | 0.33 | 0.37 |
| 0.4-0.5 | 6 | 0.44 | 0.17 |
| 0.5-0.6 | 2 | 0.53 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1804 [-0.2158, -0.0197] *
- lineament_between_candidate_and_nearest_well: -0.0301 [-0.1037, +0.0209]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**ccs38 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0176 [-0.0293, -0.0128] *
- lineament_between_candidate_and_nearest_well: -0.0159 [-0.0225, +0.0009]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
