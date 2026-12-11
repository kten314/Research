# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.091 | 0.327 | 0.060 | 0.927 | 0.95 | 98/330 | 22.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapmlv): Brier 0.0652, ECE 0.0553, reservoir fraction 0.101.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 114 | 0.05 | 0.01 |
| 0.1-0.2 | 93 | 0.14 | 0.15 |
| 0.2-0.3 | 14 | 0.25 | 0.21 |
| 0.3-0.4 | 11 | 0.35 | 0.36 |
| 0.4-0.5 | 10 | 0.44 | 0.30 |
| 0.5-0.6 | 17 | 0.54 | 0.29 |
| 0.6-0.7 | 16 | 0.65 | 0.94 |
| 0.7-0.8 | 8 | 0.75 | 1.00 |
| 0.8-0.9 | 8 | 0.84 | 0.62 |
| 0.9-1.0 | 39 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0364 [-0.0707, +0.0596]
- lineament_between_candidate_and_nearest_well: +0.0226 [-0.0148, +0.0634]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**ik_mapmlv minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1264 [+0.0067, +0.1986] *
- lineament_between_candidate_and_nearest_well: +0.0368 [-0.0268, +0.1065]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
