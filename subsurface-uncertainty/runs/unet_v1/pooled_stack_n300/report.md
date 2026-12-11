# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| stack | 0.076 | 0.048 | 0.923 | 0.87 | 0.051 |
| prior | 0.185 | 0.001 | 0.480 | 0.31 | 0.147 |
| nearest | 0.165 | 0.100 | 0.818 | 0.73 | 0.137 |
| ik_mapblk (reference) | 0.055 | 0.046 | 0.957 | 0.88 | 0.031 |

**Paired vs ik_mapblk** (1131 candidates; negative = stack better): Δ Brier +0.0210 [-0.0004, +0.0536], Δ regret/candidate +0.0202 [+0.0007, +0.0489].

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**stack** (16 run-blocks):

- log_distance_to_nearest_well: +0.0197 [+0.0002, +0.0478] *
- lineament_between_candidate_and_nearest_well: -0.0197 [-0.0458, +0.0041]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0033 [-0.0226, +0.0176]
- lineament_between_candidate_and_nearest_well: -0.0459 [-0.0752, -0.0163] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0160 [-0.0008, +0.0402]
- lineament_between_candidate_and_nearest_well: -0.0403 [-0.0697, -0.0137] *

**stack minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0037 [-0.0175, +0.0267]
- lineament_between_candidate_and_nearest_well: +0.0206 [-0.0037, +0.0500]

**stack minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0047 [-0.0094, +0.0256]
- lineament_between_candidate_and_nearest_well: -0.0099 [-0.0296, +0.0066]
