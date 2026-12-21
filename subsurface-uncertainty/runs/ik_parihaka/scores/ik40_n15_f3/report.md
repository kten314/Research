# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.184 | 1.213 | 0.175 | 0.785 | 0.58 | 19/302 | 41.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik40): Brier 0.0423, ECE 0.0430, reservoir fraction 0.036.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 202 | 0.01 | 0.12 |
| 0.1-0.2 | 47 | 0.15 | 0.49 |
| 0.2-0.3 | 21 | 0.25 | 0.52 |
| 0.3-0.4 | 13 | 0.35 | 0.62 |
| 0.4-0.5 | 5 | 0.44 | 0.80 |
| 0.5-0.6 | 10 | 0.53 | 0.70 |
| 0.6-0.7 | 4 | 0.66 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0498 [-0.0002, +0.1921]
- lineament_between_candidate_and_nearest_well: -0.0160 [-0.0896, +0.0433]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**ik40 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0302 [-0.0021, +0.1117]
- lineament_between_candidate_and_nearest_well: +0.0152 [-0.0215, +0.0293]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
