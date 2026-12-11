# Scores, fold 0

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.172 | 0.609 | 0.229 | 0.917 | 0.69 | 4/64 | 11.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.250 | 0.693 | 0.250 | 0.500 | 1.00 | 64/64 | 19.2 | constant = well success rate |
| nearest | 0.145 | 0.472 | 0.292 | 0.954 | 0.77 | 37/64 | 8.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 16/64 | 0.0 | truth |

Candidates 64, base rate 0.25, oracle payoff 9.6.

Voxel level (ik_mapseis): Brier 0.0156, ECE 0.0164, reservoir fraction 0.020.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 44 | 0.00 | 0.00 |
| 0.1-0.2 | 7 | 0.19 | 1.00 |
| 0.2-0.3 | 2 | 0.25 | 1.00 |
| 0.3-0.4 | 7 | 0.31 | 1.00 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |
| 0.9-1.0 | 1 | 1.00 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0449 [-0.1239, +0.1036]
- fault_between_candidate_and_nearest_well: +0.1539 [+0.0000, +0.1709]
- imaging_damage: -0.0354 [-0.1235, +0.0737]
- lineament_between_candidate_and_nearest_well: -0.0373 [-0.0705, +0.0202]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0208 [-0.0003, +0.0601]
- fault_between_candidate_and_nearest_well: +0.0589 [-0.0416, +0.1702]
- imaging_damage: -0.0220 [-0.0254, -0.0004] *
- lineament_between_candidate_and_nearest_well: +0.0251 [-0.0032, +0.0323]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0657 [-0.1786, +0.0995]
- fault_between_candidate_and_nearest_well: +0.0950 [-0.0064, +0.1454]
- imaging_damage: -0.0134 [-0.1064, +0.0752]
- lineament_between_candidate_and_nearest_well: -0.0624 [-0.1001, +0.0226]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
