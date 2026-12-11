# Pooled scores: 4 runs, 1350 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_maprecal | 0.123 | 0.126 | 0.915 | 0.86 | 0.087 |
| prior | 0.194 | 0.031 | 0.468 | 0.29 | 0.156 |
| nearest | 0.176 | 0.097 | 0.785 | 0.56 | 0.144 |
| ik_mapblk (reference) | 0.135 | 0.150 | 0.912 | 0.88 | 0.097 |

**Paired vs ik_mapblk** (1350 candidates; negative = ik_maprecal better): Δ Brier -0.0120 [-0.0419, +0.0090], Δ regret/candidate -0.0101 [-0.0309, +0.0045].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_maprecal: CRPS 5.49, 80% coverage 0.62 (16 blocks)
- ik_mapblk: CRPS 6.19, 80% coverage 0.56 (16 blocks)
- Δ CRPS -0.70 [-1.87, +0.29] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_maprecal** (16 run-blocks):

- log_distance_to_nearest_well: +0.0472 [+0.0187, +0.0850] *
- lineament_between_candidate_and_nearest_well: +0.0081 [-0.0183, +0.0338]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0198 [-0.0540, +0.0139]
- lineament_between_candidate_and_nearest_well: +0.0096 [-0.0101, +0.0278]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0021 [-0.0331, +0.0329]
- lineament_between_candidate_and_nearest_well: +0.0063 [-0.0140, +0.0229]

**ik_maprecal minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0493 [+0.0044, +0.0998] *
- lineament_between_candidate_and_nearest_well: +0.0017 [-0.0253, +0.0280]

**ik_maprecal minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0289 [-0.0522, -0.0039] *
- lineament_between_candidate_and_nearest_well: +0.0036 [-0.0020, +0.0087]
