# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.122 | 0.468 | 0.075 | 0.884 | 0.70 | 82/302 | 26.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.275 | 0.744 | 0.278 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.268 | 0.730 | 0.271 | 0.598 | 0.57 | 301/302 | 87.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (cck35): Brier 0.0620, ECE 0.0673, reservoir fraction 0.036.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 162 | 0.02 | 0.05 |
| 0.1-0.2 | 27 | 0.14 | 0.22 |
| 0.2-0.3 | 13 | 0.25 | 0.15 |
| 0.3-0.4 | 18 | 0.35 | 0.56 |
| 0.4-0.5 | 12 | 0.44 | 0.67 |
| 0.5-0.6 | 19 | 0.54 | 0.58 |
| 0.6-0.7 | 6 | 0.65 | 0.50 |
| 0.7-0.8 | 7 | 0.75 | 0.43 |
| 0.8-0.9 | 19 | 0.84 | 0.68 |
| 0.9-1.0 | 19 | 0.97 | 0.95 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0399 [-0.1064, +0.0818]
- lineament_between_candidate_and_nearest_well: -0.0162 [-0.0399, +0.0035]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0228 [+0.0101, +0.0313] *
- lineament_between_candidate_and_nearest_well: -0.0042 [-0.0058, -0.0013] *

**cck35 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0627 [-0.1338, +0.0540]
- lineament_between_candidate_and_nearest_well: -0.0119 [-0.0386, +0.0092]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
