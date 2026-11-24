# Pooled scores: 12 runs, 768 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_map | 0.122 | 0.120 | 0.857 | 0.79 | 0.085 |
| prior | 0.208 | 0.124 | 0.543 | 0.25 | 0.203 |
| nearest | 0.143 | 0.134 | 0.807 | 0.75 | 0.087 |

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_map** (48 run-blocks):

- log_distance_to_nearest_well: -0.0160 [-0.0427, +0.0099]
- fault_between_candidate_and_nearest_well: +0.0536 [+0.0146, +0.0865] *
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0233, +0.0435]
- imaging_damage: +0.0552 [+0.0075, +0.1004] *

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

**ik_map minus nearest** (48 run-blocks):

- log_distance_to_nearest_well: -0.0320 [-0.0597, -0.0053] *
- fault_between_candidate_and_nearest_well: -0.0009 [-0.0350, +0.0319]
- lineament_between_candidate_and_nearest_well: +0.0011 [-0.0285, +0.0356]
- imaging_damage: +0.0385 [-0.0118, +0.0860]
