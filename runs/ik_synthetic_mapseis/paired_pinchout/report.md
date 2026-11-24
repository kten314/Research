# Pooled scores: 12 runs, 768 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapseis | 0.140 | 0.143 | 0.825 | 0.76 | 0.097 |
| prior | 0.208 | 0.124 | 0.543 | 0.25 | 0.203 |
| nearest | 0.143 | 0.134 | 0.807 | 0.75 | 0.087 |
| ik_map (reference) | 0.122 | 0.120 | 0.857 | 0.79 | 0.085 |

**Paired vs ik_map** (768 candidates; negative = ik_mapseis better): Δ Brier +0.0178 [-0.0136, +0.0456], Δ regret/candidate +0.0120 [-0.0076, +0.0305].

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapseis** (48 run-blocks):

- log_distance_to_nearest_well: -0.0120 [-0.0363, +0.0132]
- fault_between_candidate_and_nearest_well: +0.0358 [-0.0028, +0.0718]
- lineament_between_candidate_and_nearest_well: -0.0086 [-0.0410, +0.0247]
- imaging_damage: +0.0799 [+0.0370, +0.1280] *

**prior** (48 run-blocks):

- log_distance_to_nearest_well: +0.0039 [-0.0123, +0.0209]
- fault_between_candidate_and_nearest_well: +0.0246 [-0.0037, +0.0490]
- lineament_between_candidate_and_nearest_well: -0.0005 [-0.0182, +0.0153]
- imaging_damage: +0.0315 [+0.0052, +0.0631] *

**nearest** (48 run-blocks):

- log_distance_to_nearest_well: +0.0159 [+0.0005, +0.0292] *
- fault_between_candidate_and_nearest_well: +0.0545 [+0.0329, +0.0749] *
- lineament_between_candidate_and_nearest_well: +0.0069 [-0.0114, +0.0239]
- imaging_damage: +0.0167 [-0.0096, +0.0480]

**ik_mapseis minus nearest** (48 run-blocks):

- log_distance_to_nearest_well: -0.0279 [-0.0563, +0.0019]
- fault_between_candidate_and_nearest_well: -0.0188 [-0.0536, +0.0166]
- lineament_between_candidate_and_nearest_well: -0.0155 [-0.0458, +0.0197]
- imaging_damage: +0.0631 [+0.0182, +0.1117] *

**ik_mapseis minus ik_map** (48 run-blocks):

- log_distance_to_nearest_well: +0.0040 [-0.0139, +0.0242]
- fault_between_candidate_and_nearest_well: -0.0179 [-0.0406, +0.0040]
- lineament_between_candidate_and_nearest_well: -0.0166 [-0.0450, +0.0095]
- imaging_damage: +0.0246 [-0.0075, +0.0605]
