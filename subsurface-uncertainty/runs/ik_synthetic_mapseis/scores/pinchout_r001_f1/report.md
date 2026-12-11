# Scores, fold 1

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.164 | 1.509 | 0.178 | 0.781 | 0.69 | 10/64 | 7.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.219 | 0.630 | 0.062 | 0.500 | 0.46 | 0/64 | 12.0 | constant = well success rate |
| nearest | 0.150 | 0.480 | 0.156 | 0.799 | 0.77 | 20/64 | 5.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 20/64 | 0.0 | truth |

Candidates 64, base rate 0.31, oracle payoff 12.0.

Voxel level (ik_mapseis): Brier 0.0444, ECE 0.0458, reservoir fraction 0.023.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 44 | 0.00 | 0.18 |
| 0.1-0.2 | 3 | 0.19 | 0.33 |
| 0.2-0.3 | 4 | 0.25 | 0.50 |
| 0.3-0.4 | 3 | 0.35 | 0.00 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 1 | 0.56 | 1.00 |
| 0.8-0.9 | 1 | 0.88 | 1.00 |
| 0.9-1.0 | 7 | 0.99 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0926 [-0.1412, +0.0233]
- fault_between_candidate_and_nearest_well: +0.0424 [-0.0046, +0.0962]
- imaging_damage: +0.0916 [+0.0013, +0.1344] *
- lineament_between_candidate_and_nearest_well: +0.0797 [-0.0309, +0.1821]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0061 [-0.0109, +0.0611]
- fault_between_candidate_and_nearest_well: +0.0666 [-0.0326, +0.0831]
- imaging_damage: +0.0024 [-0.0673, +0.0424]
- lineament_between_candidate_and_nearest_well: +0.0486 [+0.0098, +0.0764] *

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0865 [-0.1536, +0.0305]
- fault_between_candidate_and_nearest_well: -0.0242 [-0.0407, +0.0305]
- imaging_damage: +0.0892 [-0.0031, +0.1713]
- lineament_between_candidate_and_nearest_well: +0.0311 [-0.0679, +0.1157]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
