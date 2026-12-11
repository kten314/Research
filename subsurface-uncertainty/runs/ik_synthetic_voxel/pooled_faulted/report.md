# Pooled scores: 12 runs, 768 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_pfield | 0.200 | 0.120 | 0.673 | 0.44 | 0.161 |
| prior | 0.227 | 0.135 | 0.458 | 0.27 | 0.179 |
| nearest | 0.187 | 0.112 | 0.643 | 0.59 | 0.122 |

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_pfield** (48 run-blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0082, +0.0480]
- fault_between_candidate_and_nearest_well: +0.0286 [-0.0087, +0.0683]
- lineament_between_candidate_and_nearest_well: +0.0286 [-0.0048, +0.0612]
- imaging_damage: -0.0609 [-0.1138, -0.0053] *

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

**ik_pfield minus nearest** (48 run-blocks):

- log_distance_to_nearest_well: -0.0090 [-0.0281, +0.0090]
- fault_between_candidate_and_nearest_well: -0.0049 [-0.0360, +0.0216]
- lineament_between_candidate_and_nearest_well: +0.0070 [-0.0136, +0.0315]
- imaging_damage: +0.0001 [-0.0346, +0.0316]
