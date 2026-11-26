# Pooled scores: 4 runs, 1350 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapgeo | 0.212 | 0.220 | 0.846 | 0.57 | 0.121 |
| prior | 0.204 | 0.107 | 0.480 | 0.32 | 0.156 |
| nearest | 0.196 | 0.137 | 0.586 | 0.33 | 0.138 |
| ik_mapblk (reference) | 0.212 | 0.220 | 0.847 | 0.57 | 0.121 |

**Paired vs ik_mapblk** (1350 candidates; negative = ik_mapgeo better): Δ Brier +0.0003 [-0.0000, +0.0008], Δ regret/candidate -0.0000 [-0.0000, +0.0000].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapgeo: CRPS 10.42, 80% coverage 0.31 (16 blocks)
- ik_mapblk: CRPS 10.38, 80% coverage 0.31 (16 blocks)
- Δ CRPS +0.04 [-0.00, +0.11] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapgeo** (16 run-blocks):

- log_distance_to_nearest_well: +0.0941 [+0.0250, +0.1749] *
- lineament_between_candidate_and_nearest_well: -0.0216 [-0.0872, +0.0258]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0323 [-0.0810, +0.0131]
- lineament_between_candidate_and_nearest_well: -0.0302 [-0.0763, +0.0205]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0220 [-0.0675, +0.0245]
- lineament_between_candidate_and_nearest_well: -0.0291 [-0.0737, +0.0194]

**ik_mapgeo minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.1162 [+0.0230, +0.2185] *
- lineament_between_candidate_and_nearest_well: +0.0075 [-0.0983, +0.0920]

**ik_mapgeo minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0003 [-0.0001, +0.0010]
- lineament_between_candidate_and_nearest_well: +0.0000 [-0.0001, +0.0001]
