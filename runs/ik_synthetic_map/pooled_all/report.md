# Pooled scores: 48 runs, 3072 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_map | 0.169 | 0.146 | 0.782 | 0.68 | 0.112 |
| prior | 0.224 | 0.121 | 0.477 | 0.26 | 0.191 |
| nearest | 0.175 | 0.066 | 0.710 | 0.60 | 0.122 |

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_map** (192 run-blocks):

- log_distance_to_nearest_well: +0.0028 [-0.0138, +0.0212]
- fault_between_candidate_and_nearest_well: +0.0140 [-0.0103, +0.0400]
- lineament_between_candidate_and_nearest_well: +0.0236 [+0.0068, +0.0396] *
- imaging_damage: -0.0055 [-0.0348, +0.0301]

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

**ik_map minus nearest** (192 run-blocks):

- log_distance_to_nearest_well: -0.0272 [-0.0403, -0.0144] *
- fault_between_candidate_and_nearest_well: -0.0100 [-0.0292, +0.0090]
- lineament_between_candidate_and_nearest_well: +0.0067 [-0.0053, +0.0201]
- imaging_damage: +0.0138 [-0.0050, +0.0339]
