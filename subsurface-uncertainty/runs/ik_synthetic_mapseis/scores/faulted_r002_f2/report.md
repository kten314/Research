# Scores, fold 2

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.183 | 1.891 | 0.195 | 0.706 | 0.54 | 0/64 | 8.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.172 | 0.528 | 0.031 | 0.500 | 0.31 | 0/64 | 8.4 | constant = well success rate |
| nearest | 0.159 | 0.487 | 0.078 | 0.712 | 0.38 | 21/64 | 8.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 14/64 | 0.0 | truth |

Candidates 64, base rate 0.22, oracle payoff 8.4.

Voxel level (ik_mapseis): Brier 0.0361, ECE 0.0366, reservoir fraction 0.023.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 59 | 0.00 | 0.17 |
| 0.1-0.2 | 2 | 0.16 | 0.50 |
| 0.3-0.4 | 3 | 0.35 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0174 [-0.1039, +0.1124]
- fault_between_candidate_and_nearest_well: -0.0156 [-0.2115, +0.2131]
- imaging_damage: -0.0746 [-1.0825, +0.2977]
- lineament_between_candidate_and_nearest_well: -0.0350 [-0.1764, +0.0281]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0012 [-0.0510, +0.0456]
- fault_between_candidate_and_nearest_well: -0.0434 [-0.1553, +0.0163]
- imaging_damage: -0.0455 [-0.5554, +0.0685]
- lineament_between_candidate_and_nearest_well: +0.0291 [+0.0157, +0.0609] *

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0162 [-0.0587, +0.0983]
- fault_between_candidate_and_nearest_well: +0.0278 [-0.0563, +0.1968]
- imaging_damage: -0.0291 [-0.5271, +0.2291]
- lineament_between_candidate_and_nearest_well: -0.0641 [-0.2136, -0.0099] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
