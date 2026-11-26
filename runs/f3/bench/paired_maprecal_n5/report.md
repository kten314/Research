# Pooled scores: 4 runs, 1350 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_maprecal | 0.229 | 0.189 | 0.581 | 0.34 | 0.241 |
| prior | 0.199 | 0.079 | 0.501 | 0.32 | 0.156 |
| nearest | 0.195 | 0.136 | 0.718 | 0.32 | 0.157 |
| ik_mapblk (reference) | 0.225 | 0.236 | 0.763 | 0.68 | 0.185 |

**Paired vs ik_mapblk** (1350 candidates; negative = ik_maprecal better): Δ Brier +0.0044 [-0.0805, +0.0840], Δ regret/candidate +0.0569 [-0.0280, +0.1449].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_maprecal: CRPS 12.78, 80% coverage 0.38 (16 blocks)
- ik_mapblk: CRPS 13.03, 80% coverage 0.12 (16 blocks)
- Δ CRPS -0.25 [-2.32, +1.89] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_maprecal** (16 run-blocks):

- log_distance_to_nearest_well: +0.0084 [-0.0257, +0.0542]
- lineament_between_candidate_and_nearest_well: +0.0067 [-0.0098, +0.0246]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0879 [-0.1347, -0.0309] *
- lineament_between_candidate_and_nearest_well: +0.0062 [-0.0511, +0.0610]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0777 [-0.1195, -0.0254] *
- lineament_between_candidate_and_nearest_well: +0.0069 [-0.0465, +0.0585]

**ik_maprecal minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0861 [+0.0315, +0.1374] *
- lineament_between_candidate_and_nearest_well: -0.0002 [-0.0431, +0.0459]

**ik_maprecal minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0465 [-0.0973, +0.0121]
- lineament_between_candidate_and_nearest_well: +0.0118 [-0.0292, +0.0839]
