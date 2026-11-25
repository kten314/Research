# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| unet | 0.148 | 0.056 | 0.782 | 0.61 | 0.104 |
| prior | 0.235 | 0.173 | 0.486 | 0.15 | 0.184 |
| nearest | 0.233 | 0.225 | 0.562 | 0.30 | 0.184 |
| ik_mapblk (reference) | 0.139 | 0.106 | 0.758 | 0.64 | 0.092 |

**Paired vs ik_mapblk** (1131 candidates; negative = unet better): Δ Brier +0.0085 [-0.0474, +0.0704], Δ regret/candidate +0.0117 [-0.0304, +0.0701].

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**unet** (16 run-blocks):

- log_distance_to_nearest_well: -0.0325 [-0.0584, -0.0014] *
- lineament_between_candidate_and_nearest_well: -0.0138 [-0.0297, +0.0059]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0365 [-0.0953, +0.0299]
- lineament_between_candidate_and_nearest_well: -0.0204 [-0.0561, +0.0179]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0335 [-0.0914, +0.0306]
- lineament_between_candidate_and_nearest_well: -0.0210 [-0.0558, +0.0175]

**unet minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0009 [-0.0482, +0.0435]
- lineament_between_candidate_and_nearest_well: +0.0072 [-0.0181, +0.0293]

**unet minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0336 [-0.0626, +0.0046]
- lineament_between_candidate_and_nearest_well: +0.0057 [-0.0196, +0.0255]
