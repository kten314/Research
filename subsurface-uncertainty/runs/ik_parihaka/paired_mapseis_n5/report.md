# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapseis | 0.155 | 0.147 | 0.729 | 0.55 | 0.107 |
| prior | 0.235 | 0.173 | 0.486 | 0.15 | 0.184 |
| nearest | 0.233 | 0.225 | 0.562 | 0.30 | 0.184 |
| ik_map (reference) | 0.147 | 0.129 | 0.749 | 0.60 | 0.101 |

**Paired vs ik_map** (1131 candidates; negative = ik_mapseis better): Δ Brier +0.0081 [-0.0037, +0.0268], Δ regret/candidate +0.0064 [-0.0049, +0.0250].

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapseis** (16 run-blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0451, +0.0276]
- lineament_between_candidate_and_nearest_well: -0.0250 [-0.0480, +0.0066]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0365 [-0.0953, +0.0299]
- lineament_between_candidate_and_nearest_well: -0.0204 [-0.0561, +0.0179]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0335 [-0.0914, +0.0306]
- lineament_between_candidate_and_nearest_well: -0.0210 [-0.0558, +0.0175]

**ik_mapseis minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0259 [-0.0424, +0.0853]
- lineament_between_candidate_and_nearest_well: -0.0040 [-0.0417, +0.0294]

**ik_mapseis minus ik_map** (16 run-blocks):

- log_distance_to_nearest_well: -0.0089 [-0.0225, -0.0003] *
- lineament_between_candidate_and_nearest_well: -0.0027 [-0.0150, +0.0020]
