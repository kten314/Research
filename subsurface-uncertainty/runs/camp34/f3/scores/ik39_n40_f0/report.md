# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.090 | 0.332 | 0.056 | 0.890 | 0.76 | 53/338 | 20.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.333 | 0.863 | 0.394 | 0.500 | 0.50 | 338/338 | 104.0 | constant = well success rate |
| nearest | 0.322 | 0.840 | 0.390 | 0.849 | 0.66 | 338/338 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik39): Brier 0.0200, ECE 0.0110, reservoir fraction 0.037.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 168 | 0.02 | 0.06 |
| 0.1-0.2 | 76 | 0.15 | 0.13 |
| 0.2-0.3 | 23 | 0.25 | 0.22 |
| 0.3-0.4 | 18 | 0.34 | 0.28 |
| 0.4-0.5 | 5 | 0.44 | 0.40 |
| 0.5-0.6 | 8 | 0.52 | 0.75 |
| 0.6-0.7 | 11 | 0.66 | 1.00 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 15 | 0.84 | 1.00 |
| 0.9-1.0 | 9 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0511 [-0.1319, +0.0410]
- lineament_between_candidate_and_nearest_well: +0.0337 [-0.0071, +0.1010]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0370 [+0.0232, +0.0541] *
- lineament_between_candidate_and_nearest_well: -0.0168 [-0.0330, -0.0005] *

**ik39 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0881 [-0.1850, +0.0172]
- lineament_between_candidate_and_nearest_well: +0.0505 [+0.0000, +0.1290] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
