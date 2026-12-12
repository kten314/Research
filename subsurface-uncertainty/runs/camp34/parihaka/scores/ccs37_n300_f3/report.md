# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.093 | 0.424 | 0.071 | 0.945 | 0.85 | 115/302 | 19.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.240 | 0.673 | 0.205 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.210 | 0.613 | 0.293 | 0.851 | 0.83 | 270/302 | 76.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs37): Brier 0.0536, ECE 0.0547, reservoir fraction 0.036.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 150 | 0.01 | 0.00 |
| 0.1-0.2 | 14 | 0.16 | 0.07 |
| 0.2-0.3 | 10 | 0.25 | 0.20 |
| 0.3-0.4 | 13 | 0.34 | 0.23 |
| 0.4-0.5 | 6 | 0.44 | 0.17 |
| 0.5-0.6 | 14 | 0.54 | 0.29 |
| 0.6-0.7 | 15 | 0.65 | 0.53 |
| 0.7-0.8 | 6 | 0.75 | 0.33 |
| 0.8-0.9 | 25 | 0.84 | 0.80 |
| 0.9-1.0 | 49 | 0.98 | 0.84 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0087 [-0.0505, +0.0911]
- lineament_between_candidate_and_nearest_well: -0.0002 [-0.0312, +0.0283]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0244 [+0.0184, +0.0385] *
- lineament_between_candidate_and_nearest_well: -0.0035 [-0.0105, +0.0041]

**ccs37 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0331 [-0.0788, +0.0537]
- lineament_between_candidate_and_nearest_well: +0.0033 [-0.0207, +0.0264]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
