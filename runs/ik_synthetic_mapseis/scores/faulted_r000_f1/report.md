# Scores, fold 1

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.024 | 0.263 | 0.058 | 0.971 | 1.00 | 18/64 | 0.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.209 | 0.609 | 0.016 | 0.500 | 1.00 | 0/64 | 11.4 | constant = well success rate |
| nearest | 0.161 | 0.494 | 0.165 | 0.794 | 0.54 | 32/64 | 6.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 19/64 | 0.0 | truth |

Candidates 64, base rate 0.30, oracle payoff 11.4.

Voxel level (ik_mapseis): Brier 0.0443, ECE 0.0479, reservoir fraction 0.023.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 42 | 0.00 | 0.02 |
| 0.1-0.2 | 4 | 0.16 | 0.00 |
| 0.6-0.7 | 1 | 0.62 | 1.00 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 4 | 0.81 | 1.00 |
| 0.9-1.0 | 11 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0045 [-0.0206, +0.0143]
- fault_between_candidate_and_nearest_well: +0.0111 [+0.0010, +0.0429] *
- imaging_damage: -0.0070 [-0.0167, +0.0108]
- lineament_between_candidate_and_nearest_well: +0.0180 [-0.0053, +0.0449]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0216 [-0.0943, +0.0486]
- fault_between_candidate_and_nearest_well: +0.0284 [-0.0364, +0.1410]
- imaging_damage: -0.0620 [-0.0872, +0.0692]
- lineament_between_candidate_and_nearest_well: +0.0680 [+0.0152, +0.0966] *

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0171 [-0.0340, +0.0876]
- fault_between_candidate_and_nearest_well: -0.0172 [-0.0982, +0.0400]
- imaging_damage: +0.0550 [-0.0585, +0.0801]
- lineament_between_candidate_and_nearest_well: -0.0500 [-0.0745, -0.0079] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
