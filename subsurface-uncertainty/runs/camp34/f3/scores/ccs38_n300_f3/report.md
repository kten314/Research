# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.116 | 0.542 | 0.171 | 0.973 | 1.00 | 153/330 | 25.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.729 | 0.246 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.247 | 0.686 | 0.258 | 0.928 | 0.88 | 327/330 | 92.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs38): Brier 0.0371, ECE 0.0345, reservoir fraction 0.101.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 105 | 0.02 | 0.00 |
| 0.1-0.2 | 46 | 0.15 | 0.02 |
| 0.2-0.3 | 10 | 0.25 | 0.10 |
| 0.3-0.4 | 16 | 0.35 | 0.06 |
| 0.4-0.5 | 4 | 0.44 | 0.00 |
| 0.5-0.6 | 14 | 0.54 | 0.07 |
| 0.6-0.7 | 12 | 0.66 | 0.00 |
| 0.7-0.8 | 4 | 0.75 | 0.00 |
| 0.8-0.9 | 19 | 0.84 | 0.21 |
| 0.9-1.0 | 100 | 1.00 | 0.89 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0271 [-0.0240, +0.1515]
- lineament_between_candidate_and_nearest_well: -0.0165 [-0.0472, +0.0348]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0287 [+0.0152, +0.0391] *
- lineament_between_candidate_and_nearest_well: +0.0010 [-0.0056, +0.0109]

**ccs38 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0016 [-0.0526, +0.1146]
- lineament_between_candidate_and_nearest_well: -0.0175 [-0.0450, +0.0306]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
