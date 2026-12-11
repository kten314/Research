# Pooled scores: 4 runs, 1350 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapml | 0.125 | 0.130 | 0.894 | 0.79 | 0.077 |
| prior | 0.215 | 0.138 | 0.484 | 0.32 | 0.190 |
| nearest | 0.210 | 0.129 | 0.604 | 0.28 | 0.155 |
| ik_mapblk (reference) | 0.234 | 0.270 | 0.845 | 0.89 | 0.146 |

**Paired vs ik_mapblk** (1350 candidates; negative = ik_mapml better): Δ Brier -0.1085 [-0.2270, -0.0068], Δ regret/candidate -0.0696 [-0.1453, -0.0038].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapml: CRPS 10.32, 80% coverage 0.00 (16 blocks)
- ik_mapblk: CRPS 10.72, 80% coverage 0.56 (16 blocks)
- Δ CRPS -0.40 [-4.66, +3.50] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapml** (16 run-blocks):

- log_distance_to_nearest_well: +0.0081 [-0.0154, +0.0305]
- lineament_between_candidate_and_nearest_well: +0.0151 [-0.0030, +0.0309]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0122 [-0.0418, +0.0106]
- lineament_between_candidate_and_nearest_well: -0.0031 [-0.0166, +0.0145]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0052 [-0.0346, +0.0181]
- lineament_between_candidate_and_nearest_well: -0.0024 [-0.0153, +0.0144]

**ik_mapml minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0132 [-0.0070, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0175 [-0.0015, +0.0335]

**ik_mapml minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.1202 [-0.2051, -0.0412] *
- lineament_between_candidate_and_nearest_well: +0.0422 [+0.0044, +0.0735] *
