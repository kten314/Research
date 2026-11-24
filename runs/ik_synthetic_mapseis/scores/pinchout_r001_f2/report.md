# Scores, fold 2

Success rule: ≥ 10 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 256]. Drill if P > C/V = 0.40. Conditioning wells: 16 (cross_fault).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapseis | 0.198 | 1.938 | 0.203 | 0.737 | 0.77 | 7/64 | 8.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.229 | 0.650 | 0.141 | 0.500 | 0.00 | 64/64 | 18.0 | constant = well success rate |
| nearest | 0.137 | 0.457 | 0.202 | 0.766 | 1.00 | 13/64 | 3.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 19/64 | 0.0 | truth |

Candidates 64, base rate 0.30, oracle payoff 11.4.

Voxel level (ik_mapseis): Brier 0.0306, ECE 0.0308, reservoir fraction 0.021.

Reliability (ik_mapseis):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 52 | 0.01 | 0.19 |
| 0.1-0.2 | 3 | 0.17 | 0.33 |
| 0.2-0.3 | 1 | 0.25 | 1.00 |
| 0.3-0.4 | 1 | 0.38 | 1.00 |
| 0.4-0.5 | 2 | 0.44 | 1.00 |
| 0.6-0.7 | 2 | 0.66 | 0.50 |
| 0.9-1.0 | 3 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapseis** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0960 [-0.1404, +0.0822]
- fault_between_candidate_and_nearest_well: -0.0279 [-0.0619, +0.0792]
- imaging_damage: +0.0674 [-0.1604, +0.3125]
- lineament_between_candidate_and_nearest_well: +0.0107 [-0.0211, +0.0674]

**nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0229 [+0.0126, +0.0439] *
- fault_between_candidate_and_nearest_well: +0.0353 [-0.0196, +0.1677]
- imaging_damage: +0.0330 [-0.0353, +0.0662]
- lineament_between_candidate_and_nearest_well: +0.0398 [-0.0188, +0.1027]

**ik_mapseis minus nearest** (64 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1189 [-0.1670, +0.0513]
- fault_between_candidate_and_nearest_well: -0.0632 [-0.0950, +0.0196]
- imaging_damage: +0.0345 [-0.1438, +0.2942]
- lineament_between_candidate_and_nearest_well: -0.0290 [-0.0464, +0.0157]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
