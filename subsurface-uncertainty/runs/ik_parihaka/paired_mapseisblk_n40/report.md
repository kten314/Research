# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapseisblk | 0.071 | 0.056 | 0.947 | 0.83 | 0.043 |
| prior | 0.194 | 0.088 | 0.477 | 0.26 | 0.147 |
| nearest | 0.184 | 0.166 | 0.633 | 0.31 | 0.135 |
| ik_mapblk (reference) | 0.062 | 0.046 | 0.966 | 0.84 | 0.036 |

**Paired vs ik_mapblk** (1131 candidates; negative = ik_mapseisblk better): Δ Brier +0.0097 [-0.0001, +0.0239], Δ regret/candidate +0.0074 [-0.0000, +0.0160].

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapseisblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0197 [-0.0118, +0.0513]
- lineament_between_candidate_and_nearest_well: -0.0172 [-0.0400, +0.0031]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0098 [-0.0354, +0.0152]
- lineament_between_candidate_and_nearest_well: -0.0473 [-0.0749, -0.0090] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0036 [-0.0189, +0.0265]
- lineament_between_candidate_and_nearest_well: -0.0399 [-0.0654, -0.0061] *

**ik_mapseisblk minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0138, +0.0473]
- lineament_between_candidate_and_nearest_well: +0.0227 [-0.0211, +0.0514]

**ik_mapseisblk minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0012 [-0.0091, +0.0116]
- lineament_between_candidate_and_nearest_well: -0.0067 [-0.0168, +0.0017]
