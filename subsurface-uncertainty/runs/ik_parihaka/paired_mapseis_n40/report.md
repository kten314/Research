# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapseis | 0.080 | 0.085 | 0.942 | 0.82 | 0.049 |
| prior | 0.194 | 0.088 | 0.477 | 0.26 | 0.147 |
| nearest | 0.184 | 0.166 | 0.633 | 0.31 | 0.135 |
| ik_map (reference) | 0.080 | 0.085 | 0.942 | 0.82 | 0.049 |

**Paired vs ik_map** (1131 candidates; negative = ik_mapseis better): Δ Brier +0.0000 [+0.0000, +0.0000], Δ regret/candidate -0.0000 [-0.0000, +0.0000].

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapseis** (16 run-blocks):

- log_distance_to_nearest_well: +0.0138 [-0.0118, +0.0369]
- lineament_between_candidate_and_nearest_well: -0.0074 [-0.0301, +0.0142]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0098 [-0.0354, +0.0152]
- lineament_between_candidate_and_nearest_well: -0.0473 [-0.0749, -0.0090] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0036 [-0.0189, +0.0265]
- lineament_between_candidate_and_nearest_well: -0.0399 [-0.0654, -0.0061] *

**ik_mapseis minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0103 [-0.0203, +0.0421]
- lineament_between_candidate_and_nearest_well: +0.0325 [-0.0098, +0.0640]

**ik_mapseis minus ik_map** (16 run-blocks):

- log_distance_to_nearest_well: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
