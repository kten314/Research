# Scores, fold 3

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.203 | 1.085 | 0.225 | 0.906 | 1.00 | 0/64 | 9.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.191 | 0.572 | 0.062 | 0.500 | 0.00 | 0/64 | 9.6 | constant = well success rate |
| nearest | 0.120 | 0.404 | 0.139 | 0.867 | 0.85 | 10/64 | 3.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 16/64 | 0.0 | truth |

Candidates 64, base rate 0.25, oracle payoff 9.6.

Voxel level (ik_mapseis): Brier 0.0324, ECE 0.0331, reservoir fraction 0.021.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 54 | 0.00 | 0.11 |
| 0.1-0.2 | 9 | 0.13 | 1.00 |
| 0.2-0.3 | 1 | 0.25 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0878 [-0.0569, +0.1795]
- fault_between_candidate_and_nearest_well: -0.1151 [-0.2956, +0.0000]
- imaging_damage: +0.0119 [-0.1766, +0.1561]
- lineament_between_candidate_and_nearest_well: -0.0253 [-0.2310, +0.0744]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0499 [-0.0126, +0.0943]
- fault_between_candidate_and_nearest_well: -0.0269 [-0.0934, +0.0001]
- imaging_damage: -0.0385 [-0.1737, +0.0002]
- lineament_between_candidate_and_nearest_well: -0.0361 [-0.1351, +0.0088]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0379 [-0.0443, +0.0949]
- fault_between_candidate_and_nearest_well: -0.0882 [-0.2163, +0.0001]
- imaging_damage: +0.0504 [-0.0096, +0.1794]
- lineament_between_candidate_and_nearest_well: +0.0108 [-0.0959, +0.0897]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
