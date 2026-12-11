# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.080 | 0.256 | 0.128 | 0.991 | 1.00 | 40/266 | 10.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_mapssl): Brier 0.0533, ECE 0.0561, reservoir fraction 0.035.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 209 | 0.00 | 0.00 |
| 0.1-0.2 | 8 | 0.13 | 1.00 |
| 0.2-0.3 | 2 | 0.25 | 1.00 |
| 0.3-0.4 | 7 | 0.36 | 1.00 |
| 0.4-0.5 | 17 | 0.44 | 1.00 |
| 0.5-0.6 | 22 | 0.54 | 1.00 |
| 0.6-0.7 | 1 | 0.62 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0047 [-0.1071, +0.0673]
- lineament_between_candidate_and_nearest_well: -0.0354 [-0.0814, +0.0000]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**ik_mapssl minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0184 [-0.0382, +0.1284]
- lineament_between_candidate_and_nearest_well: +0.0085 [-0.0061, +0.0241]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
