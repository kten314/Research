# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_maprecal | 0.143 | 0.054 | 0.813 | 0.46 | 0.119 |
| prior | 0.235 | 0.173 | 0.486 | 0.15 | 0.184 |
| nearest | 0.233 | 0.225 | 0.562 | 0.30 | 0.184 |
| ik_mapblk (reference) | 0.139 | 0.106 | 0.758 | 0.64 | 0.092 |

**Paired vs ik_mapblk** (1131 candidates; negative = ik_maprecal better): Δ Brier +0.0036 [-0.0688, +0.0601], Δ regret/candidate +0.0269 [-0.0207, +0.0746].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_maprecal: CRPS 5.66, 80% coverage 0.50 (16 blocks)
- ik_mapblk: CRPS 5.46, 80% coverage 0.12 (16 blocks)
- Δ CRPS +0.19 [-0.82, +1.21] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_maprecal** (16 run-blocks):

- log_distance_to_nearest_well: +0.0093 [-0.0307, +0.0491]
- lineament_between_candidate_and_nearest_well: -0.0283 [-0.0451, -0.0088] *

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0365 [-0.0953, +0.0299]
- lineament_between_candidate_and_nearest_well: -0.0204 [-0.0561, +0.0179]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0335 [-0.0914, +0.0306]
- lineament_between_candidate_and_nearest_well: -0.0210 [-0.0558, +0.0175]

**ik_maprecal minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0427 [-0.0307, +0.1075]
- lineament_between_candidate_and_nearest_well: -0.0073 [-0.0454, +0.0213]

**ik_maprecal minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0082 [-0.0231, +0.0418]
- lineament_between_candidate_and_nearest_well: -0.0088 [-0.0323, +0.0082]
