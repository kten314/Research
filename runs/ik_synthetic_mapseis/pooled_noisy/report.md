# Pooled scores: 12 runs, 768 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapseis | 0.148 | 0.130 | 0.822 | 0.75 | 0.097 |
| prior | 0.219 | 0.125 | 0.443 | 0.27 | 0.179 |
| nearest | 0.171 | 0.059 | 0.709 | 0.60 | 0.120 |

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapseis** (48 run-blocks):

- log_distance_to_nearest_well: +0.0069 [-0.0298, +0.0384]
- fault_between_candidate_and_nearest_well: -0.0271 [-0.0582, +0.0023]
- lineament_between_candidate_and_nearest_well: +0.0150 [-0.0110, +0.0427]
- imaging_damage: -0.0144 [-0.0583, +0.0274]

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

**ik_mapseis minus nearest** (48 run-blocks):

- log_distance_to_nearest_well: -0.0093 [-0.0435, +0.0215]
- fault_between_candidate_and_nearest_well: -0.0280 [-0.0609, +0.0009]
- lineament_between_candidate_and_nearest_well: -0.0068 [-0.0315, +0.0269]
- imaging_damage: +0.0176 [-0.0359, +0.0701]
