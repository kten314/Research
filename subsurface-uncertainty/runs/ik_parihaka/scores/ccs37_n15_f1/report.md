# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.044 | 0.255 | 0.064 | 0.973 | 1.00 | 59/290 | 6.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ccs37): Brier 0.0508, ECE 0.0535, reservoir fraction 0.037.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 214 | 0.00 | 0.02 |
| 0.1-0.2 | 9 | 0.13 | 0.22 |
| 0.2-0.3 | 3 | 0.25 | 0.33 |
| 0.3-0.4 | 5 | 0.35 | 0.60 |
| 0.4-0.5 | 3 | 0.44 | 1.00 |
| 0.5-0.6 | 7 | 0.53 | 1.00 |
| 0.6-0.7 | 9 | 0.66 | 1.00 |
| 0.7-0.8 | 4 | 0.75 | 1.00 |
| 0.8-0.9 | 17 | 0.85 | 1.00 |
| 0.9-1.0 | 19 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0189 [-0.0507, +0.0297]
- lineament_between_candidate_and_nearest_well: -0.0454 [-0.0828, +0.0131]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**ccs37 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0100 [-0.1080, +0.0801]
- lineament_between_candidate_and_nearest_well: +0.0479 [-0.0307, +0.1159]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
