# Pooled scores: 4 runs, 1131 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_maprecal | 0.107 | 0.065 | 0.905 | 0.72 | 0.083 |
| prior | 0.192 | 0.088 | 0.515 | 0.15 | 0.147 |
| nearest | 0.189 | 0.084 | 0.592 | 0.30 | 0.147 |
| ik_mapblk (reference) | 0.090 | 0.085 | 0.942 | 0.84 | 0.062 |

**Paired vs ik_mapblk** (1131 candidates; negative = ik_maprecal better): Δ Brier +0.0175 [-0.0042, +0.0427], Δ regret/candidate +0.0210 [-0.0005, +0.0541].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_maprecal: CRPS 4.21, 80% coverage 0.69 (16 blocks)
- ik_mapblk: CRPS 3.67, 80% coverage 0.44 (16 blocks)
- Δ CRPS +0.55 [-0.16, +1.35] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_maprecal** (16 run-blocks):

- log_distance_to_nearest_well: +0.0209 [-0.0082, +0.0479]
- lineament_between_candidate_and_nearest_well: -0.0262 [-0.0508, -0.0001] *

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0021 [-0.0564, +0.0324]
- lineament_between_candidate_and_nearest_well: -0.0471 [-0.0895, -0.0023] *

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0502, +0.0358]
- lineament_between_candidate_and_nearest_well: -0.0476 [-0.0903, -0.0029] *

**ik_maprecal minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0191 [-0.0019, +0.0490]
- lineament_between_candidate_and_nearest_well: +0.0215 [-0.0151, +0.0654]

**ik_maprecal minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: +0.0090 [-0.0004, +0.0219]
- lineament_between_candidate_and_nearest_well: -0.0082 [-0.0196, -0.0003] *
