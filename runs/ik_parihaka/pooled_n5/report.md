# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_map | 0.147 | 0.129 | 0.749 | 0.60 | 0.101 |
| prior | 0.235 | 0.173 | 0.486 | 0.15 | 0.184 |
| nearest | 0.233 | 0.225 | 0.562 | 0.30 | 0.184 |

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_map** (16 run-blocks):

- log_distance_to_nearest_well: +0.0013 [-0.0390, +0.0351]
- lineament_between_candidate_and_nearest_well: -0.0223 [-0.0464, +0.0093]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0365 [-0.0953, +0.0299]
- lineament_between_candidate_and_nearest_well: -0.0204 [-0.0561, +0.0179]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0335 [-0.0914, +0.0306]
- lineament_between_candidate_and_nearest_well: -0.0210 [-0.0558, +0.0175]

**ik_map minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0348 [-0.0399, +0.0996]
- lineament_between_candidate_and_nearest_well: -0.0013 [-0.0422, +0.0413]
