# Parihaka audit

Volume (inline, crossline, time) = (601, 901, 255); evaluation window samples [0, 255]; split hash `c306d22f0d28d145`.

## Check these first
- Labels are 0-based; class i in the config = label value i+0.
- Only 3 blocks have both reservoir and a high-discontinuity flag: the thesis test (does uncertainty track discontinuities?) has little data on this volume.

## Amplitude health
dtype float32; non-finite 0.00e+00; zeros 0.004; at |max| 3.00e-03 (clipping if this is large); p1/p50/p99 = -0.654 / 0.00761 / 0.573.

## Classes
| value | class | fraction | first–last sample | RMS amp | role |
|---|---|---|---|---|---|
| 0 | Upper North Sea | 0.249 | 0–109 | 0.177 |  |
| 1 | Middle North Sea | 0.109 | 1–159 | 0.283 |  |
| 2 | Lower North Sea | 0.496 | 15–254 | 0.176 |  |
| 3 | Rijnland/Chalk | 0.064 | 65–254 | 0.352 |  |
| 4 | Scruff | 0.063 | 118–254 | 0.26 | sand-prone |
| 5 | Zechstein | 0.019 | 129–254 | 0.203 |  |

See `class_profile.png` to pick the evaluation window.

## Reservoir thickness (samples, within window)
Reservoir classes: Scruff.

Traces with any reservoir: 39.82%.

Total per trace (given any): {'10': 7.0, '25': 14.0, '50': 31.0, '75': 63.0, '90': 92.0}

Longest continuous run (given any): {'10': 7.0, '25': 14.0, '50': 31.0, '75': 63.0, '90': 92.0}

## Success base rate on the candidate lattice (102 connected bodies)
| A (min footprint, traces) | H=5 | H=10 | H=15 | H=20 | H=25 | H=40 |
|---|---|---|---|---|---|---|
| 1 | 0.39 | 0.34 | 0.30 | 0.26 | 0.24 | 0.16 |
| 25 | 0.39 | 0.34 | 0.30 | 0.26 | 0.24 | 0.16 |
| 100 | 0.39 | 0.34 | 0.30 | 0.26 | 0.24 | 0.16 |
| 400 | 0.39 | 0.34 | 0.30 | 0.26 | 0.24 | 0.16 |

Selected H=20, A=25 gives base rate **0.26** (target 0.20–0.50).

High-discontinuity = top quartile of blocks by fraction of traces on sharp lineaments (95th-percentile-over-depth local coherence contrast above the volume's 90th percentile; see `lineament_map.png`). These are the blocks that test the thesis.

## Holdout blocks
| block | fold | reservoir fraction | traces with ≥H | has reservoir | lineament fraction | high-disc. | candidates | base rate |
|---|---|---|---|---|---|---|---|---|
| B00 | 3 | 0.359 | 1.00 | yes | 0.068 |  | 77 | 1.00 |
| B01 | 1 | 0.167 | 0.72 | yes | 0.066 |  | 77 | 0.75 |
| B02 | 1 | 0.028 | 0.17 | yes | 0.121 |  | 84 | 0.15 |
| B03 | 1 | 0.037 | 0.21 | yes | 0.156 | yes | 77 | 0.21 |
| B10 | 2 | 0.207 | 0.92 | yes | 0.040 |  | 88 | 0.92 |
| B11 | 0 | 0.078 | 0.49 | yes | 0.046 |  | 88 | 0.53 |
| B12 | 0 | 0.040 | 0.19 | yes | 0.229 | yes | 96 | 0.21 |
| B13 | 3 | 0.004 | 0.01 |  | 0.083 |  | 88 | 0.00 |
| B20 | 3 | 0.041 | 0.25 | yes | 0.038 |  | 77 | 0.26 |
| B21 | 0 | 0.030 | 0.13 | yes | 0.064 |  | 77 | 0.14 |
| B22 | 2 | 0.018 | 0.09 | yes | 0.152 | yes | 84 | 0.08 |
| B23 | 0 | 0.000 | 0.00 |  | 0.094 |  | 77 | 0.00 |
| B30 | 3 | 0.000 | 0.00 |  | 0.044 |  | 88 | 0.00 |
| B31 | 2 | 0.000 | 0.00 |  | 0.035 |  | 88 | 0.00 |
| B32 | 1 | 0.000 | 0.00 |  | 0.093 |  | 96 | 0.00 |
| B33 | 2 | 0.000 | 0.00 |  | 0.269 | yes | 88 | 0.00 |

## Folds (stratified on reservoir presence and discontinuity)
| fold | blocks | with reservoir | high-disc. | both | candidates | base rate |
|---|---|---|---|---|---|---|
| 0 | 4 | 3 | 1 | 1 | 338 | 0.23 |
| 1 | 4 | 3 | 1 | 1 | 334 | 0.26 |
| 2 | 4 | 2 | 2 | 1 | 348 | 0.25 |
| 3 | 4 | 2 | 0 | 0 | 330 | 0.29 |

Plots: `class_profile.png`, `sand_map.png`, `discontinuity_map.png`, `lineament_map.png`, `base_rate.png`. Split frozen in `split.json`.
