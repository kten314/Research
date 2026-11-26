# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_maprecal | 0.072 | 0.049 | 0.956 | 0.85 | 0.041 |
| prior | 0.194 | 0.088 | 0.477 | 0.26 | 0.147 |
| nearest | 0.184 | 0.166 | 0.633 | 0.31 | 0.135 |
| ik_mapblk (reference) | 0.062 | 0.046 | 0.966 | 0.84 | 0.036 |

**Paired vs ik_mapblk** (1131 candidates; negative = ik_maprecal better): Δ Brier +0.0099 [+0.0020, +0.0190], Δ regret/candidate +0.0050 [+0.0002, +0.0109].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_maprecal: CRPS 3.12, 80% coverage 0.81 (16 blocks)
- ik_mapblk: CRPS 2.19, 80% coverage 0.88 (16 blocks)
- Δ CRPS +0.92 [+0.03, +2.23] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_maprecal** (16 run-blocks):

- log_distance_to_nearest_well: +0.0121 [-0.0140, +0.0328]
- lineament_between_candidate_and_nearest_well: -0.0129 [-0.0297, +0.0036]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0098 [-0.0354, +0.0152]
- lineament_between_candidate_and_nearest_well: -0.0473 [-0.0749, -0.0090] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0036 [-0.0189, +0.0265]
- lineament_between_candidate_and_nearest_well: -0.0399 [-0.0654, -0.0061] *

**ik_maprecal minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0085 [-0.0134, +0.0306]
- lineament_between_candidate_and_nearest_well: +0.0271 [-0.0123, +0.0541]

**ik_maprecal minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0227, +0.0064]
- lineament_between_candidate_and_nearest_well: -0.0023 [-0.0081, +0.0018]
