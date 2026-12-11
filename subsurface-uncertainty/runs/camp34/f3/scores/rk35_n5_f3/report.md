# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.183 | 0.478 | 0.248 | 0.901 | 1.00 | 242/330 | 58.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.627 | 0.221 | 1.000 | 1.00 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (rk35): Brier 0.0842, ECE 0.0805, reservoir fraction 0.101.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 88 | 0.00 | 0.00 |
| 0.5-0.6 | 24 | 0.56 | 0.29 |
| 0.6-0.7 | 150 | 0.63 | 0.15 |
| 0.7-0.8 | 6 | 0.75 | 1.00 |
| 0.8-0.9 | 7 | 0.86 | 1.00 |
| 0.9-1.0 | 55 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1678 [+0.0363, +0.2593] *
- lineament_between_candidate_and_nearest_well: -0.0204 [-0.0224, +0.0254]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0475 [-0.5456, +0.2945]
- lineament_between_candidate_and_nearest_well: +0.0424 [-0.0061, +0.0879]

**rk35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2153 [-0.2570, +0.7864]
- lineament_between_candidate_and_nearest_well: -0.0627 [-0.0809, +0.0053]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
