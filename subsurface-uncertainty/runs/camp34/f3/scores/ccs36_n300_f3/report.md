# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.133 | 0.725 | 0.190 | 0.959 | 1.00 | 159/330 | 27.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.729 | 0.246 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.247 | 0.686 | 0.258 | 0.928 | 0.88 | 327/330 | 92.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs36): Brier 0.0467, ECE 0.0415, reservoir fraction 0.101.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 96 | 0.03 | 0.00 |
| 0.1-0.2 | 39 | 0.16 | 0.05 |
| 0.2-0.3 | 16 | 0.25 | 0.00 |
| 0.3-0.4 | 20 | 0.34 | 0.05 |
| 0.4-0.5 | 7 | 0.44 | 0.14 |
| 0.5-0.6 | 15 | 0.53 | 0.00 |
| 0.6-0.7 | 11 | 0.66 | 0.00 |
| 0.7-0.8 | 3 | 0.75 | 0.00 |
| 0.8-0.9 | 22 | 0.86 | 0.27 |
| 0.9-1.0 | 101 | 1.00 | 0.86 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0339 [-0.0268, +0.1637]
- lineament_between_candidate_and_nearest_well: -0.0156 [-0.0525, +0.0417]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0287 [+0.0152, +0.0391] *
- lineament_between_candidate_and_nearest_well: +0.0010 [-0.0056, +0.0109]

**ccs36 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0052 [-0.0500, +0.1268]
- lineament_between_candidate_and_nearest_well: -0.0166 [-0.0503, +0.0375]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
