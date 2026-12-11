# Parihaka audit

Volume (inline, crossline, time) = (196, 590, 1006); evaluation window samples [320, 600]; split hash `5e618626c1198a83`.

## Check these first
- axis_order=auto: shape (196, 590, 1006) -> treated axis 2 (longest) as time, axis 0 as inline, axis 1 as crossline. CHECK THIS on a section plot.
- Labels are 0-based; class i in the config = label value i+0.
- Blocks ['B00', 'B01', 'B02', 'B03', 'B10', 'B11', 'B12', 'B13', 'B20', 'B21', 'B22', 'B23', 'B30', 'B31', 'B32', 'B33'] are not wider than 2x buffer; reduce grid or buffer.
- Only 1 blocks have both reservoir and a high-discontinuity flag: the thesis test (does uncertainty track discontinuities?) has little data on this volume.

## Amplitude health
dtype float32; non-finite 0.00e+00; zeros 0.000; at |max| 5.00e-07 (clipping if this is large); p1/p50/p99 = -1.07e+03 / 1.11 / 1.08e+03.

## Classes
| value | class | fraction | first–last sample | RMS amp | role |
|---|---|---|---|---|---|
| 0 | Basement/Other | 0.150 | 711–1005 | 213 |  |
| 1 | Slope Mudstone A | 0.421 | 107–996 | 380 |  |
| 2 | Mass Transport Deposit | 0.041 | 566–848 | 469 |  |
| 3 | Slope Mudstone B | 0.287 | 0–754 | 453 |  |
| 4 | Slope Valley | 0.010 | 334–581 | 655 | sand-prone |
| 5 | Submarine Canyon System | 0.090 | 107–754 | 373 |  |

See `class_profile.png` to pick the evaluation window.

## Reservoir thickness (samples, within window)
Reservoir classes: Slope Valley.

Traces with any reservoir: 49.27%.

Total per trace (given any): {'10': 6.0, '25': 11.0, '50': 19.0, '75': 26.0, '90': 37.0}

Longest continuous run (given any): {'10': 6.0, '25': 10.0, '50': 16.0, '75': 21.0, '90': 28.0}

## Success base rate on the candidate lattice (11 connected bodies)
| A (min footprint, traces) | H=5 | H=10 | H=20 | H=40 |
|---|---|---|---|---|
| 1 | 0.48 | 0.39 | 0.26 | 0.03 |
| 25 | 0.48 | 0.39 | 0.26 | 0.03 |
| 100 | 0.48 | 0.39 | 0.26 | 0.03 |
| 400 | 0.48 | 0.39 | 0.26 | 0.03 |

Selected H=10, A=25 gives base rate **0.39** (target 0.20–0.50).

High-discontinuity = top quartile of blocks by fraction of traces on sharp lineaments (local coherence contrast above the volume's 98th percentile). These are the blocks that test the thesis.

## Holdout blocks
| block | fold | reservoir fraction | traces with ≥H | has reservoir | lineament fraction | high-disc. | candidates | base rate |
|---|---|---|---|---|---|---|---|---|
| B00 | 1 | 0.031 | 0.41 | yes | 0.026 |  | 14 | 0.29 |
| B01 | 2 | 0.001 | 0.00 |  | 0.034 | yes | 16 | 0.00 |
| B02 | 3 | 0.000 | 0.00 |  | 0.034 | yes | 14 | 0.00 |
| B03 | 2 | 0.000 | 0.00 |  | 0.010 |  | 14 | 0.00 |
| B10 | 2 | 0.108 | 1.00 | yes | 0.010 |  | 21 | 1.00 |
| B11 | 2 | 0.036 | 0.53 | yes | 0.013 |  | 24 | 0.46 |
| B12 | 0 | 0.002 | 0.00 |  | 0.026 |  | 21 | 0.00 |
| B13 | 1 | 0.000 | 0.00 |  | 0.009 |  | 21 | 0.00 |
| B20 | 1 | 0.120 | 1.00 | yes | 0.011 |  | 14 | 1.00 |
| B21 | 3 | 0.065 | 0.99 | yes | 0.005 |  | 16 | 1.00 |
| B22 | 0 | 0.012 | 0.06 | yes | 0.018 |  | 14 | 0.00 |
| B23 | 1 | 0.000 | 0.00 |  | 0.031 | yes | 14 | 0.00 |
| B30 | 3 | 0.098 | 1.00 | yes | 0.027 |  | 21 | 1.00 |
| B31 | 0 | 0.078 | 1.00 | yes | 0.007 |  | 24 | 1.00 |
| B32 | 0 | 0.021 | 0.22 | yes | 0.032 | yes | 21 | 0.14 |
| B33 | 3 | 0.000 | 0.00 |  | 0.029 |  | 21 | 0.00 |

## Folds (stratified on reservoir presence and discontinuity)
| fold | blocks | with reservoir | high-disc. | both | candidates | base rate |
|---|---|---|---|---|---|---|
| 0 | 4 | 3 | 1 | 1 | 80 | 0.34 |
| 1 | 4 | 2 | 1 | 0 | 63 | 0.29 |
| 2 | 4 | 2 | 1 | 0 | 75 | 0.43 |
| 3 | 4 | 2 | 1 | 0 | 72 | 0.51 |

Plots: `class_profile.png`, `sand_map.png`, `discontinuity_map.png`, `base_rate.png`. Split frozen in `split.json`.
