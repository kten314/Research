# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.130 | 0.525 | 0.212 | 0.971 | 1.00 | 169/330 | 31.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.729 | 0.246 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.247 | 0.686 | 0.258 | 0.928 | 0.88 | 327/330 | 92.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs37): Brier 0.0450, ECE 0.0379, reservoir fraction 0.101.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 64 | 0.05 | 0.00 |
| 0.1-0.2 | 52 | 0.16 | 0.02 |
| 0.2-0.3 | 19 | 0.25 | 0.05 |
| 0.3-0.4 | 26 | 0.33 | 0.04 |
| 0.4-0.5 | 16 | 0.44 | 0.06 |
| 0.5-0.6 | 16 | 0.54 | 0.00 |
| 0.6-0.7 | 15 | 0.66 | 0.00 |
| 0.7-0.8 | 7 | 0.75 | 0.00 |
| 0.8-0.9 | 19 | 0.85 | 0.32 |
| 0.9-1.0 | 96 | 0.99 | 0.91 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0295 [-0.0265, +0.1420]
- lineament_between_candidate_and_nearest_well: -0.0069 [-0.0335, +0.0397]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0287 [+0.0152, +0.0391] *
- lineament_between_candidate_and_nearest_well: +0.0010 [-0.0056, +0.0109]

**ccs37 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0008 [-0.0463, +0.1050]
- lineament_between_candidate_and_nearest_well: -0.0079 [-0.0312, +0.0355]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
