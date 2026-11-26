# Pooled scores: 4 runs, 1350 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapblk | 0.135 | 0.150 | 0.912 | 0.88 | 0.097 |
| prior | 0.194 | 0.031 | 0.468 | 0.29 | 0.156 |
| nearest | 0.176 | 0.097 | 0.785 | 0.56 | 0.144 |

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapblk: CRPS 6.19, 80% coverage 0.56 (16 blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0761 [+0.0380, +0.1154] *
- lineament_between_candidate_and_nearest_well: +0.0044 [-0.0217, +0.0327]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0198 [-0.0540, +0.0139]
- lineament_between_candidate_and_nearest_well: +0.0096 [-0.0101, +0.0278]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0021 [-0.0331, +0.0329]
- lineament_between_candidate_and_nearest_well: +0.0063 [-0.0140, +0.0229]

**ik_mapblk minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0782 [+0.0145, +0.1370] *
- lineament_between_candidate_and_nearest_well: -0.0019 [-0.0285, +0.0232]
