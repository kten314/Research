# Parihaka audit

Volume (inline, crossline, time) = (782, 590, 1006); evaluation window samples [320, 600]; split hash `4e8401c2d5e15e8f`.

## Check these first
- axis_order=auto: shape (1006, 782, 590) -> treated axis 0 (longest) as time, axis 1 as inline, axis 2 as crossline. CHECK THIS on a section plot.
- Seismic maps and amplitude statistics reused from /mnt/user-data/uploads/phase1/audit_parihaka_full (same volume and window).
- Labels are 1-based; class i in the config = label value i+1.
- Only 0 blocks have both reservoir and a high-discontinuity flag: the thesis test (does uncertainty track discontinuities?) has little data on this volume.

## Amplitude health
dtype float32; non-finite 0.00e+00; zeros 0.000; at |max| 5.00e-07 (clipping if this is large); p1/p50/p99 = -1.07e+03 / 0.486 / 1.08e+03.

## Classes
| value | class | fraction | first–last sample | RMS amp | role |
|---|---|---|---|---|---|
| 1 | Basement/Other | 0.150 | 711–1005 | 213 |  |
| 2 | Slope Mudstone A | 0.422 | 107–996 | 380 |  |
| 3 | Mass Transport Deposit | 0.041 | 566–848 | 469 |  |
| 4 | Slope Mudstone B | 0.288 | 0–754 | 453 |  |
| 5 | Slope Valley | 0.010 | 334–581 | 655 | sand-prone |
| 6 | Submarine Canyon System | 0.089 | 107–754 | 372 |  |

See `class_profile.png` to pick the evaluation window.

## Reservoir thickness (samples, within window)
Reservoir classes: Slope Valley.

Traces with any reservoir: 49.36%.

Total per trace (given any): {'10': 6.0, '25': 11.0, '50': 19.0, '75': 26.0, '90': 37.0}

Longest continuous run (given any): {'10': 6.0, '25': 10.0, '50': 16.0, '75': 21.0, '90': 28.0}

## Success base rate on the candidate lattice (21 connected bodies)
| A (min footprint, traces) | H=5 | H=10 | H=15 | H=20 | H=25 | H=40 |
|---|---|---|---|---|---|---|
| 1 | 0.48 | 0.39 | 0.33 | 0.24 | 0.15 | 0.04 |
| 25 | 0.48 | 0.39 | 0.33 | 0.24 | 0.15 | 0.04 |
| 100 | 0.48 | 0.39 | 0.33 | 0.24 | 0.15 | 0.04 |
| 400 | 0.48 | 0.39 | 0.33 | 0.24 | 0.15 | 0.04 |

Selected H=20, A=25 gives base rate **0.24** (target 0.20–0.50).

High-discontinuity = top quartile of blocks by fraction of traces on sharp lineaments (95th-percentile-over-depth local coherence contrast above the volume's 90th percentile; see `lineament_map.png`). These are the blocks that test the thesis.

## Holdout blocks
| block | fold | reservoir fraction | traces with ≥H | has reservoir | lineament fraction | high-disc. | candidates | base rate |
|---|---|---|---|---|---|---|---|---|
| B00 | 2 | 0.031 | 0.17 | yes | 0.056 |  | 70 | 0.20 |
| B01 | 3 | 0.001 | 0.00 |  | 0.090 |  | 80 | 0.00 |
| B02 | 3 | 0.000 | 0.00 |  | 0.215 | yes | 70 | 0.00 |
| B03 | 0 | 0.000 | 0.00 |  | 0.085 |  | 70 | 0.00 |
| B10 | 1 | 0.108 | 0.87 | yes | 0.039 |  | 70 | 0.94 |
| B11 | 1 | 0.036 | 0.03 |  | 0.037 |  | 80 | 0.05 |
| B12 | 1 | 0.002 | 0.00 |  | 0.162 | yes | 70 | 0.00 |
| B13 | 2 | 0.000 | 0.00 |  | 0.158 | yes | 70 | 0.00 |
| B20 | 0 | 0.120 | 0.94 | yes | 0.093 |  | 63 | 0.92 |
| B21 | 3 | 0.065 | 0.34 | yes | 0.031 |  | 72 | 0.38 |
| B22 | 2 | 0.012 | 0.00 |  | 0.075 |  | 63 | 0.00 |
| B23 | 0 | 0.000 | 0.00 |  | 0.213 | yes | 63 | 0.00 |
| B30 | 2 | 0.098 | 0.76 | yes | 0.085 |  | 70 | 0.76 |
| B31 | 3 | 0.078 | 0.69 | yes | 0.040 |  | 80 | 0.69 |
| B32 | 0 | 0.021 | 0.01 |  | 0.087 |  | 70 | 0.00 |
| B33 | 1 | 0.000 | 0.00 |  | 0.134 |  | 70 | 0.00 |

## Folds (stratified on reservoir presence and discontinuity)
| fold | blocks | with reservoir | high-disc. | both | candidates | base rate |
|---|---|---|---|---|---|---|
| 0 | 4 | 1 | 1 | 0 | 266 | 0.22 |
| 1 | 4 | 1 | 1 | 0 | 290 | 0.24 |
| 2 | 4 | 2 | 1 | 0 | 273 | 0.25 |
| 3 | 4 | 2 | 1 | 0 | 302 | 0.27 |

Plots: `class_profile.png`, `sand_map.png`, `discontinuity_map.png`, `lineament_map.png`, `base_rate.png`. Split frozen in `split.json`.
