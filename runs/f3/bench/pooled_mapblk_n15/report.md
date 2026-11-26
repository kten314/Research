# Pooled scores: 4 runs, 1350 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapblk | 0.234 | 0.270 | 0.845 | 0.89 | 0.146 |
| prior | 0.215 | 0.138 | 0.484 | 0.32 | 0.190 |
| nearest | 0.210 | 0.129 | 0.604 | 0.28 | 0.155 |

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapblk: CRPS 10.72, 80% coverage 0.56 (16 blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.1283 [+0.0625, +0.2052] *
- lineament_between_candidate_and_nearest_well: -0.0270 [-0.0589, +0.0075]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0122 [-0.0418, +0.0106]
- lineament_between_candidate_and_nearest_well: -0.0031 [-0.0166, +0.0145]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0052 [-0.0346, +0.0181]
- lineament_between_candidate_and_nearest_well: -0.0024 [-0.0153, +0.0144]

**ik_mapblk minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.1335 [+0.0491, +0.2307] *
- lineament_between_candidate_and_nearest_well: -0.0246 [-0.0625, +0.0177]
