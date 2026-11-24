# Pooled scores: 12 runs, 768 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapseis | 0.176 | 0.160 | 0.759 | 0.66 | 0.116 |
| prior | 0.227 | 0.135 | 0.458 | 0.27 | 0.179 |
| nearest | 0.187 | 0.112 | 0.643 | 0.59 | 0.122 |
| ik_map (reference) | 0.203 | 0.180 | 0.678 | 0.52 | 0.133 |

**Paired vs ik_map** (768 candidates; negative = ik_mapseis better): Δ Brier -0.0264 [-0.0709, +0.0147], Δ regret/candidate -0.0169 [-0.0490, +0.0133].

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapseis** (48 run-blocks):

- log_distance_to_nearest_well: +0.0120 [-0.0158, +0.0363]
- fault_between_candidate_and_nearest_well: +0.0094 [-0.0301, +0.0472]
- lineament_between_candidate_and_nearest_well: +0.0195 [-0.0139, +0.0539]
- imaging_damage: -0.0242 [-0.0671, +0.0112]

**prior** (48 run-blocks):

- log_distance_to_nearest_well: +0.0101 [-0.0129, +0.0337]
- fault_between_candidate_and_nearest_well: +0.0369 [-0.0044, +0.0845]
- lineament_between_candidate_and_nearest_well: +0.0338 [+0.0006, +0.0656] *
- imaging_damage: -0.0702 [-0.1334, -0.0129] *

**nearest** (48 run-blocks):

- log_distance_to_nearest_well: +0.0301 [+0.0066, +0.0536] *
- fault_between_candidate_and_nearest_well: +0.0335 [-0.0078, +0.0765]
- lineament_between_candidate_and_nearest_well: +0.0216 [-0.0157, +0.0577]
- imaging_damage: -0.0610 [-0.1288, -0.0020] *

**ik_mapseis minus nearest** (48 run-blocks):

- log_distance_to_nearest_well: -0.0181 [-0.0524, +0.0131]
- fault_between_candidate_and_nearest_well: -0.0242 [-0.0678, +0.0093]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0375, +0.0386]
- imaging_damage: +0.0368 [-0.0212, +0.0894]

**ik_mapseis minus ik_map** (48 run-blocks):

- log_distance_to_nearest_well: -0.0007 [-0.0295, +0.0275]
- fault_between_candidate_and_nearest_well: -0.0026 [-0.0360, +0.0278]
- lineament_between_candidate_and_nearest_well: -0.0104 [-0.0456, +0.0236]
- imaging_damage: +0.0398 [-0.0209, +0.0934]
