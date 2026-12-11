# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_map | 0.105 | 0.073 | 0.921 | 0.77 | 0.073 |
| prior | 0.185 | 0.001 | 0.480 | 0.31 | 0.147 |
| nearest | 0.165 | 0.100 | 0.818 | 0.73 | 0.137 |

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_map** (16 run-blocks):

- log_distance_to_nearest_well: +0.0262 [+0.0044, +0.0539] *
- lineament_between_candidate_and_nearest_well: -0.0280 [-0.0549, -0.0063] *

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0033 [-0.0226, +0.0176]
- lineament_between_candidate_and_nearest_well: -0.0459 [-0.0752, -0.0163] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0160 [-0.0008, +0.0402]
- lineament_between_candidate_and_nearest_well: -0.0403 [-0.0697, -0.0137] *

**ik_map minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0102 [-0.0030, +0.0221]
- lineament_between_candidate_and_nearest_well: +0.0124 [+0.0023, +0.0241] *
