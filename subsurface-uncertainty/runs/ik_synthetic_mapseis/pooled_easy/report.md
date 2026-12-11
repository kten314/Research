# Pooled scores: 12 runs, 768 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapseis | 0.185 | 0.180 | 0.776 | 0.77 | 0.111 |
| prior | 0.242 | 0.126 | 0.489 | 0.25 | 0.203 |
| nearest | 0.198 | 0.097 | 0.711 | 0.47 | 0.162 |

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapseis** (48 run-blocks):

- log_distance_to_nearest_well: +0.0338 [-0.0093, +0.0738]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.0145 [-0.0504, +0.0137]
- imaging_damage: +0.0000 [+0.0000, +0.0000]

**prior** (48 run-blocks):

- log_distance_to_nearest_well: +0.0492 [+0.0097, +0.0888] *
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0116 [-0.0100, +0.0347]
- imaging_damage: +0.0000 [+0.0000, +0.0000]

**nearest** (48 run-blocks):

- log_distance_to_nearest_well: +0.0515 [+0.0199, +0.0884] *
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0129 [-0.0058, +0.0329]
- imaging_damage: +0.0000 [+0.0000, +0.0000]

**ik_mapseis minus nearest** (48 run-blocks):

- log_distance_to_nearest_well: -0.0177 [-0.0500, +0.0145]
- fault_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: -0.0274 [-0.0580, +0.0029]
- imaging_damage: +0.0000 [+0.0000, +0.0000]
