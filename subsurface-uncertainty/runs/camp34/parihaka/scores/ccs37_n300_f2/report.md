# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.091 | 0.325 | 0.101 | 0.957 | 0.80 | 110/273 | 17.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.299 | 0.793 | 0.338 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.271 | 0.735 | 0.355 | 0.847 | 0.73 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs37): Brier 0.0439, ECE 0.0455, reservoir fraction 0.035.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 125 | 0.02 | 0.00 |
| 0.1-0.2 | 25 | 0.14 | 0.00 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.3-0.4 | 11 | 0.34 | 0.00 |
| 0.4-0.5 | 7 | 0.44 | 0.00 |
| 0.5-0.6 | 14 | 0.53 | 0.29 |
| 0.6-0.7 | 16 | 0.66 | 0.38 |
| 0.7-0.8 | 7 | 0.75 | 0.71 |
| 0.8-0.9 | 46 | 0.85 | 0.74 |
| 0.9-1.0 | 20 | 0.95 | 0.90 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0632 [-0.0003, +0.0867]
- lineament_between_candidate_and_nearest_well: +0.0019 [-0.0175, +0.0188]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0284 [+0.0242, +0.0390] *
- lineament_between_candidate_and_nearest_well: +0.0020 [-0.0013, +0.0061]

**ccs37 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0348 [-0.0392, +0.0630]
- lineament_between_candidate_and_nearest_well: -0.0001 [-0.0214, +0.0149]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
