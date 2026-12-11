# Pooled scores: 4 runs, 1350 candidates

| model | Brier ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | regret/candidate ↓ |
|---|---|---|---|---|---|
| ik_mapgeo | 0.136 | 0.149 | 0.912 | 0.88 | 0.097 |
| prior | 0.194 | 0.031 | 0.468 | 0.29 | 0.156 |
| nearest | 0.176 | 0.097 | 0.785 | 0.56 | 0.144 |
| ik_mapblk (reference) | 0.135 | 0.150 | 0.912 | 0.88 | 0.097 |

**Paired vs ik_mapblk** (1350 candidates; negative = ik_mapgeo better): Δ Brier +0.0001 [-0.0003, +0.0005], Δ regret/candidate -0.0000 [-0.0009, +0.0009].

**Joint uncertainty** (connected reservoir volume per test block; CRPS in samples per trace, lower is better; 80% coverage should be near 0.80):
- ik_mapgeo: CRPS 6.18, 80% coverage 0.56 (16 blocks)
- ik_mapblk: CRPS 6.19, 80% coverage 0.56 (16 blocks)
- Δ CRPS -0.01 [-0.03, +0.00] (bootstrap over blocks)

## Thesis test (pooled)
Read `minus nearest` first (model error minus distance-only error; location effects cancel). Thesis predicts negative fault/imaging coefficients there.

**ik_mapgeo** (16 run-blocks):

- log_distance_to_nearest_well: +0.0759 [+0.0373, +0.1154] *
- lineament_between_candidate_and_nearest_well: +0.0045 [-0.0215, +0.0332]

**prior** (16 run-blocks):

- log_distance_to_nearest_well: -0.0198 [-0.0540, +0.0139]
- lineament_between_candidate_and_nearest_well: +0.0096 [-0.0101, +0.0278]

**nearest** (16 run-blocks):

- log_distance_to_nearest_well: -0.0021 [-0.0331, +0.0329]
- lineament_between_candidate_and_nearest_well: +0.0063 [-0.0140, +0.0229]

**ik_mapgeo minus nearest** (16 run-blocks):

- log_distance_to_nearest_well: +0.0780 [+0.0143, +0.1365] *
- lineament_between_candidate_and_nearest_well: -0.0018 [-0.0286, +0.0236]

**ik_mapgeo minus ik_mapblk** (16 run-blocks):

- log_distance_to_nearest_well: -0.0003 [-0.0008, +0.0001]
- lineament_between_candidate_and_nearest_well: +0.0001 [-0.0004, +0.0010]
