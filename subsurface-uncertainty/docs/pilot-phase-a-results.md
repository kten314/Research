# Label-free 2D pilot (phase A): #18 and #19 results (2026-11-30)

Companion to the design doc "Next-generation subsurface model: design draft" and `scaling-and-new-methods-results.md`. Both arms registered in `experiments/REGISTRY.md` before running; every result reported. Parihaka and F3 are now development surveys, so these are development results, not a blind test. Δ = Brier change vs block-CV kriging (`ik_mapblk`); * = 95% CI excludes 0; negative = better than kriging.

## Verdict
Both pilot arms fail Gate A. The label-free encoder learns real geological signal, but nothing built on it so far uses wells well enough to beat kriging, and the simulator teaches no transferable way of using wells.

## #18 Label-free features in wells-only kriging (fails)
- Encoder trained on raw seismic only; its features explain more thickness than hand-made attributes on F3 (out-of-block R² 0.43 vs 0.27), about the same on Parihaka (0.30 vs 0.35).
- Fitted from few wells, they overfit: Parihaka +0.119* / −0.003 / +0.032* / +0.002; F3 +0.066 / +0.023 / +0.007 / **−0.025*** at 5 / 15 / 40 / 300 wells.

## #19 Well-conditioned head trained across many tasks (fails)
Simulator v3: Volve-log layering, real wavelets and noise, planted bodies in real seismic, three look-alike units with a random target, invisible-target cases, clustered wells. Head: pairwise query-to-well attention on the #18 features.

**Seismic realism (label-free coverage check; 0.5 = indistinguishable from real):** untouched real crops 0.637, planted 0.757, pure synthetic 0.986 (12 pure variants tried; geometry, noise and reflection strength were not the cause).

| arm | Parihaka 5 / 15 / 40 / 300 wells | F3 5 / 15 / 40 / 300 wells |
|---|---|---|
| 19a simulator (pure + planted) | 0.174 (+0.035) / 0.193 (+0.103*) / 0.190 (+0.128*) / 0.211 (+0.156*) | 0.156 (−0.069) / 0.185 (−0.049) / 0.187 (−0.025) / 0.214 (+0.078) |
| 19a pure only | 0.166 (+0.027) / 0.168 (+0.078*) / 0.163 (+0.101*) / 0.173 (+0.118*) | 0.196 (−0.029) / 0.197 (−0.037) / 0.198 (−0.013) / 0.203 (+0.068) |
| 19a planted only | 0.196 (+0.056) / 0.202 (+0.112*) / 0.206 (+0.145*) / 0.212 (+0.157*) | 0.178 (−0.047) / 0.190 (−0.044) / 0.209 (−0.002) / 0.218 (+0.082) |
| 19b trained on the other survey's labels | 0.187 (+0.048) / 0.192 (+0.102*) / 0.187 (+0.126*) / 0.185 (+0.131*) | not run (lost to an environment restart) |
| 19c simulator + fine-tune on the other survey | 0.197 (+0.058) / 0.197 (+0.108*) / 0.181 (+0.119*) / 0.179 (+0.124*) | 0.258 (+0.033) / 0.286 (+0.052) / 0.275 (+0.063) / 0.271 (+0.136*) |
| kriging (`ik_mapblk`) | 0.139 / 0.090 / 0.062 / 0.055 | 0.225 / 0.234 / 0.212 / 0.135 |

## What we learned
1. **No head uses wells well.** Every head is flat or gets worse with more wells, while kriging improves steadily. None was trained beyond 60 wells or on survey-sized areas, so 300 wells across a survey is outside its training range.
2. **Target geometry, not seismic texture, is the simulator's binding gap.** Simulated targets came out mostly as narrow channels and small lobes, so even on simulated surveys wells barely helped. The pure and planted ablations perform alike despite very different seismic realism.
3. **Real labels from another survey transfer no better** (19b fails on Parihaka like 19a), so the gap is not only the simulator's.
4. **Next fixes to register:** simulated targets with realistic size and continuity (checked against the spatial correlation of real well outcomes); training with up to 300 wells on survey-sized areas; and the design's trust blend with kriging (leave-one-well-out weighting), so the model can never fall far below kriging.
