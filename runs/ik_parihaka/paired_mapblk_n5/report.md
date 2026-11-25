# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapblk | 0.139 | 0.106 | 0.758 | 0.64 | 0.092 |
| prior | 0.235 | 0.173 | 0.486 | 0.15 | 0.184 |
| nearest | 0.233 | 0.225 | 0.562 | 0.30 | 0.184 |
| ik_map (reference) | 0.147 | 0.129 | 0.749 | 0.60 | 0.101 |

**Paired vs ik_map** (1131 candidates; negative = ik_mapblk better): Δ Brier -0.0079 [-0.0239, +0.0044], Δ regret/candidate -0.0090 [-0.0260, +0.0033].

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0011 [-0.0363, +0.0336]
- lineament_between_candidate_and_nearest_well: -0.0195 [-0.0408, +0.0124]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0365 [-0.0953, +0.0299]
- lineament_between_candidate_and_nearest_well: -0.0204 [-0.0561, +0.0179]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0335 [-0.0914, +0.0306]
- lineament_between_candidate_and_nearest_well: -0.0210 [-0.0558, +0.0175]

**ik_mapblk minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0346 [-0.0374, +0.0998]
- lineament_between_candidate_and_nearest_well: +0.0015 [-0.0334, +0.0407]

**ik_mapblk minus ik_map** (16 run-blocks):

- log_distance_to_nearest_well: -0.0002 [-0.0064, +0.0056]
- lineament_between_candidate_and_nearest_well: +0.0028 [-0.0021, +0.0136]
