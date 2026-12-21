# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.048 | 0.176 | 0.058 | 0.987 | 1.00 | 118/330 | 12.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.729 | 0.246 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.247 | 0.686 | 0.258 | 0.928 | 0.88 | 327/330 | 92.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs40): Brier 0.0291, ECE 0.0189, reservoir fraction 0.101.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 184 | 0.01 | 0.01 |
| 0.1-0.2 | 15 | 0.16 | 0.13 |
| 0.2-0.3 | 3 | 0.25 | 0.00 |
| 0.3-0.4 | 10 | 0.34 | 0.10 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.5-0.6 | 11 | 0.54 | 0.18 |
| 0.6-0.7 | 9 | 0.64 | 0.11 |
| 0.7-0.8 | 4 | 0.75 | 1.00 |
| 0.8-0.9 | 7 | 0.83 | 0.29 |
| 0.9-1.0 | 85 | 1.00 | 0.99 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0002 [-0.0445, +0.0372]
- lineament_between_candidate_and_nearest_well: -0.0119 [-0.0277, +0.0068]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0287 [+0.0152, +0.0391] *
- lineament_between_candidate_and_nearest_well: +0.0010 [-0.0056, +0.0109]

**ccs40 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0285 [-0.0705, -0.0023] *
- lineament_between_candidate_and_nearest_well: -0.0129 [-0.0299, +0.0052]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
