# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19a | 0.211 | 0.638 | 0.166 | 0.703 | 0.45 | 2/302 | 48.0 | np19a: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (np19a): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (np19a):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 161 | 0.06 | 0.16 |
| 0.1-0.2 | 111 | 0.14 | 0.41 |
| 0.2-0.3 | 23 | 0.23 | 0.39 |
| 0.3-0.4 | 5 | 0.35 | 0.20 |
| 0.4-0.5 | 2 | 0.46 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19a** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0287 [-0.0248, +0.1148]
- lineament_between_candidate_and_nearest_well: -0.0330 [-0.1185, +0.0596]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**np19a minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0091 [-0.0079, +0.0386]
- lineament_between_candidate_and_nearest_well: -0.0018 [-0.0191, +0.0119]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
