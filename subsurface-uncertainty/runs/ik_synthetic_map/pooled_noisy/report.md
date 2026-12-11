# Pooled scores: 12 runs, 768 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_map | 0.186 | 0.158 | 0.730 | 0.58 | 0.126 |
| prior | 0.219 | 0.125 | 0.443 | 0.27 | 0.179 |
| nearest | 0.171 | 0.059 | 0.709 | 0.60 | 0.120 |

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_map** (48 run-blocks):

- log_distance_to_nearest_well: -0.0092 [-0.0441, +0.0213]
- fault_between_candidate_and_nearest_well: -0.0202 [-0.0500, +0.0083]
- lineament_between_candidate_and_nearest_well: +0.0386 [+0.0070, +0.0730] *
- imaging_damage: -0.0418 [-0.1060, +0.0162]

**prior** (48 run-blocks):

- log_distance_to_nearest_well: -0.0022 [-0.0267, +0.0241]
- fault_between_candidate_and_nearest_well: +0.0075 [-0.0158, +0.0333]
- lineament_between_candidate_and_nearest_well: +0.0292 [+0.0094, +0.0494] *
- imaging_damage: -0.0589 [-0.1150, -0.0113] *

**nearest** (48 run-blocks):

- log_distance_to_nearest_well: +0.0162 [-0.0065, +0.0364]
- fault_between_candidate_and_nearest_well: +0.0009 [-0.0288, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0217 [-0.0015, +0.0434]
- imaging_damage: -0.0320 [-0.0735, +0.0041]

**ik_map minus nearest** (48 run-blocks):

- log_distance_to_nearest_well: -0.0254 [-0.0518, -0.0068] *
- fault_between_candidate_and_nearest_well: -0.0212 [-0.0495, +0.0035]
- lineament_between_candidate_and_nearest_well: +0.0168 [-0.0074, +0.0456]
- imaging_damage: -0.0098 [-0.0437, +0.0210]
