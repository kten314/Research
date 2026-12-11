# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapgeo | 0.086 | 0.226 | 0.118 | 0.978 | 0.91 | 42/266 | 14.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_mapgeo): Brier 0.0512, ECE 0.0536, reservoir fraction 0.035.

Reliability (ik_mapgeo):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 203 | 0.00 | 0.00 |
| 0.1-0.2 | 9 | 0.17 | 1.00 |
| 0.2-0.3 | 2 | 0.25 | 1.00 |
| 0.3-0.4 | 10 | 0.34 | 1.00 |
| 0.4-0.5 | 14 | 0.44 | 1.00 |
| 0.5-0.6 | 28 | 0.54 | 0.82 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapgeo** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0087 [-0.1238, +0.0635]
- lineament_between_candidate_and_nearest_well: -0.0351 [-0.0818, +0.0000]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**ik_mapgeo minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0144 [-0.0421, +0.1138]
- lineament_between_candidate_and_nearest_well: +0.0088 [-0.0051, +0.0237]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
