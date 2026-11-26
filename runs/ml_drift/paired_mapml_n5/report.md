# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapml | 0.154 | 0.107 | 0.785 | 0.65 | 0.098 |
| prior | 0.235 | 0.173 | 0.486 | 0.15 | 0.184 |
| nearest | 0.233 | 0.225 | 0.562 | 0.30 | 0.184 |
| ik_mapblk (reference) | 0.139 | 0.106 | 0.758 | 0.64 | 0.092 |

**Paired vs ik_mapblk** (1131 candidates; negative = ik_mapml better): Δ Brier +0.0151 [-0.0392, +0.0829], Δ regret/candidate +0.0058 [-0.0412, +0.0577].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapml: CRPS 6.28, 80% coverage 0.25 (16 blocks)
- ik_mapblk: CRPS 5.46, 80% coverage 0.12 (16 blocks)
- Δ CRPS +0.82 [-1.86, +3.86] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapml** (16 run-blocks):

- log_distance_to_nearest_well: -0.0126 [-0.0373, +0.0190]
- lineament_between_candidate_and_nearest_well: -0.0114 [-0.0353, +0.0206]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0365 [-0.0953, +0.0299]
- lineament_between_candidate_and_nearest_well: -0.0204 [-0.0561, +0.0179]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0335 [-0.0914, +0.0306]
- lineament_between_candidate_and_nearest_well: -0.0210 [-0.0558, +0.0175]

**ik_mapml minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0458, +0.0851]
- lineament_between_candidate_and_nearest_well: +0.0096 [-0.0193, +0.0352]

**ik_mapml minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0137 [-0.0379, +0.0177]
- lineament_between_candidate_and_nearest_well: +0.0081 [-0.0199, +0.0394]
