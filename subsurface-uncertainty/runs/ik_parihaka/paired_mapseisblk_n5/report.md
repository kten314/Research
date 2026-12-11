# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapseisblk | 0.145 | 0.116 | 0.750 | 0.63 | 0.098 |
| prior | 0.235 | 0.173 | 0.486 | 0.15 | 0.184 |
| nearest | 0.233 | 0.225 | 0.562 | 0.30 | 0.184 |
| ik_mapblk (reference) | 0.139 | 0.106 | 0.758 | 0.64 | 0.092 |

**Paired vs ik_mapblk** (1131 candidates; negative = ik_mapseisblk better): Δ Brier +0.0061 [-0.0054, +0.0250], Δ regret/candidate +0.0060 [-0.0059, +0.0250].

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapseisblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0077 [-0.0424, +0.0265]
- lineament_between_candidate_and_nearest_well: -0.0226 [-0.0437, +0.0107]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0365 [-0.0953, +0.0299]
- lineament_between_candidate_and_nearest_well: -0.0204 [-0.0561, +0.0179]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0335 [-0.0914, +0.0306]
- lineament_between_candidate_and_nearest_well: -0.0210 [-0.0558, +0.0175]

**ik_mapseisblk minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0257 [-0.0402, +0.0854]
- lineament_between_candidate_and_nearest_well: -0.0016 [-0.0336, +0.0317]

**ik_mapseisblk minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0088 [-0.0223, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.0031 [-0.0148, +0.0009]
