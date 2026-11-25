# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| unet | 0.148 | 0.056 | 0.782 | 0.61 | 0.104 |
| prior | 0.185 | 0.001 | 0.480 | 0.31 | 0.147 |
| nearest | 0.165 | 0.100 | 0.818 | 0.73 | 0.137 |
| ik_mapblk (reference) | 0.055 | 0.046 | 0.957 | 0.88 | 0.031 |

**Paired vs ik_mapblk** (1131 candidates; negative = unet better): Δ Brier +0.0926 [+0.0529, +0.1460], Δ regret/candidate +0.0723 [+0.0315, +0.1289].

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**unet** (16 run-blocks):

- log_distance_to_nearest_well: +0.0015 [-0.0195, +0.0244]
- lineament_between_candidate_and_nearest_well: -0.0393 [-0.0667, -0.0109] *

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0033 [-0.0226, +0.0176]
- lineament_between_candidate_and_nearest_well: -0.0459 [-0.0752, -0.0163] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0160 [-0.0008, +0.0402]
- lineament_between_candidate_and_nearest_well: -0.0403 [-0.0697, -0.0137] *

**unet minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0273, -0.0043] *
- lineament_between_candidate_and_nearest_well: +0.0011 [-0.0148, +0.0166]

**unet minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0134 [-0.0455, +0.0190]
- lineament_between_candidate_and_nearest_well: -0.0295 [-0.0546, +0.0018]
