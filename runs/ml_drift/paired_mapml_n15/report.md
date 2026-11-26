# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapml | 0.156 | 0.095 | 0.763 | 0.65 | 0.099 |
| prior | 0.192 | 0.088 | 0.515 | 0.15 | 0.147 |
| nearest | 0.189 | 0.084 | 0.592 | 0.30 | 0.147 |
| ik_mapblk (reference) | 0.090 | 0.085 | 0.942 | 0.84 | 0.062 |

**Paired vs ik_mapblk** (1131 candidates; negative = ik_mapml better): Δ Brier +0.0656 [+0.0116, +0.1241], Δ regret/candidate +0.0378 [-0.0012, +0.0838].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapml: CRPS 6.71, 80% coverage 0.06 (16 blocks)
- ik_mapblk: CRPS 3.67, 80% coverage 0.44 (16 blocks)
- Δ CRPS +3.04 [+0.39, +5.76] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapml** (16 run-blocks):

- log_distance_to_nearest_well: +0.0073 [-0.0504, +0.0525]
- lineament_between_candidate_and_nearest_well: -0.0388 [-0.0948, +0.0185]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0021 [-0.0564, +0.0324]
- lineament_between_candidate_and_nearest_well: -0.0471 [-0.0895, -0.0023] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0502, +0.0358]
- lineament_between_candidate_and_nearest_well: -0.0476 [-0.0903, -0.0029] *

**ik_mapml minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0055 [-0.0208, +0.0346]
- lineament_between_candidate_and_nearest_well: +0.0088 [-0.0159, +0.0399]

**ik_mapml minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0046 [-0.0360, +0.0238]
- lineament_between_candidate_and_nearest_well: -0.0208 [-0.0712, +0.0305]
