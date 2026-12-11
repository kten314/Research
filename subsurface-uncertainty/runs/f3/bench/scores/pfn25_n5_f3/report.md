# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.110 | 0.379 | 0.218 | 0.984 | 1.00 | 165/330 | 27.2 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (pfn25): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 24 | 0.08 | 0.00 |
| 0.1-0.2 | 43 | 0.14 | 0.00 |
| 0.2-0.3 | 59 | 0.24 | 0.00 |
| 0.3-0.4 | 37 | 0.35 | 0.00 |
| 0.4-0.5 | 55 | 0.45 | 0.09 |
| 0.5-0.6 | 37 | 0.55 | 0.57 |
| 0.6-0.7 | 29 | 0.64 | 0.86 |
| 0.7-0.8 | 25 | 0.75 | 1.00 |
| 0.8-0.9 | 21 | 0.83 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0049 [-0.0808, +0.0593]
- lineament_between_candidate_and_nearest_well: -0.0147 [-0.0585, +0.0149]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**pfn25 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1677 [+0.0174, +0.2181] *
- lineament_between_candidate_and_nearest_well: -0.0005 [-0.0494, +0.0781]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
