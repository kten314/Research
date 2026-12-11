# Scaling curves and new methods vs kriging (2026-11-26 to 12-06)

Companion to `decision-spec.md` (v1.0). All experiments pre-registered in `experiments/REGISTRY.md` (#9–#31) before touching test folds; every point reported. 95% CIs by paired block bootstrap; Δ < 0 = new method better.

**Parihaka** (split-v1, 1,131 test candidates over 4 folds): reference = block-CV map benchmark (`ik_mapblk`: Brier 0.139 / 0.090 / 0.062 / 0.055 at 5 / 15 / 40 / 300 wells).
**F3 Netherlands** (second dataset, see the end): split c306d22f0d28d145, 1,350 candidates; `ik_mapblk` Brier 0.225 / 0.234 / 0.212 / 0.135, constant prior 0.199.

## Status (2026-12-06, evening)
#9–#29 done. Milestone B is complete: B1 (#20, wells only) and B2′ (#23, wells + label-free seismic) pass their gates; B2′ uses no labels and is significantly better than kriging at every well count on F3, and ties kriging on Parihaka (#24: little headroom there). #25 (thin-sheet prior) and #27 (test-time adaptation) did not close the Parihaka gap. **Milestone C1, the diffusion generator of joint realizations, failed its synthetic gate four times (#26, #28, #29, #31), always or mostly on 40-well coverage; the line has ended. An exploratory real-data run of the #26 model (#30) beat kriging on F3 block volumes by 23% (significant) and was somewhat worse on Parihaka.** Two independently trained models beat a kriging-style Gaussian simulation on block-volume CRPS in every synthetic test set, but are consistently a little too wide at 40 wells; post-hoc spread controls trade accuracy for coverage. Both surveys are development surveys: all results are development evidence, not a blind test.

## #26 / #28 / #29 / #31 C1 — conditional diffusion generator — fails its synthetic gate four times; the C1 line ends
A 10.3 M-parameter UNet trained only on simulated thickness maps (prior v6, 64 × 64 grid), conditioned on the encoder's success map (B2′), the wells (honoured exactly) and the 8 label-free seismic feature maps. Gate before any real data: on fresh simulated tasks at 40 and 300 wells, block-volume interval coverage 0.75–0.85, CRPS below Gaussian conditional simulation, Brier not more than 0.005 above the encoder; wells honoured.

| run | 40 wells: CRPS gen / sim, coverage | 300 wells: CRPS gen / sim, coverage | gate |
|---|---|---|---|
| #26 (gen as trained) | 19.2 / 20.3, 0.89 | **6.0 / 8.3**, 0.84 (Brier 0.037 vs encoder 0.048) | fail: 40-well coverage |
| #28 (starting-noise scale; tuned value = unchanged) | 26.1 / 27.1, 0.858 | 6.3 / 7.5, 0.840 | fail: 40-well coverage (by 0.008) |
| #29 (classifier-free guidance, w = 1.5 after a fine-tune) | 20.1 / 18.8, 0.839 | 10.5 / 9.6, 0.815 | fail: CRPS (both), 40-well Brier |
| #31 (retrained from scratch with guidance built in; tuned w = 1) | 18.7 / 20.4, 0.876 | 8.7 / 9.4, 0.812 | fail: 40-well coverage |

- The generator as first trained is the most accurate: it beats the simulation on CRPS at 40 and 300 wells in all three of its synthetic sets and beats its own encoder's Brier at 300 wells, but is slightly over-dispersed at 40 wells. The simulation is under-dispersed (coverage 0.60–0.74).
- Scaling the starting noise (#28) does not narrow the ensemble; any value below 1 is much worse. Guidance (#29) does control the spread (coverage into band), but the condition-dropout fine-tune it needs cost more accuracy than guidance recovered.
- Coverage measure: #28 found that the percentile-interval estimator averages 0.71, not 0.80, for a calibrated 16-member ensemble of continuous values; on these block volumes (many tied at zero) it agrees with the exact PIT-based measure to within ~0.02, so earlier coverage numbers stand.
- Not run (per the registrations): the real-data evaluation and Gate C1. The registered fallback (sampling the encoder location by location) needs a thickness model before it can be scored on block volume.

## #30 C1 on real data — EXPLORATORY (its synthetic gate failed) — beats kriging on F3 block volumes
Run with your agreement as a clearly labelled exploratory test: the #26 generator, unchanged, through the registered real evaluation (realizations become volumes exactly as kriging's do; only the thickness model differs). Not evidence for C1.

| | F3 | Parihaka |
|---|---|---|
| Block-volume CRPS, pooled (64 blocks): C1 vs kriging | **7.78 vs 10.08, Δ −2.30 [−3.88, −0.85]** (−23%) | 3.92 vs 3.25, Δ +0.67 [−0.03, +1.40] |
| By count (5 / 15 / 40 / 300 wells), Δ CRPS | −2.98 / −2.80 / **−2.21** / −1.21 | +1.08 / +0.55 / +0.37 / **+0.67** |
| Per-candidate Brier vs kriging | better at 15 / 40 / 300 (sig.) | worse at 300 (+0.023, sig.) |
| Per-candidate Brier vs its encoder B2′ | **worse** at 40 / 300 (+0.032, +0.012) | no significant difference |

- First real-data gain in joint uncertainty: on F3 the generator's block-volume distributions score 23% better than kriging realizations. On Parihaka it is somewhat worse (significant only at 300 wells).
- Costs: it loses per-candidate accuracy against its own encoder on F3, and real 80% block coverage is low for both methods (0.3–0.6).
- The #27 label-mismatch lead is not supported (C1 does not close Parihaka's per-candidate gap).
- #31 (C1 retrained from scratch with guidance built in) failed its synthetic gate on the same 40-well coverage criterion, so there is no confirmatory real-data test; the F3 result stays exploratory.

## #27 Test-time adaptation of B2′ on Parihaka — fails
Rescaling and recalibrating B2′ on each survey's own block-CV wells made it worse; stacking with kriging ties kriging on Parihaka but hurts on F3. The Parihaka gap is a sharpness gap that the survey's wells cannot repair.

## #25 C0 — thin-sheet prior (v6) and retrained encoder B2″ — fails Gate C0; hypothesis rejected
Tested the #24 lead: Parihaka's successful wells are thin (median net/H 1.2–1.4) and sat in the upper tail of prior v4. Prior v6 adds a thin extensive sheet family (25% of maps); its predictive check passed. B2″ = the #23 recipe on prior v6; its learning check passed (informative-feature tasks: 0.084 vs B1 0.115 at 40 wells, 0.063 vs 0.081 at 300).

| survey, wells | B2″ Brier | Δ vs `ik_mapblk` [95% CI] | Δ vs B2′ [95% CI] |
|---|---|---|---|
| Parihaka, 5 | 0.124 | −0.015 [−0.056, +0.019] | −0.005 [−0.019, +0.006] |
| Parihaka, 15 | 0.115 | +0.025 [−0.0002, +0.060] | +0.001 [−0.021, +0.022] |
| Parihaka, 40 | 0.075 | +0.014 [−0.006, +0.039] | −0.004 [−0.018, +0.010] |
| Parihaka, 300 | 0.072 | +0.017 [−0.002, +0.042] | −0.003 [−0.008, +0.003] |
| F3, 5 | 0.136 | **−0.089 [−0.182, −0.020]** | +0.008 [−0.004, +0.019] |
| F3, 15 | 0.114 | **−0.120 [−0.220, −0.030]** | +0.010 [−0.007, +0.024] |
| F3, 40 | 0.097 | **−0.115 [−0.205, −0.037]** | +0.009 [−0.001, +0.019] |
| F3, 300 | 0.069 | **−0.066 [−0.114, −0.020]** | **+0.006 [+0.001, +0.011]** (worse) |

- Gate: (a) no significant loss vs kriging — pass (Parihaka 15 wells narrowly); (b) F3 not worse than B2′ — **fails** at 300 wells; (c) hypothesis — **fails**: the Parihaka 300-well gap moved only from +0.019 to +0.017 (needed ≤ +0.0095), and the excess error on true successes grew 21% (needed −30%).
- Reading: making thin successful wells typical under the prior did not fix B2′'s under-confidence inside Parihaka's success bodies. The cause lies elsewhere; with #24's small headroom, per-candidate Parihaka gains are not the lever. C1 uses B2′ as its encoder (both are 0 of 8 cells worse than kriging; B2′ has the lower mean Brier).

## #24 Why Parihaka resists — go to C
- **Headroom:** kriging with ~700 dense wells (Brier 0.050) beats 300-well kriging by only 0.005, and 40-well kriging by 0.011. Both are below the 0.015 threshold, so a tie with kriging is the expected outcome on Parihaka for any wells-plus-interpolation method.
- **Where B2′ loses:** true successes carry 121–141% of its excess Brier over kriging (it is under-confident inside success bodies). Not tied to faults or edges.
- **Features are not the bottleneck:** cross-validated R² of thickness from the learned features is 0.57 on Parihaka (hand attributes 0.40; F3 0.49).
- Exploratory (not registered): Parihaka's successes are thin sheets, rare in prior v4. This became the #25 hypothesis (rejected).

## #23 B2′ — wells + label-free seismic, trained from scratch on a task bank — passes Gate B2′ (narrowly)
Same inputs as #21. Changes: trained from scratch (not from B1), features enter through a 2-layer MLP, and 30,000 steps on a bank of 60,000 pre-generated prior-v5 maps (fresh wells/queries per task; ~10× faster training). A learning check on fresh simulated tasks had to pass before any real evaluation. It did (informative-feature tasks: 0.073 vs B1 0.095 at 40 wells, 0.062 vs 0.079 at 300; better than regression kriging 0.070).

| survey, wells | B2′ Brier | Δ vs `ik_mapblk` [95% CI] | Δ vs B1 [95% CI] |
|---|---|---|---|
| Parihaka, 5 | 0.129 | −0.010 [−0.049, +0.029] | +0.010 [−0.008, +0.030] |
| Parihaka, 15 | 0.115 | +0.025 [−0.010, +0.066] | +0.013 [−0.004, +0.032] |
| Parihaka, 40 | 0.080 | +0.018 [−0.001, +0.043] | +0.001 [−0.009, +0.009] |
| Parihaka, 300 | 0.074 | +0.019 [−0.001, +0.045] | −0.002 [−0.014, +0.010] |
| F3, 5 | 0.128 | **−0.097 [−0.184, −0.033]** | **−0.023 [−0.048, −0.003]** |
| F3, 15 | 0.104 | **−0.130 [−0.232, −0.045]** | −0.019 [−0.047, +0.009] |
| F3, 40 | 0.088 | **−0.123 [−0.206, −0.047]** | −0.013 [−0.033, +0.008] |
| F3, 300 | 0.063 | **−0.072 [−0.123, −0.023]** | **−0.013 [−0.026, −0.0005]** |

- Gate: (a) no significant Brier loss vs kriging — pass (Parihaka 40/300 narrowly); (b) none vs B1 — pass; (c) better than B1 in ≥ 2 cells — pass, exactly 2 (F3 at 5 and 300 wells).
- Seismic helps on F3, not on Parihaka (consistent with #18: learned features explain more thickness on F3). Significant regret losses: Parihaka 5 wells vs B1 (+0.012), Parihaka 300 wells vs kriging (+0.023).
- Context (point estimates, different information): F3 at 300 wells, B2′ 0.063 with no labels vs the #15 U-Net 0.054 trained on dense labels of the neighbouring acreage.
- Cost: on simulated tasks with uninformative features, B2′ is slightly worse than B1 (≈ +0.003–0.011).

## #22 Diagnostic for #21 — the network, not the prior, was the bottleneck
On #21's own simulated test tasks, regression kriging with the features beat plain kriging by 0.011 at 300 wells (informative-feature tasks) while #21 gained 0.002 over B1. An oracle linear fit showed large headroom (≈ 0.06–0.07 vs ≈ 0.08–0.13 achieved).

## #21 B1 + label-free seismic features (B2, first attempt) — fails Gate B2 (no gain over B1)
The B1 network plus the 8 #18 feature maps, trained 20,000 more steps from B1 with zero-initialised feature inputs on prior v5. Real Brier within ±0.007 of B1 everywhere (none significant); 0 of 8 cells better. Cause: it never learned to use the features, even on its own prior (≤ 0.003 gain). Still significantly better than kriging at every count on F3.

## #20 Wells-only prior-fitted network (B1) — passes Gate B1
A transformer (830k parameters) trained only on simulated map tasks from geology prior v4 (30,000 steps × 16 tasks, 1–500 wells each). It reads a survey's wells and predicts success everywhere else in one forward pass. No real labels, no seismic, no per-survey fitting.

| survey, wells | PFN Brier / AUC | kriging Brier | Δ Brier vs `ik_mapblk` [95% CI] | Δ regret / candidate |
|---|---|---|---|---|
| Parihaka, 5 | 0.119 / 0.87 | 0.139 | −0.021 [−0.073, +0.024] | **−0.029 [−0.066, −0.005]** |
| Parihaka, 15 | 0.102 / 0.94 | 0.090 | +0.012 [−0.022, +0.051] | +0.016 |
| Parihaka, 40 | 0.079 / 0.96 | 0.062 | +0.017 [−0.002, +0.044] | **+0.023 [+0.001, +0.059]** |
| Parihaka, 300 | 0.076 / 0.96 | 0.055 | +0.021 [−0.002, +0.048] | +0.018 |
| F3, 5 | 0.151 / 0.85 | 0.225 | **−0.074 [−0.159, −0.010]** | **−0.048** |
| F3, 15 | 0.123 / 0.88 | 0.234 | **−0.111 [−0.210, −0.020]** | **−0.065** |
| F3, 40 | 0.101 / 0.91 | 0.212 | **−0.111 [−0.187, −0.041]** | **−0.044** |
| F3, 300 | 0.076 / 0.93 | 0.135 | **−0.059 [−0.105, −0.018]** | **−0.042** |

- Gate B1 passes (narrowly on Parihaka at 40/300). Weak spots: Parihaka fold 3; ECE 0.06–0.15; no joint block-volume metrics (milestone C adds those).

## #18 Label-free seismic features in wells-only kriging — fails Gate A; the features carry signal
- Brier vs plain kriging: Parihaka **+0.119** / −0.003 / **+0.032** / +0.002; F3 +0.066 / +0.023 / +0.007 / **−0.025** (5/15/40/300 wells).
- Out-of-block R² of thickness from the features (diagnostic): F3 learned 0.43 vs hand 0.27; Parihaka learned 0.30 vs hand 0.35.

## #15 Well-count-matched U-Net on F3 — passes (uses dense labels of neighbouring acreage)
- Brier 0.078 / 0.081 / 0.071 / 0.054; vs sparse-well kriging **−0.147 / −0.153 / −0.141 / −0.082**; vs kriging given the same labelled area significant only at 300 wells (−0.059).

## #10 Well-count-matched U-Net on Parihaka — fails
- Brier 0.147 / 0.143 / 0.124 / 0.128 vs kriging 0.139 / 0.090 / 0.062 / 0.055 (significantly worse from 15 wells).

## #17 Cross-survey model trained on narrow synthetic data — fails on both surveys
- Worse than kriging everywhere (Δ Brier +0.06 to +0.19); synthetic validation Brier 0.066 vs real 0.16–0.42.

## #9, #11, #12, #13, #16 (earlier)
- #9: U-Net vs kriging on Parihaka loses at every data/compute point (Δ +0.10 to +0.15).
- #11 geology-path kriging: no gain. #12 learned recalibration: fails (Parihaka), no effect (F3).
- #13 analog-trained ML drift: fails on Parihaka; F3 −0.10 vs sparse kriging, ties dense kriging. #16 residual-range fix: F3 joint CRPS passes, Parihaka fails.

## Second dataset: F3 Netherlands (selection rules fixed before looking)
- Source: Mendeley redistribution (doi 10.17632/gnvyh3msrj.1, CC BY 4.0) of the F3 facies benchmark (Alaudah et al. 2019, Zenodo 3755060, which should be cited).
- Target = Scruff, H = 20 (base rate 0.26), whole trace.

## Reading so far
1. **A broad geology prior plus in-context inference works where narrow simulators failed (#20/#23 vs #17).** Trained only on simulated maps, the B networks match kriging on Parihaka and beat it on F3 at every well count.
2. **Label-free seismic can now be used from few wells (#23)** — but only once the network was trained from scratch on a fast task bank (#21 failed, #22 diagnosed). It helps on F3, not on Parihaka.
3. **Without any labels, B2′ approaches the label-trained U-Net on F3** (0.063 vs 0.054 at 300 wells).
4. **Parihaka remains unbeaten, and #24/#25 show why:** wells alone leave about 0.005–0.011 Brier of headroom there, and the one prior-coverage fix tried (thin sheets) did not move the gap. Per-candidate gains over kriging there are nearly capped.
5. **Joint uncertainty: a first real-data signal, not yet confirmed (#26–#30).** A generator trained only on simulated geology beats Gaussian simulation on simulated block volumes and, exploratorily, beats kriging's realizations on real F3 block volumes by 23% (#30); no version has yet passed its own calibration gate, so this is not confirmed. Kriging realizations remain badly calibrated at block level on F3 (coverage 0.13–0.56).
