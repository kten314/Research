# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| unet | 0.148 | 0.056 | 0.782 | 0.61 | 0.104 |
| prior | 0.192 | 0.088 | 0.515 | 0.15 | 0.147 |
| nearest | 0.189 | 0.084 | 0.592 | 0.30 | 0.147 |
| ik_mapblk (reference) | 0.090 | 0.085 | 0.942 | 0.84 | 0.062 |

**Paired vs ik_mapblk** (1131 candidates; negative = unet better): Δ Brier +0.0576 [+0.0206, +0.1059], Δ regret/candidate +0.0421 [+0.0032, +0.0957].

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**unet** (16 run-blocks):

- log_distance_to_nearest_well: +0.0051 [-0.0366, +0.0372]
- lineament_between_candidate_and_nearest_well: -0.0266 [-0.0565, +0.0095]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0021 [-0.0564, +0.0324]
- lineament_between_candidate_and_nearest_well: -0.0471 [-0.0895, -0.0023] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0502, +0.0358]
- lineament_between_candidate_and_nearest_well: -0.0476 [-0.0903, -0.0029] *

**unet minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0032 [-0.0140, +0.0236]
- lineament_between_candidate_and_nearest_well: +0.0210 [+0.0005, +0.0455] *

**unet minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0069 [-0.0278, +0.0077]
- lineament_between_candidate_and_nearest_well: -0.0086 [-0.0334, +0.0170]
