# Pooled scores: 4 runs, 1350 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_maprecal | 0.180 | 0.148 | 0.818 | 0.65 | 0.133 |
| prior | 0.204 | 0.107 | 0.480 | 0.32 | 0.156 |
| nearest | 0.196 | 0.137 | 0.586 | 0.33 | 0.138 |
| ik_mapblk (reference) | 0.212 | 0.220 | 0.847 | 0.57 | 0.121 |

**Paired vs ik_mapblk** (1350 candidates; negative = ik_maprecal better): Δ Brier -0.0316 [-0.1009, +0.0276], Δ regret/candidate +0.0120 [-0.0316, +0.0528].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_maprecal: CRPS 9.09, 80% coverage 0.44 (16 blocks)
- ik_mapblk: CRPS 10.38, 80% coverage 0.31 (16 blocks)
- Δ CRPS -1.29 [-3.59, +0.86] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_maprecal** (16 run-blocks):

- log_distance_to_nearest_well: +0.0485 [+0.0033, +0.1110] *
- lineament_between_candidate_and_nearest_well: -0.0167 [-0.0392, +0.0044]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0323 [-0.0810, +0.0131]
- lineament_between_candidate_and_nearest_well: -0.0302 [-0.0763, +0.0205]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0220 [-0.0675, +0.0245]
- lineament_between_candidate_and_nearest_well: -0.0291 [-0.0737, +0.0194]

**ik_maprecal minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0705 [+0.0100, +0.1357] *
- lineament_between_candidate_and_nearest_well: +0.0124 [-0.0538, +0.0614]

**ik_maprecal minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0453 [-0.1052, +0.0062]
- lineament_between_candidate_and_nearest_well: +0.0049 [-0.0332, +0.0507]
