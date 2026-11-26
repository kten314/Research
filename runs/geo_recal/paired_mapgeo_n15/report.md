# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapgeo | 0.091 | 0.056 | 0.940 | 0.77 | 0.072 |
| prior | 0.192 | 0.088 | 0.515 | 0.15 | 0.147 |
| nearest | 0.189 | 0.084 | 0.592 | 0.30 | 0.147 |
| ik_mapblk (reference) | 0.090 | 0.085 | 0.942 | 0.84 | 0.062 |

**Paired vs ik_mapblk** (1131 candidates; negative = ik_mapgeo better): Δ Brier +0.0008 [-0.0190, +0.0200], Δ regret/candidate +0.0106 [-0.0000, +0.0316].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapgeo: CRPS 3.77, 80% coverage 0.50 (16 blocks)
- ik_mapblk: CRPS 3.67, 80% coverage 0.44 (16 blocks)
- Δ CRPS +0.11 [-0.08, +0.36] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapgeo** (16 run-blocks):

- log_distance_to_nearest_well: +0.0113 [-0.0176, +0.0368]
- lineament_between_candidate_and_nearest_well: -0.0210 [-0.0400, +0.0014]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0021 [-0.0564, +0.0324]
- lineament_between_candidate_and_nearest_well: -0.0471 [-0.0895, -0.0023] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0502, +0.0358]
- lineament_between_candidate_and_nearest_well: -0.0476 [-0.0903, -0.0029] *

**ik_mapgeo minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0094 [-0.0078, +0.0374]
- lineament_between_candidate_and_nearest_well: +0.0266 [-0.0046, +0.0653]

**ik_mapgeo minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0007 [-0.0051, +0.0025]
- lineament_between_candidate_and_nearest_well: -0.0030 [-0.0078, +0.0003]
