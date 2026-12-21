# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.094 | 0.375 | 0.057 | 0.931 | 0.76 | 69/273 | 15.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.238 | 0.669 | 0.230 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.240 | 0.908 | 0.76 | 271/273 | 81.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs39): Brier 0.0531, ECE 0.0564, reservoir fraction 0.035.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 154 | 0.01 | 0.01 |
| 0.1-0.2 | 32 | 0.14 | 0.19 |
| 0.2-0.3 | 8 | 0.25 | 0.38 |
| 0.3-0.4 | 10 | 0.32 | 0.40 |
| 0.4-0.5 | 1 | 0.44 | 1.00 |
| 0.8-0.9 | 27 | 0.86 | 0.74 |
| 0.9-1.0 | 41 | 0.96 | 0.76 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0484 [-0.0021, +0.1114]
- lineament_between_candidate_and_nearest_well: +0.0065 [-0.0339, +0.0390]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0095 [+0.0007, +0.0158] *
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0035, +0.0045]

**ccs39 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0390 [-0.0122, +0.0989]
- lineament_between_candidate_and_nearest_well: +0.0054 [-0.0314, +0.0344]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
