# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapgeo | 0.062 | 0.046 | 0.966 | 0.84 | 0.036 |
| prior | 0.194 | 0.088 | 0.477 | 0.26 | 0.147 |
| nearest | 0.184 | 0.166 | 0.633 | 0.31 | 0.135 |
| ik_mapblk (reference) | 0.062 | 0.046 | 0.966 | 0.84 | 0.036 |

**Paired vs ik_mapblk** (1131 candidates; negative = ik_mapgeo better): Δ Brier +0.0000 [+0.0000, +0.0000], Δ regret/candidate -0.0000 [-0.0000, +0.0000].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapgeo: CRPS 2.19, 80% coverage 0.88 (16 blocks)
- ik_mapblk: CRPS 2.19, 80% coverage 0.88 (16 blocks)
- Δ CRPS +0.00 [+0.00, +0.00] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapgeo** (16 run-blocks):

- log_distance_to_nearest_well: +0.0185 [-0.0092, +0.0498]
- lineament_between_candidate_and_nearest_well: -0.0105 [-0.0274, +0.0056]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0098 [-0.0354, +0.0152]
- lineament_between_candidate_and_nearest_well: -0.0473 [-0.0749, -0.0090] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0036 [-0.0189, +0.0265]
- lineament_between_candidate_and_nearest_well: -0.0399 [-0.0654, -0.0061] *

**ik_mapgeo minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0149 [-0.0113, +0.0474]
- lineament_between_candidate_and_nearest_well: +0.0294 [-0.0080, +0.0547]

**ik_mapgeo minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
