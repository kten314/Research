# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.236 | 0.773 | 0.168 | 0.421 | 0.17 | 1/302 | 49.6 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (np19ap): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 153 | 0.06 | 0.29 |
| 0.1-0.2 | 104 | 0.14 | 0.26 |
| 0.2-0.3 | 32 | 0.24 | 0.25 |
| 0.3-0.4 | 12 | 0.33 | 0.17 |
| 0.5-0.6 | 1 | 0.55 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0213 [-0.0321, +0.0800]
- lineament_between_candidate_and_nearest_well: -0.0496 [-0.1413, +0.0644]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**np19ap minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0017 [-0.0152, +0.0091]
- lineament_between_candidate_and_nearest_well: -0.0184 [-0.0466, +0.0167]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
