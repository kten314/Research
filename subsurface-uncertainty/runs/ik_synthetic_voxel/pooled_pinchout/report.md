# Pooled scores: 12 runs, 768 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_pfield | 0.148 | 0.053 | 0.805 | 0.60 | 0.117 |
| prior | 0.208 | 0.124 | 0.543 | 0.25 | 0.203 |
| nearest | 0.143 | 0.134 | 0.807 | 0.75 | 0.087 |

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_pfield** (48 run-blocks):

- log_distance_to_nearest_well: +0.0177 [-0.0069, +0.0413]
- fault_between_candidate_and_nearest_well: +0.0575 [+0.0227, +0.0907] *
- lineament_between_candidate_and_nearest_well: +0.0095 [-0.0110, +0.0297]
- imaging_damage: +0.0535 [+0.0148, +0.0928] *

**prior** (48 run-blocks):

- log_distance_to_nearest_well: +0.0039 [-0.0123, +0.0209]
- fault_between_candidate_and_nearest_well: +0.0246 [-0.0037, +0.0490]
- lineament_between_candidate_and_nearest_well: -0.0005 [-0.0182, +0.0153]
- imaging_damage: +0.0315 [+0.0052, +0.0631] *

**nearest** (48 run-blocks):

- log_distance_to_nearest_well: +0.0159 [+0.0005, +0.0292] *
- fault_between_candidate_and_nearest_well: +0.0545 [+0.0329, +0.0749] *
- lineament_between_candidate_and_nearest_well: +0.0069 [-0.0114, +0.0239]
- imaging_damage: +0.0167 [-0.0096, +0.0480]

**ik_pfield minus nearest** (48 run-blocks):

- log_distance_to_nearest_well: +0.0017 [-0.0217, +0.0276]
- fault_between_candidate_and_nearest_well: +0.0030 [-0.0330, +0.0388]
- lineament_between_candidate_and_nearest_well: +0.0027 [-0.0126, +0.0188]
- imaging_damage: +0.0368 [+0.0058, +0.0673] *
