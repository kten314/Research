# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapblk | 0.090 | 0.085 | 0.942 | 0.84 | 0.062 |
| prior | 0.192 | 0.088 | 0.515 | 0.15 | 0.147 |
| nearest | 0.189 | 0.084 | 0.592 | 0.30 | 0.147 |

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapblk: CRPS 3.67, 80% coverage 0.44 (16 blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0119 [-0.0187, +0.0381]
- lineament_between_candidate_and_nearest_well: -0.0180 [-0.0388, +0.0077]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0021 [-0.0564, +0.0324]
- lineament_between_candidate_and_nearest_well: -0.0471 [-0.0895, -0.0023] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0502, +0.0358]
- lineament_between_candidate_and_nearest_well: -0.0476 [-0.0903, -0.0029] *

**ik_mapblk minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0101 [-0.0074, +0.0372]
- lineament_between_candidate_and_nearest_well: +0.0296 [-0.0013, +0.0679]
