# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.105 | 0.334 | 0.137 | 0.929 | 0.82 | 117/338 | 26.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.290 | 0.774 | 0.336 | 0.500 | 0.50 | 338/338 | 104.0 | constant = well success rate |
| nearest | 0.260 | 0.713 | 0.374 | 0.814 | 0.79 | 337/338 | 103.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs37): Brier 0.0312, ECE 0.0404, reservoir fraction 0.037.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 90 | 0.04 | 0.01 |
| 0.1-0.2 | 63 | 0.16 | 0.02 |
| 0.2-0.3 | 23 | 0.25 | 0.09 |
| 0.3-0.4 | 45 | 0.34 | 0.16 |
| 0.4-0.5 | 13 | 0.44 | 0.15 |
| 0.5-0.6 | 27 | 0.54 | 0.26 |
| 0.6-0.7 | 11 | 0.65 | 0.27 |
| 0.7-0.8 | 4 | 0.75 | 0.25 |
| 0.8-0.9 | 12 | 0.85 | 0.58 |
| 0.9-1.0 | 50 | 0.98 | 0.94 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0175 [-0.0391, +0.0618]
- lineament_between_candidate_and_nearest_well: +0.0051 [-0.0373, +0.0472]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0407 [+0.0253, +0.0516] *
- lineament_between_candidate_and_nearest_well: -0.0003 [-0.0108, +0.0014]

**ccs37 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0232 [-0.0670, +0.0166]
- lineament_between_candidate_and_nearest_well: +0.0054 [-0.0344, +0.0480]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
