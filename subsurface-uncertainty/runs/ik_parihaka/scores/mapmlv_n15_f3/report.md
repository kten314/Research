# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.245 | 2.188 | 0.221 | 0.499 | 0.20 | 3/302 | 47.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_mapmlv): Brier 0.0400, ECE 0.0426, reservoir fraction 0.036.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 229 | 0.02 | 0.26 |
| 0.1-0.2 | 61 | 0.15 | 0.31 |
| 0.2-0.3 | 3 | 0.25 | 0.33 |
| 0.3-0.4 | 6 | 0.33 | 0.00 |
| 0.4-0.5 | 1 | 0.44 | 1.00 |
| 0.5-0.6 | 1 | 0.56 | 1.00 |
| 0.6-0.7 | 1 | 0.62 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0269, +0.0935]
- lineament_between_candidate_and_nearest_well: -0.0565 [-0.1713, +0.0802]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**ik_mapmlv minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0013 [-0.0197, +0.0217]
- lineament_between_candidate_and_nearest_well: -0.0254 [-0.0766, +0.0444]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
