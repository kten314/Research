# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.155 | 0.453 | 0.241 | 0.968 | 0.97 | 232/330 | 54.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (cck35): Brier 0.0759, ECE 0.0629, reservoir fraction 0.101.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 53 | 0.05 | 0.00 |
| 0.1-0.2 | 33 | 0.14 | 0.00 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.3-0.4 | 10 | 0.37 | 0.00 |
| 0.4-0.5 | 18 | 0.44 | 0.00 |
| 0.5-0.6 | 78 | 0.53 | 0.05 |
| 0.6-0.7 | 46 | 0.66 | 0.30 |
| 0.7-0.8 | 13 | 0.75 | 0.54 |
| 0.8-0.9 | 49 | 0.84 | 0.92 |
| 0.9-1.0 | 28 | 0.97 | 0.96 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0690 [-0.0929, +0.1487]
- lineament_between_candidate_and_nearest_well: -0.0393 [-0.1025, -0.0005] *

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**cck35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2318 [+0.0165, +0.2749] *
- lineament_between_candidate_and_nearest_well: -0.0251 [-0.0850, +0.0554]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
