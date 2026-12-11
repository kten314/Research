# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseisblk | 0.159 | 0.898 | 0.165 | 0.859 | 0.78 | 116/338 | 32.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_mapseisblk): Brier 0.0415, ECE 0.0475, reservoir fraction 0.037.

Reliability (ik_mapseisblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 134 | 0.00 | 0.04 |
| 0.1-0.2 | 44 | 0.16 | 0.20 |
| 0.2-0.3 | 14 | 0.25 | 0.14 |
| 0.3-0.4 | 30 | 0.35 | 0.03 |
| 0.4-0.5 | 13 | 0.44 | 0.08 |
| 0.5-0.6 | 10 | 0.51 | 0.50 |
| 0.6-0.7 | 10 | 0.67 | 0.10 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 5 | 0.82 | 0.00 |
| 0.9-1.0 | 77 | 0.99 | 0.69 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseisblk** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0742 [-0.0047, +0.1659]
- lineament_between_candidate_and_nearest_well: +0.0101 [-0.0489, +0.0683]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**ik_mapseisblk minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0884 [-0.0007, +0.1809]
- lineament_between_candidate_and_nearest_well: -0.0052 [-0.0422, +0.0329]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
