# Scores, fold 2

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.145 | 1.436 | 0.150 | 0.765 | 0.69 | 9/64 | 5.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.221 | 0.634 | 0.203 | 0.500 | 0.23 | 64/64 | 19.6 | constant = well success rate |
| nearest | 0.165 | 0.511 | 0.163 | 0.795 | 0.62 | 19/64 | 6.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 15/64 | 0.0 | truth |

Candidates 64, base rate 0.23, oracle payoff 9.0.

Voxel level (ik_mapseis): Brier 0.0233, ECE 0.0230, reservoir fraction 0.021.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 51 | 0.00 | 0.12 |
| 0.1-0.2 | 2 | 0.16 | 0.50 |
| 0.3-0.4 | 2 | 0.31 | 0.50 |
| 0.4-0.5 | 2 | 0.44 | 0.50 |
| 0.5-0.6 | 4 | 0.55 | 1.00 |
| 0.8-0.9 | 2 | 0.84 | 0.50 |
| 0.9-1.0 | 1 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0219 [-0.0552, +0.0337]
- fault_between_candidate_and_nearest_well: -0.0427 [-0.1274, +0.0631]
- imaging_damage: +0.0442 [-98.2040, +0.1092]
- lineament_between_candidate_and_nearest_well: +0.0348 [-0.0220, +0.0903]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0302 [-0.0100, +0.0734]
- fault_between_candidate_and_nearest_well: -0.0262 [-0.0628, +0.0514]
- imaging_damage: +0.0646 [-14.8764, +0.5330]
- lineament_between_candidate_and_nearest_well: -0.0136 [-0.1078, +0.0769]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0522 [-0.0778, -0.0298] *
- fault_between_candidate_and_nearest_well: -0.0165 [-0.0648, +0.0652]
- imaging_damage: -0.0203 [-83.3276, -0.0133] *
- lineament_between_candidate_and_nearest_well: +0.0484 [-0.0173, +0.1276]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
