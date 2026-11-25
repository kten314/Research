# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapseisblk | 0.133 | 0.121 | 0.852 | 0.73 | 0.088 |
| prior | 0.192 | 0.088 | 0.515 | 0.15 | 0.147 |
| nearest | 0.189 | 0.084 | 0.592 | 0.30 | 0.147 |
| ik_mapblk (reference) | 0.090 | 0.085 | 0.942 | 0.84 | 0.062 |

**Paired vs ik_mapblk** (1131 candidates; negative = ik_mapseisblk better): Δ Brier +0.0429 [+0.0012, +0.1027], Δ regret/candidate +0.0265 [-0.0007, +0.0667].

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapseisblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0147 [-0.0297, +0.0471]
- lineament_between_candidate_and_nearest_well: -0.0447 [-0.0928, +0.0026]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0021 [-0.0564, +0.0324]
- lineament_between_candidate_and_nearest_well: -0.0471 [-0.0895, -0.0023] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0502, +0.0358]
- lineament_between_candidate_and_nearest_well: -0.0476 [-0.0903, -0.0029] *

**ik_mapseisblk minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0128 [-0.0062, +0.0348]
- lineament_between_candidate_and_nearest_well: +0.0029 [-0.0197, +0.0292]

**ik_mapseisblk minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0028 [-0.0161, +0.0172]
- lineament_between_candidate_and_nearest_well: -0.0267 [-0.0706, +0.0088]
