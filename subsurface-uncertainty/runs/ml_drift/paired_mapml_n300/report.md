# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapml | 0.157 | 0.096 | 0.771 | 0.65 | 0.100 |
| prior | 0.185 | 0.001 | 0.480 | 0.31 | 0.147 |
| nearest | 0.165 | 0.100 | 0.818 | 0.73 | 0.137 |
| ik_mapblk (reference) | 0.055 | 0.046 | 0.957 | 0.88 | 0.031 |

**Paired vs ik_mapblk** (1131 candidates; negative = ik_mapml better): Δ Brier +0.1020 [+0.0497, +0.1626], Δ regret/candidate +0.0690 [+0.0308, +0.1146].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapml: CRPS 6.22, 80% coverage 0.06 (16 blocks)
- ik_mapblk: CRPS 1.69, 80% coverage 0.50 (16 blocks)
- Δ CRPS +4.52 [+2.58, +6.87] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapml** (16 run-blocks):

- log_distance_to_nearest_well: +0.0224 [-0.0243, +0.0717]
- lineament_between_candidate_and_nearest_well: -0.0455 [-0.0930, +0.0020]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0033 [-0.0226, +0.0176]
- lineament_between_candidate_and_nearest_well: -0.0459 [-0.0752, -0.0163] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0160 [-0.0008, +0.0402]
- lineament_between_candidate_and_nearest_well: -0.0403 [-0.0697, -0.0137] *

**ik_mapml minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0064 [-0.0327, +0.0473]
- lineament_between_candidate_and_nearest_well: -0.0052 [-0.0368, +0.0257]

**ik_mapml minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0075 [-0.0417, +0.0593]
- lineament_between_candidate_and_nearest_well: -0.0357 [-0.0790, +0.0107]
