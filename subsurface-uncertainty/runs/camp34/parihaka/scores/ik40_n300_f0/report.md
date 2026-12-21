# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.030 | 0.302 | 0.049 | 0.985 | 0.91 | 69/266 | 4.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.285 | 0.764 | 0.339 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.260 | 0.714 | 0.318 | 0.793 | 0.55 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik40): Brier 0.0416, ECE 0.0405, reservoir fraction 0.035.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 180 | 0.00 | 0.00 |
| 0.1-0.2 | 10 | 0.16 | 0.00 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.3-0.4 | 5 | 0.35 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.5-0.6 | 3 | 0.50 | 0.00 |
| 0.6-0.7 | 1 | 0.69 | 0.00 |
| 0.8-0.9 | 7 | 0.85 | 1.00 |
| 0.9-1.0 | 56 | 0.99 | 0.91 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0039 [-0.0266, +0.0101]
- lineament_between_candidate_and_nearest_well: -0.0014 [-0.0067, +0.0071]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0175 [-0.0026, +0.0284]
- lineament_between_candidate_and_nearest_well: -0.0022 [-0.0067, +0.0040]

**ik40 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0214 [-0.0374, +0.0017]
- lineament_between_candidate_and_nearest_well: +0.0008 [-0.0080, +0.0130]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
