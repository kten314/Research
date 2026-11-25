# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| unet | 0.148 | 0.056 | 0.782 | 0.61 | 0.104 |
| prior | 0.194 | 0.088 | 0.477 | 0.26 | 0.147 |
| nearest | 0.184 | 0.166 | 0.633 | 0.31 | 0.135 |
| ik_mapblk (reference) | 0.062 | 0.046 | 0.966 | 0.84 | 0.036 |

**Paired vs ik_mapblk** (1131 candidates; negative = unet better): Δ Brier +0.0858 [+0.0479, +0.1327], Δ regret/candidate +0.0679 [+0.0285, +0.1235].

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**unet** (16 run-blocks):

- log_distance_to_nearest_well: -0.0041 [-0.0354, +0.0292]
- lineament_between_candidate_and_nearest_well: -0.0540 [-0.0844, -0.0159] *

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0098 [-0.0354, +0.0152]
- lineament_between_candidate_and_nearest_well: -0.0473 [-0.0749, -0.0090] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0036 [-0.0189, +0.0265]
- lineament_between_candidate_and_nearest_well: -0.0399 [-0.0654, -0.0061] *

**unet minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0077 [-0.0207, +0.0062]
- lineament_between_candidate_and_nearest_well: -0.0141 [-0.0263, -0.0038] *

**unet minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0226 [-0.0582, +0.0076]
- lineament_between_candidate_and_nearest_well: -0.0435 [-0.0716, -0.0032] *
