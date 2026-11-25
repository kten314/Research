# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapblk | 0.055 | 0.046 | 0.957 | 0.88 | 0.031 |
| prior | 0.185 | 0.001 | 0.480 | 0.31 | 0.147 |
| nearest | 0.165 | 0.100 | 0.818 | 0.73 | 0.137 |
| ik_map (reference) | 0.105 | 0.073 | 0.921 | 0.77 | 0.073 |

**Paired vs ik_map** (1131 candidates; negative = ik_mapblk better): Δ Brier -0.0504 [-0.0956, -0.0198], Δ regret/candidate -0.0414 [-0.0959, -0.0032].

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0149 [-0.0050, +0.0422]
- lineament_between_candidate_and_nearest_well: -0.0098 [-0.0214, +0.0042]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0033 [-0.0226, +0.0176]
- lineament_between_candidate_and_nearest_well: -0.0459 [-0.0752, -0.0163] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0160 [-0.0008, +0.0402]
- lineament_between_candidate_and_nearest_well: -0.0403 [-0.0697, -0.0137] *

**ik_mapblk minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0011 [-0.0323, +0.0254]
- lineament_between_candidate_and_nearest_well: +0.0305 [+0.0017, +0.0609] *

**ik_mapblk minus ik_map** (16 run-blocks):

- log_distance_to_nearest_well: -0.0113 [-0.0411, +0.0124]
- lineament_between_candidate_and_nearest_well: +0.0182 [-0.0032, +0.0447]
