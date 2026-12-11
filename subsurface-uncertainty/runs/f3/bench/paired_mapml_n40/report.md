# Pooled scores: 4 runs, 1350 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapml | 0.115 | 0.116 | 0.890 | 0.81 | 0.068 |
| prior | 0.204 | 0.107 | 0.480 | 0.32 | 0.156 |
| nearest | 0.196 | 0.137 | 0.586 | 0.33 | 0.138 |
| ik_mapblk (reference) | 0.212 | 0.220 | 0.847 | 0.57 | 0.121 |

**Paired vs ik_mapblk** (1350 candidates; negative = ik_mapml better): Δ Brier -0.0960 [-0.2051, -0.0029], Δ regret/candidate -0.0530 [-0.1099, -0.0003].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapml: CRPS 10.06, 80% coverage 0.12 (16 blocks)
- ik_mapblk: CRPS 10.38, 80% coverage 0.31 (16 blocks)
- Δ CRPS -0.32 [-5.14, +3.95] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapml** (16 run-blocks):

- log_distance_to_nearest_well: -0.0039 [-0.0391, +0.0427]
- lineament_between_candidate_and_nearest_well: +0.0140 [-0.0017, +0.0363]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0323 [-0.0810, +0.0131]
- lineament_between_candidate_and_nearest_well: -0.0302 [-0.0763, +0.0205]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0220 [-0.0675, +0.0245]
- lineament_between_candidate_and_nearest_well: -0.0291 [-0.0737, +0.0194]

**ik_mapml minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0182 [-0.0240, +0.0714]
- lineament_between_candidate_and_nearest_well: +0.0431 [-0.0053, +0.0861]

**ik_mapml minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0977 [-0.1688, -0.0285] *
- lineament_between_candidate_and_nearest_well: +0.0356 [-0.0147, +0.1030]
