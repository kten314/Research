# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.184 | 0.590 | 0.236 | 0.862 | 0.67 | 170/273 | 44.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.238 | 0.669 | 0.230 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.240 | 0.908 | 0.76 | 271/273 | 81.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs38): Brier 0.0556, ECE 0.0663, reservoir fraction 0.035.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 16 | 0.01 | 0.12 |
| 0.1-0.2 | 17 | 0.17 | 0.00 |
| 0.2-0.3 | 24 | 0.25 | 0.00 |
| 0.3-0.4 | 46 | 0.35 | 0.02 |
| 0.4-0.5 | 31 | 0.44 | 0.10 |
| 0.5-0.6 | 67 | 0.53 | 0.24 |
| 0.6-0.7 | 37 | 0.66 | 0.49 |
| 0.7-0.8 | 19 | 0.75 | 0.79 |
| 0.8-0.9 | 15 | 0.84 | 0.73 |
| 0.9-1.0 | 1 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0433 [+0.0176, +0.0951] *
- lineament_between_candidate_and_nearest_well: -0.0005 [-0.0293, +0.0171]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0095 [+0.0007, +0.0158] *
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0035, +0.0045]

**ccs38 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0338 [+0.0049, +0.0915] *
- lineament_between_candidate_and_nearest_well: -0.0017 [-0.0300, +0.0147]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
