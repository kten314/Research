# Pooled scores: 4 runs, 1350 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapml | 0.112 | 0.122 | 0.903 | 0.83 | 0.069 |
| prior | 0.194 | 0.031 | 0.468 | 0.29 | 0.156 |
| nearest | 0.176 | 0.097 | 0.785 | 0.56 | 0.144 |
| ik_dense (reference) | 0.112 | 0.107 | 0.920 | 0.86 | 0.070 |

**Paired vs ik_dense** (1350 candidates; negative = ik_mapml better): Δ Brier -0.0004 [-0.0535, +0.0446], Δ regret/candidate -0.0012 [-0.0352, +0.0302].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapml: CRPS 9.72, 80% coverage 0.19 (16 blocks)
- ik_dense: CRPS 5.09, 80% coverage 0.56 (16 blocks)
- Δ CRPS +4.62 [+0.34, +10.14] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapml** (16 run-blocks):

- log_distance_to_nearest_well: +0.0160 [-0.0094, +0.0452]
- lineament_between_candidate_and_nearest_well: +0.0186 [+0.0017, +0.0361] *

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0198 [-0.0540, +0.0139]
- lineament_between_candidate_and_nearest_well: +0.0096 [-0.0101, +0.0278]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0021 [-0.0331, +0.0329]
- lineament_between_candidate_and_nearest_well: +0.0063 [-0.0140, +0.0229]

**ik_mapml minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0181 [-0.0092, +0.0516]
- lineament_between_candidate_and_nearest_well: +0.0123 [-0.0034, +0.0313]

**ik_mapml minus ik_dense** (16 run-blocks):

- log_distance_to_nearest_well: -0.0220 [-0.0610, +0.0069]
- lineament_between_candidate_and_nearest_well: +0.0050 [-0.0193, +0.0290]
