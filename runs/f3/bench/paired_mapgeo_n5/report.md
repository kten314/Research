# Pooled scores: 4 runs, 1350 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapgeo | 0.225 | 0.236 | 0.763 | 0.68 | 0.185 |
| prior | 0.199 | 0.079 | 0.501 | 0.32 | 0.156 |
| nearest | 0.195 | 0.136 | 0.718 | 0.32 | 0.157 |
| ik_mapblk (reference) | 0.225 | 0.236 | 0.763 | 0.68 | 0.185 |

**Paired vs ik_mapblk** (1350 candidates; negative = ik_mapgeo better): Δ Brier +0.0000 [+0.0000, +0.0000], Δ regret/candidate -0.0000 [-0.0000, +0.0000].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapgeo: CRPS 13.03, 80% coverage 0.12 (16 blocks)
- ik_mapblk: CRPS 13.03, 80% coverage 0.12 (16 blocks)
- Δ CRPS +0.00 [-0.00, +0.00] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapgeo** (16 run-blocks):

- log_distance_to_nearest_well: +0.0549 [-0.0128, +0.1374]
- lineament_between_candidate_and_nearest_well: -0.0051 [-0.0712, +0.0394]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0879 [-0.1347, -0.0309] *
- lineament_between_candidate_and_nearest_well: +0.0062 [-0.0511, +0.0610]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0777 [-0.1195, -0.0254] *
- lineament_between_candidate_and_nearest_well: +0.0069 [-0.0465, +0.0585]

**ik_mapgeo minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.1326 [+0.0367, +0.2223] *
- lineament_between_candidate_and_nearest_well: -0.0120 [-0.0935, +0.0657]

**ik_mapgeo minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
