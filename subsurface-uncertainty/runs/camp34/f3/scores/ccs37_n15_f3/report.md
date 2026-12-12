# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.159 | 0.466 | 0.251 | 0.956 | 1.00 | 200/330 | 42.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.237 | 0.668 | 0.173 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.173 | 0.818 | 0.56 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs37): Brier 0.0808, ECE 0.0741, reservoir fraction 0.101.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 10 | 0.04 | 0.00 |
| 0.1-0.2 | 53 | 0.16 | 0.00 |
| 0.2-0.3 | 32 | 0.25 | 0.00 |
| 0.3-0.4 | 35 | 0.34 | 0.03 |
| 0.4-0.5 | 14 | 0.44 | 0.00 |
| 0.5-0.6 | 37 | 0.53 | 0.14 |
| 0.6-0.7 | 39 | 0.65 | 0.18 |
| 0.7-0.8 | 18 | 0.75 | 0.22 |
| 0.8-0.9 | 24 | 0.84 | 0.58 |
| 0.9-1.0 | 68 | 0.98 | 0.97 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0229 [-0.0630, +0.1070]
- lineament_between_candidate_and_nearest_well: +0.0198 [-0.0010, +0.0283]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0016 [-0.0300, +0.0181]
- lineament_between_candidate_and_nearest_well: +0.0041 [+0.0013, +0.0350] *

**ccs37 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0213 [-0.0811, +0.1287]
- lineament_between_candidate_and_nearest_well: +0.0157 [-0.0174, +0.0267]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
