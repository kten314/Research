# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_map | 0.096 | 0.069 | 0.930 | 0.79 | 0.069 |
| prior | 0.192 | 0.088 | 0.515 | 0.15 | 0.147 |
| nearest | 0.189 | 0.084 | 0.592 | 0.30 | 0.147 |

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_map** (16 run-blocks):

- log_distance_to_nearest_well: +0.0120 [-0.0219, +0.0396]
- lineament_between_candidate_and_nearest_well: -0.0196 [-0.0413, +0.0055]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0021 [-0.0564, +0.0324]
- lineament_between_candidate_and_nearest_well: -0.0471 [-0.0895, -0.0023] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0502, +0.0358]
- lineament_between_candidate_and_nearest_well: -0.0476 [-0.0903, -0.0029] *

**ik_map minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0101 [-0.0084, +0.0337]
- lineament_between_candidate_and_nearest_well: +0.0280 [-0.0006, +0.0651]
