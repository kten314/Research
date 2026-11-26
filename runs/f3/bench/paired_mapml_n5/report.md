# Pooled scores: 4 runs, 1350 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapml | 0.123 | 0.142 | 0.880 | 0.80 | 0.074 |
| prior | 0.199 | 0.079 | 0.501 | 0.32 | 0.156 |
| nearest | 0.195 | 0.136 | 0.718 | 0.32 | 0.157 |
| ik_mapblk (reference) | 0.225 | 0.236 | 0.763 | 0.68 | 0.185 |

**Paired vs ik_mapblk** (1350 candidates; negative = ik_mapml better): Δ Brier -0.1018 [-0.2119, -0.0095], Δ regret/candidate -0.1105 [-0.1892, -0.0352].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapml: CRPS 9.88, 80% coverage 0.38 (16 blocks)
- ik_mapblk: CRPS 13.03, 80% coverage 0.12 (16 blocks)
- Δ CRPS -3.15 [-7.38, +1.32] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapml** (16 run-blocks):

- log_distance_to_nearest_well: -0.0037 [-0.0322, +0.0321]
- lineament_between_candidate_and_nearest_well: +0.0018 [-0.0115, +0.0176]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0879 [-0.1347, -0.0309] *
- lineament_between_candidate_and_nearest_well: +0.0062 [-0.0511, +0.0610]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0777 [-0.1195, -0.0254] *
- lineament_between_candidate_and_nearest_well: +0.0069 [-0.0465, +0.0585]

**ik_mapml minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0740 [+0.0172, +0.1228] *
- lineament_between_candidate_and_nearest_well: -0.0051 [-0.0597, +0.0530]

**ik_mapml minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0586 [-0.1419, +0.0188]
- lineament_between_candidate_and_nearest_well: +0.0069 [-0.0323, +0.0674]
