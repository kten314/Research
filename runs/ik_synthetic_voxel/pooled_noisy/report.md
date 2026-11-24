# Pooled scores: 12 runs, 768 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_pfield | 0.181 | 0.079 | 0.716 | 0.53 | 0.144 |
| prior | 0.219 | 0.125 | 0.443 | 0.27 | 0.179 |
| nearest | 0.171 | 0.059 | 0.709 | 0.60 | 0.120 |

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_pfield** (48 run-blocks):

- log_distance_to_nearest_well: +0.0110 [-0.0138, +0.0338]
- fault_between_candidate_and_nearest_well: -0.0024 [-0.0297, +0.0229]
- lineament_between_candidate_and_nearest_well: +0.0251 [+0.0021, +0.0470] *
- imaging_damage: -0.0522 [-0.1109, -0.0023] *

**prior** (48 run-blocks):

- log_distance_to_nearest_well: -0.0022 [-0.0267, +0.0241]
- fault_between_candidate_and_nearest_well: +0.0075 [-0.0158, +0.0333]
- lineament_between_candidate_and_nearest_well: +0.0292 [+0.0094, +0.0494] *
- imaging_damage: -0.0589 [-0.1150, -0.0113] *

**nearest** (48 run-blocks):

- log_distance_to_nearest_well: +0.0162 [-0.0065, +0.0364]
- fault_between_candidate_and_nearest_well: +0.0009 [-0.0288, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0217 [-0.0015, +0.0434]
- imaging_damage: -0.0320 [-0.0735, +0.0041]

**ik_pfield minus nearest** (48 run-blocks):

- log_distance_to_nearest_well: -0.0052 [-0.0217, +0.0104]
- fault_between_candidate_and_nearest_well: -0.0033 [-0.0286, +0.0226]
- lineament_between_candidate_and_nearest_well: +0.0034 [-0.0102, +0.0170]
- imaging_damage: -0.0202 [-0.0545, +0.0065]
