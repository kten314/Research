# Pooled scores: 12 runs, 768 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_map | 0.203 | 0.180 | 0.678 | 0.52 | 0.133 |
| prior | 0.227 | 0.135 | 0.458 | 0.27 | 0.179 |
| nearest | 0.187 | 0.112 | 0.643 | 0.59 | 0.122 |

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_map** (48 run-blocks):

- log_distance_to_nearest_well: +0.0127 [-0.0226, +0.0416]
- fault_between_candidate_and_nearest_well: +0.0120 [-0.0437, +0.0685]
- lineament_between_candidate_and_nearest_well: +0.0299 [-0.0133, +0.0733]
- imaging_damage: -0.0640 [-0.1373, +0.0066]

**prior** (48 run-blocks):

- log_distance_to_nearest_well: +0.0101 [-0.0129, +0.0337]
- fault_between_candidate_and_nearest_well: +0.0369 [-0.0044, +0.0845]
- lineament_between_candidate_and_nearest_well: +0.0338 [+0.0006, +0.0656] *
- imaging_damage: -0.0702 [-0.1334, -0.0129] *

**nearest** (48 run-blocks):

- log_distance_to_nearest_well: +0.0301 [+0.0066, +0.0536] *
- fault_between_candidate_and_nearest_well: +0.0335 [-0.0078, +0.0765]
- lineament_between_candidate_and_nearest_well: +0.0216 [-0.0157, +0.0577]
- imaging_damage: -0.0610 [-0.1288, -0.0020] *

**ik_map minus nearest** (48 run-blocks):

- log_distance_to_nearest_well: -0.0174 [-0.0390, +0.0025]
- fault_between_candidate_and_nearest_well: -0.0215 [-0.0549, +0.0090]
- lineament_between_candidate_and_nearest_well: +0.0083 [-0.0161, +0.0363]
- imaging_damage: -0.0031 [-0.0360, +0.0268]
