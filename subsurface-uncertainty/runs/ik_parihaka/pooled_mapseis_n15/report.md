# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapseis | 0.136 | 0.120 | 0.844 | 0.73 | 0.093 |
| prior | 0.192 | 0.088 | 0.515 | 0.15 | 0.147 |
| nearest | 0.189 | 0.084 | 0.592 | 0.30 | 0.147 |

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapseis** (16 run-blocks):

- log_distance_to_nearest_well: +0.0122 [-0.0340, +0.0438]
- lineament_between_candidate_and_nearest_well: -0.0468 [-0.0942, -0.0011] *

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0021 [-0.0564, +0.0324]
- lineament_between_candidate_and_nearest_well: -0.0471 [-0.0895, -0.0023] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0502, +0.0358]
- lineament_between_candidate_and_nearest_well: -0.0476 [-0.0903, -0.0029] *

**ik_mapseis minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0104 [-0.0071, +0.0289]
- lineament_between_candidate_and_nearest_well: +0.0008 [-0.0204, +0.0254]
