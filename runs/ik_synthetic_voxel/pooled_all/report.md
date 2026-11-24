# Pooled scores: 48 runs, 3072 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_pfield | 0.176 | 0.079 | 0.747 | 0.55 | 0.140 |
| prior | 0.224 | 0.121 | 0.477 | 0.26 | 0.191 |
| nearest | 0.175 | 0.066 | 0.710 | 0.60 | 0.122 |

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_pfield** (192 run-blocks):

- log_distance_to_nearest_well: +0.0226 [+0.0083, +0.0377] *
- fault_between_candidate_and_nearest_well: +0.0279 [+0.0069, +0.0481] *
- lineament_between_candidate_and_nearest_well: +0.0197 [+0.0073, +0.0320] *
- imaging_damage: -0.0161 [-0.0387, +0.0078]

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

**ik_pfield minus nearest** (192 run-blocks):

- log_distance_to_nearest_well: -0.0073 [-0.0171, +0.0012]
- fault_between_candidate_and_nearest_well: +0.0039 [-0.0123, +0.0243]
- lineament_between_candidate_and_nearest_well: +0.0028 [-0.0057, +0.0116]
- imaging_damage: +0.0032 [-0.0093, +0.0158]
