# Pooled scores: 4 runs, 1350 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapblk | 0.212 | 0.220 | 0.847 | 0.57 | 0.121 |
| prior | 0.204 | 0.107 | 0.480 | 0.32 | 0.156 |
| nearest | 0.196 | 0.137 | 0.586 | 0.33 | 0.138 |

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapblk: CRPS 10.38, 80% coverage 0.31 (16 blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0938 [+0.0248, +0.1738] *
- lineament_between_candidate_and_nearest_well: -0.0216 [-0.0873, +0.0258]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0323 [-0.0810, +0.0131]
- lineament_between_candidate_and_nearest_well: -0.0302 [-0.0763, +0.0205]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0220 [-0.0675, +0.0245]
- lineament_between_candidate_and_nearest_well: -0.0291 [-0.0737, +0.0194]

**ik_mapblk minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.1159 [+0.0231, +0.2178] *
- lineament_between_candidate_and_nearest_well: +0.0075 [-0.0983, +0.0920]
