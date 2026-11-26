# Pooled scores: 4 runs, 1350 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapgeo | 0.204 | 0.258 | 0.862 | 0.83 | 0.156 |
| prior | 0.215 | 0.138 | 0.484 | 0.32 | 0.190 |
| nearest | 0.210 | 0.129 | 0.604 | 0.28 | 0.155 |
| ik_mapblk (reference) | 0.234 | 0.270 | 0.845 | 0.89 | 0.146 |

**Paired vs ik_mapblk** (1350 candidates; negative = ik_mapgeo better): Δ Brier -0.0297 [-0.0993, +0.0227], Δ regret/candidate +0.0102 [-0.0126, +0.0463].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapgeo: CRPS 9.70, 80% coverage 0.62 (16 blocks)
- ik_mapblk: CRPS 10.72, 80% coverage 0.56 (16 blocks)
- Δ CRPS -1.02 [-2.44, +0.11] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapgeo** (16 run-blocks):

- log_distance_to_nearest_well: +0.0870 [+0.0495, +0.1317] *
- lineament_between_candidate_and_nearest_well: -0.0117 [-0.0399, +0.0153]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0122 [-0.0418, +0.0106]
- lineament_between_candidate_and_nearest_well: -0.0031 [-0.0166, +0.0145]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0052 [-0.0346, +0.0181]
- lineament_between_candidate_and_nearest_well: -0.0024 [-0.0153, +0.0144]

**ik_mapgeo minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0921 [+0.0466, +0.1473] *
- lineament_between_candidate_and_nearest_well: -0.0093 [-0.0398, +0.0222]

**ik_mapgeo minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0413 [-0.1033, +0.0080]
- lineament_between_candidate_and_nearest_well: +0.0154 [+0.0012, +0.0335] *
