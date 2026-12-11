# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf | 0.145 | 0.430 | 0.115 | 0.881 | 0.78 | 35/302 | 35.2 | unetcwf: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (unetcwf): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (unetcwf):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 133 | 0.04 | 0.02 |
| 0.1-0.2 | 61 | 0.14 | 0.23 |
| 0.2-0.3 | 48 | 0.26 | 0.38 |
| 0.3-0.4 | 25 | 0.36 | 0.76 |
| 0.4-0.5 | 20 | 0.46 | 0.85 |
| 0.5-0.6 | 8 | 0.55 | 0.88 |
| 0.6-0.7 | 7 | 0.62 | 0.57 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0276 [-0.0085, +0.1081]
- lineament_between_candidate_and_nearest_well: -0.0203 [-0.0712, +0.0284]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**unetcwf minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0080 [-0.0113, +0.0393]
- lineament_between_candidate_and_nearest_well: +0.0109 [-0.0193, +0.0306]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
