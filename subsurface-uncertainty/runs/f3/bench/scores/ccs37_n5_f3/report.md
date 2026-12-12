# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.174 | 0.529 | 0.255 | 0.877 | 0.92 | 202/330 | 53.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs37): Brier 0.0554, ECE 0.0427, reservoir fraction 0.101.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 7 | 0.19 | 0.14 |
| 0.2-0.3 | 26 | 0.25 | 0.04 |
| 0.3-0.4 | 95 | 0.35 | 0.09 |
| 0.4-0.5 | 45 | 0.44 | 0.11 |
| 0.5-0.6 | 52 | 0.53 | 0.06 |
| 0.6-0.7 | 42 | 0.66 | 0.48 |
| 0.7-0.8 | 30 | 0.75 | 0.87 |
| 0.8-0.9 | 31 | 0.82 | 0.97 |
| 0.9-1.0 | 2 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0316 [-0.0748, +0.0600]
- lineament_between_candidate_and_nearest_well: -0.0161 [-0.0582, +0.0126]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**ccs37 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1944 [+0.0301, +0.2359] *
- lineament_between_candidate_and_nearest_well: -0.0019 [-0.0481, +0.0904]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
