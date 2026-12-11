# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapml | 0.168 | 0.132 | 0.746 | 0.62 | 0.106 |
| prior | 0.194 | 0.088 | 0.477 | 0.26 | 0.147 |
| nearest | 0.184 | 0.166 | 0.633 | 0.31 | 0.135 |
| ik_mapblk (reference) | 0.062 | 0.046 | 0.966 | 0.84 | 0.036 |

**Paired vs ik_mapblk** (1131 candidates; negative = ik_mapml better): Δ Brier +0.1065 [+0.0513, +0.1705], Δ regret/candidate +0.0707 [+0.0327, +0.1132].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapml: CRPS 5.22, 80% coverage 0.44 (16 blocks)
- ik_mapblk: CRPS 2.19, 80% coverage 0.88 (16 blocks)
- Δ CRPS +3.03 [+0.88, +5.56] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapml** (16 run-blocks):

- log_distance_to_nearest_well: +0.0394 [-0.0277, +0.1169]
- lineament_between_candidate_and_nearest_well: -0.0645 [-0.1180, -0.0105] *

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0098 [-0.0354, +0.0152]
- lineament_between_candidate_and_nearest_well: -0.0473 [-0.0749, -0.0090] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0036 [-0.0189, +0.0265]
- lineament_between_candidate_and_nearest_well: -0.0399 [-0.0654, -0.0061] *

**ik_mapml minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0358 [-0.0173, +0.0987]
- lineament_between_candidate_and_nearest_well: -0.0245 [-0.0620, +0.0047]

**ik_mapml minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0210 [-0.0398, +0.0857]
- lineament_between_candidate_and_nearest_well: -0.0539 [-0.1037, +0.0026]
