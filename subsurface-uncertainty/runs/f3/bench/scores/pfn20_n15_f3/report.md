# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.151 | 0.481 | 0.240 | 0.934 | 0.80 | 172/330 | 30.0 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (pfn20): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 33 | 0.16 | 0.00 |
| 0.2-0.3 | 55 | 0.26 | 0.00 |
| 0.3-0.4 | 68 | 0.35 | 0.00 |
| 0.4-0.5 | 51 | 0.45 | 0.12 |
| 0.5-0.6 | 83 | 0.55 | 0.71 |
| 0.6-0.7 | 39 | 0.64 | 0.79 |
| 0.7-0.8 | 1 | 0.70 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0329 [+0.0182, +0.0485] *
- lineament_between_candidate_and_nearest_well: -0.0130 [-0.0313, +0.0137]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**pfn20 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0784 [+0.0007, +0.1610] *
- lineament_between_candidate_and_nearest_well: -0.0211 [-0.0561, +0.0177]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
