# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.194 | 0.597 | 0.106 | 0.650 | 0.52 | 14/302 | 45.8 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (np19apu): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 104 | 0.07 | 0.16 |
| 0.1-0.2 | 113 | 0.15 | 0.27 |
| 0.2-0.3 | 45 | 0.24 | 0.24 |
| 0.3-0.4 | 26 | 0.35 | 0.58 |
| 0.4-0.5 | 11 | 0.44 | 0.64 |
| 0.5-0.6 | 3 | 0.55 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0069 [-0.0322, +0.0674]
- lineament_between_candidate_and_nearest_well: -0.0639 [-0.1254, -0.0065] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**np19apu minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0091 [-0.0252, +0.0107]
- lineament_between_candidate_and_nearest_well: -0.0222 [-0.0443, -0.0078] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
