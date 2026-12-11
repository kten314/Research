# Pooled scores: 4 runs, 1350 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_maprecal | 0.216 | 0.228 | 0.792 | 0.67 | 0.165 |
| prior | 0.215 | 0.138 | 0.484 | 0.32 | 0.190 |
| nearest | 0.210 | 0.129 | 0.604 | 0.28 | 0.155 |
| ik_mapblk (reference) | 0.234 | 0.270 | 0.845 | 0.89 | 0.146 |

**Paired vs ik_mapblk** (1350 candidates; negative = ik_maprecal better): Δ Brier -0.0178 [-0.0802, +0.0349], Δ regret/candidate +0.0184 [-0.0032, +0.0388].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_maprecal: CRPS 9.58, 80% coverage 0.62 (16 blocks)
- ik_mapblk: CRPS 10.72, 80% coverage 0.56 (16 blocks)
- Δ CRPS -1.14 [-2.87, +0.19] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_maprecal** (16 run-blocks):

- log_distance_to_nearest_well: +0.0906 [+0.0544, +0.1283] *
- lineament_between_candidate_and_nearest_well: -0.0062 [-0.0302, +0.0170]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0122 [-0.0418, +0.0106]
- lineament_between_candidate_and_nearest_well: -0.0031 [-0.0166, +0.0145]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0052 [-0.0346, +0.0181]
- lineament_between_candidate_and_nearest_well: -0.0024 [-0.0153, +0.0144]

**ik_maprecal minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0958 [+0.0449, +0.1570] *
- lineament_between_candidate_and_nearest_well: -0.0038 [-0.0372, +0.0285]

**ik_maprecal minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0377 [-0.0846, +0.0058]
- lineament_between_candidate_and_nearest_well: +0.0209 [+0.0020, +0.0355] *
