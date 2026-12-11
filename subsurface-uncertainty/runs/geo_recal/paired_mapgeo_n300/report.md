# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapgeo | 0.055 | 0.046 | 0.957 | 0.88 | 0.031 |
| prior | 0.185 | 0.001 | 0.480 | 0.31 | 0.147 |
| nearest | 0.165 | 0.100 | 0.818 | 0.73 | 0.137 |
| ik_mapblk (reference) | 0.055 | 0.046 | 0.957 | 0.88 | 0.031 |

**Paired vs ik_mapblk** (1131 candidates; negative = ik_mapgeo better): Δ Brier +0.0000 [+0.0000, +0.0000], Δ regret/candidate -0.0000 [-0.0000, +0.0000].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapgeo: CRPS 1.69, 80% coverage 0.50 (16 blocks)
- ik_mapblk: CRPS 1.69, 80% coverage 0.50 (16 blocks)
- Δ CRPS +0.00 [+0.00, +0.00] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapgeo** (16 run-blocks):

- log_distance_to_nearest_well: +0.0149 [-0.0050, +0.0422]
- lineament_between_candidate_and_nearest_well: -0.0098 [-0.0214, +0.0042]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0033 [-0.0226, +0.0176]
- lineament_between_candidate_and_nearest_well: -0.0459 [-0.0752, -0.0163] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0160 [-0.0008, +0.0402]
- lineament_between_candidate_and_nearest_well: -0.0403 [-0.0697, -0.0137] *

**ik_mapgeo minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0011 [-0.0323, +0.0254]
- lineament_between_candidate_and_nearest_well: +0.0305 [+0.0017, +0.0609] *

**ik_mapgeo minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
