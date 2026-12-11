# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf | 0.157 | 0.460 | 0.124 | 0.869 | 0.65 | 21/302 | 41.6 | unetcwf: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (unetcwf): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (unetcwf):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 111 | 0.05 | 0.02 |
| 0.1-0.2 | 85 | 0.14 | 0.20 |
| 0.2-0.3 | 53 | 0.25 | 0.47 |
| 0.3-0.4 | 32 | 0.34 | 0.69 |
| 0.4-0.5 | 12 | 0.44 | 0.67 |
| 0.5-0.6 | 8 | 0.51 | 0.88 |
| 0.6-0.7 | 1 | 0.63 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0254 [-0.0973, +0.0551]
- lineament_between_candidate_and_nearest_well: +0.0035 [-0.0196, +0.0745]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0382 [-0.2021, +0.1160]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0357, +0.1509]

**unetcwf minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0128 [-0.0609, +0.1048]
- lineament_between_candidate_and_nearest_well: -0.0123 [-0.0742, +0.0161]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
