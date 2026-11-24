# Pooled scores: 48 runs, 3072 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapseis | 0.162 | 0.148 | 0.794 | 0.72 | 0.105 |
| prior | 0.224 | 0.121 | 0.477 | 0.26 | 0.191 |
| nearest | 0.175 | 0.066 | 0.710 | 0.60 | 0.122 |

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapseis** (192 run-blocks):

- log_distance_to_nearest_well: +0.0044 [-0.0123, +0.0228]
- fault_between_candidate_and_nearest_well: +0.0109 [-0.0103, +0.0305]
- lineament_between_candidate_and_nearest_well: +0.0103 [-0.0047, +0.0261]
- imaging_damage: -0.0082 [-0.0311, +0.0203]

**prior** (192 run-blocks):

- log_distance_to_nearest_well: +0.0157 [+0.0023, +0.0323] *
- fault_between_candidate_and_nearest_well: +0.0206 [+0.0025, +0.0404] *
- lineament_between_candidate_and_nearest_well: +0.0178 [+0.0057, +0.0301] *
- imaging_damage: -0.0281 [-0.0486, -0.0062] *

**nearest** (192 run-blocks):

- log_distance_to_nearest_well: +0.0300 [+0.0189, +0.0447] *
- fault_between_candidate_and_nearest_well: +0.0239 [+0.0024, +0.0446] *
- lineament_between_candidate_and_nearest_well: +0.0169 [+0.0052, +0.0291] *
- imaging_damage: -0.0192 [-0.0383, +0.0026]

**ik_mapseis minus nearest** (192 run-blocks):

- log_distance_to_nearest_well: -0.0255 [-0.0442, -0.0096] *
- fault_between_candidate_and_nearest_well: -0.0130 [-0.0353, +0.0081]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0216, +0.0083]
- imaging_damage: +0.0111 [-0.0110, +0.0334]
