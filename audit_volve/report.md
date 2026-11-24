# Volve well-log audit

50 LAS files read from `/tmp/volve_all`, 0 failed to parse, 19 distinct wells. Cutoffs: VSH ≤ 0.5, PHI ≥ 0.1 (ASSUMPTION).

Not read (non-LAS): .dat ×1, .pdf ×2, .txt ×2. DLIS files may hold curves missing from LAS; convert with `dlisio` if a well comes up short.

## Wells usable as net-reservoir truth: 12 of 19 (+6 partial)

Truth quality: `SAND_FLAG (Equinor)` is Equinor's own net-sand call (Hugin: PHIF > 0.10 and VSH < 0.50, per the Volve CPI reports). `VSH+PHI` uses the same cutoffs (98.9% agreement with SAND_FLAG). **Partial** wells rely on a gamma-ray index (≤ gr_index_max; ~80% agreement with SAND_FLAG) or on curves on another basis (clay volume / total porosity, which overstate net); use them for net-to-gross with wide error bars, not as hard truth.

| well | files | GR | RHOB | NPHI | DT | PHI | VSH | SW | PERM | TVD | SANDFLAG | truth | method | interval | net MD | N/G | net TVD | TVD from |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 15/9-19A | 1 |  |  |  |  | x | x | x | x |  | x | yes | SAND_FLAG (Equinor) | tops | 86.1 | 0.877 | 77.6 | picks |
| 15/9-19BT2 | 2 |  |  |  |  | x | x | x | x |  | x | yes | SAND_FLAG (Equinor) | tops | 127.4 | 0.892 | 112.2 | picks |
| 15/9-19SR | 1 |  |  |  | x | x | x | x | x |  | x | yes | SAND_FLAG (Equinor) | tops | 23.2 | 0.974 | 17.8 | picks |
| 15/9-F-1 | 2 | x | x | x | x | x | x | x | x |  | x | yes | target absent (picks) | target absent | 0.0 | 0.0 | 0.0 | picks |
| 15/9-F-11 | 1 | x |  |  |  |  |  |  |  |  |  | no |  |  |  |  |  |  |
| 15/9-F-11A | 2 | x | x | x | x | x | x | x | x |  | x | yes | SAND_FLAG (Equinor) | tops | 92.6 | 0.861 | 70.9 | picks |
| 15/9-F-11B | 2 | x | x | x |  | x | x | x | x |  | x | yes | SAND_FLAG (Equinor) | tops | 448.8 | 0.646 | 192.7 | picks |
| 15/9-F-11T2 | 2 | x | x | x | x | x | x | x | x |  | x | yes | SAND_FLAG (Equinor) | tops | 84.4 | 0.808 | 81.9 | picks |
| 15/9-F-12 | 3 | x | x | x | x | x | x | x | x |  | x | yes | SAND_FLAG (Equinor) | tops | 129.5 | 0.839 | 76.6 | picks |
| 15/9-F-14 | 4 | x |  |  |  |  |  |  | x |  |  | partial | GR-index only | tops | 50.7 | 0.281 | 16.3 | picks |
| 15/9-F-15A | 3 | x |  |  |  |  |  |  | x |  |  | partial | GR-index only | tops | 23.0 | 0.674 | 15.1 | picks |
| 15/9-F-15B | 2 | x |  |  |  |  |  |  | x |  |  | partial | GR-index only | tops | 2.1 | 0.7 | 1.4 | picks |
| 15/9-F-15C | 3 | x |  |  |  |  |  |  | x | x |  | partial | GR-index only | tops | 22.9 | 0.909 | 21.1 | log |
| 15/9-F-15D | 2 | x | x | x |  | x | x | x | x |  | x | yes | SAND_FLAG (Equinor) | tops | 889.3 | 0.747 | 225.7 | picks |
| 15/9-F-1A | 2 | x | x | x | x | x | x | x | x |  | x | yes | SAND_FLAG (Equinor) | tops | 101.3 | 0.454 | 70.1 | picks |
| 15/9-F-1B | 2 | x | x | x | x | x | x | x | x |  | x | yes | SAND_FLAG (Equinor) | tops | 53.3 | 0.905 | 52.4 | picks |
| 15/9-F-1C | 2 | x | x | x |  | x | x | x | x |  | x | yes | SAND_FLAG (Equinor) | tops | 310.7 | 0.731 | 75.2 | picks |
| 15/9-F-4 | 10 | x | x |  |  | x | x | x | x | x |  | partial | VCL+PHIT (other basis) | tops | 170.1 | 0.976 | 99.9 | picks |
| 15/9-F-5 | 4 | x |  |  |  |  |  |  | x |  |  | partial | GR-index only | tops | 82.8 | 0.861 | 49.6 | picks |

Net thickness in MD overstates true thickness in deviated wells; prefer TVD where present.
