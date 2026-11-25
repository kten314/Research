# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| stack | 0.084 | 0.049 | 0.933 | 0.85 | 0.055 |
| prior | 0.194 | 0.088 | 0.477 | 0.26 | 0.147 |
| nearest | 0.184 | 0.166 | 0.633 | 0.31 | 0.135 |
| ik_mapblk (reference) | 0.062 | 0.046 | 0.966 | 0.84 | 0.036 |

**Paired vs ik_mapblk** (1131 candidates; negative = stack better): Δ Brier +0.0220 [+0.0001, +0.0511], Δ regret/candidate +0.0189 [-0.0000, +0.0449].

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**stack** (16 run-blocks):

- log_distance_to_nearest_well: +0.0256 [-0.0045, +0.0586]
- lineament_between_candidate_and_nearest_well: -0.0204 [-0.0413, +0.0016]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0098 [-0.0354, +0.0152]
- lineament_between_candidate_and_nearest_well: -0.0473 [-0.0749, -0.0090] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0036 [-0.0189, +0.0265]
- lineament_between_candidate_and_nearest_well: -0.0399 [-0.0654, -0.0061] *

**stack minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0220 [+0.0006, +0.0516] *
- lineament_between_candidate_and_nearest_well: +0.0195 [+0.0009, +0.0351] *

**stack minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0071 [-0.0040, +0.0221]
- lineament_between_candidate_and_nearest_well: -0.0099 [-0.0252, +0.0112]
