# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapgeo | 0.150 | 0.137 | 0.735 | 0.60 | 0.103 |
| prior | 0.235 | 0.173 | 0.486 | 0.15 | 0.184 |
| nearest | 0.233 | 0.225 | 0.562 | 0.30 | 0.184 |
| ik_mapblk (reference) | 0.139 | 0.106 | 0.758 | 0.64 | 0.092 |

**Paired vs ik_mapblk** (1131 candidates; negative = ik_mapgeo better): Δ Brier +0.0109 [-0.0009, +0.0280], Δ regret/candidate +0.0115 [-0.0022, +0.0294].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapgeo: CRPS 5.77, 80% coverage 0.19 (16 blocks)
- ik_mapblk: CRPS 5.46, 80% coverage 0.12 (16 blocks)
- Δ CRPS +0.31 [-0.06, +0.80] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapgeo** (16 run-blocks):

- log_distance_to_nearest_well: +0.0013 [-0.0396, +0.0359]
- lineament_between_candidate_and_nearest_well: -0.0221 [-0.0471, +0.0110]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0365 [-0.0953, +0.0299]
- lineament_between_candidate_and_nearest_well: -0.0204 [-0.0561, +0.0179]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0335 [-0.0914, +0.0306]
- lineament_between_candidate_and_nearest_well: -0.0210 [-0.0558, +0.0175]

**ik_mapgeo minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0347 [-0.0409, +0.1000]
- lineament_between_candidate_and_nearest_well: -0.0011 [-0.0423, +0.0409]

**ik_mapgeo minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0002 [-0.0074, +0.0071]
- lineament_between_candidate_and_nearest_well: -0.0026 [-0.0143, +0.0025]
