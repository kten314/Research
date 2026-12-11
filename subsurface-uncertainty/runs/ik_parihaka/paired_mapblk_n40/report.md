# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapblk | 0.062 | 0.046 | 0.966 | 0.84 | 0.036 |
| prior | 0.194 | 0.088 | 0.477 | 0.26 | 0.147 |
| nearest | 0.184 | 0.166 | 0.633 | 0.31 | 0.135 |
| ik_map (reference) | 0.080 | 0.085 | 0.942 | 0.82 | 0.049 |

**Paired vs ik_map** (1131 candidates; negative = ik_mapblk better): Δ Brier -0.0184 [-0.0407, +0.0012], Δ regret/candidate -0.0134 [-0.0391, +0.0077].

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0185 [-0.0092, +0.0498]
- lineament_between_candidate_and_nearest_well: -0.0105 [-0.0274, +0.0056]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0098 [-0.0354, +0.0152]
- lineament_between_candidate_and_nearest_well: -0.0473 [-0.0749, -0.0090] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0036 [-0.0189, +0.0265]
- lineament_between_candidate_and_nearest_well: -0.0399 [-0.0654, -0.0061] *

**ik_mapblk minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0149 [-0.0113, +0.0474]
- lineament_between_candidate_and_nearest_well: +0.0294 [-0.0080, +0.0547]

**ik_mapblk minus ik_map** (16 run-blocks):

- log_distance_to_nearest_well: +0.0046 [-0.0103, +0.0213]
- lineament_between_candidate_and_nearest_well: -0.0031 [-0.0109, +0.0052]
