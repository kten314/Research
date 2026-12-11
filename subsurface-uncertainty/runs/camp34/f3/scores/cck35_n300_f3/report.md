# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.071 | 0.267 | 0.128 | 0.971 | 1.00 | 137/330 | 20.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.729 | 0.246 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.247 | 0.686 | 0.258 | 0.928 | 0.88 | 327/330 | 92.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (cck35): Brier 0.0385, ECE 0.0303, reservoir fraction 0.101.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 83 | 0.02 | 0.01 |
| 0.1-0.2 | 58 | 0.15 | 0.03 |
| 0.2-0.3 | 17 | 0.25 | 0.00 |
| 0.3-0.4 | 35 | 0.34 | 0.03 |
| 0.4-0.5 | 19 | 0.44 | 0.11 |
| 0.5-0.6 | 19 | 0.52 | 0.11 |
| 0.6-0.7 | 12 | 0.64 | 0.25 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 9 | 0.84 | 0.89 |
| 0.9-1.0 | 77 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0239 [-0.0173, +0.0370]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0186, +0.0191]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0287 [+0.0152, +0.0391] *
- lineament_between_candidate_and_nearest_well: +0.0010 [-0.0056, +0.0109]

**cck35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0048 [-0.0481, +0.0053]
- lineament_between_candidate_and_nearest_well: -0.0031 [-0.0197, +0.0227]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
