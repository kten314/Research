# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.182 | 1.206 | 0.171 | 0.783 | 0.62 | 19/302 | 41.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik39): Brier 0.0451, ECE 0.0457, reservoir fraction 0.036.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 201 | 0.01 | 0.12 |
| 0.1-0.2 | 44 | 0.15 | 0.48 |
| 0.2-0.3 | 20 | 0.25 | 0.55 |
| 0.3-0.4 | 18 | 0.34 | 0.61 |
| 0.4-0.5 | 4 | 0.44 | 1.00 |
| 0.5-0.6 | 10 | 0.52 | 0.60 |
| 0.6-0.7 | 5 | 0.65 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0495 [-0.0002, +0.1904]
- lineament_between_candidate_and_nearest_well: -0.0176 [-0.0906, +0.0423]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**ik39 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0299 [-0.0021, +0.1100]
- lineament_between_candidate_and_nearest_well: +0.0135 [-0.0226, +0.0272]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
