# Geology-aware subsurface uncertainty — project plan

*Drafted 2026-11-24. Whiteboard version: https://claude.ai/artifact/FyrbHgPGo59mKRkLEikhLb*

**Thesis:** subsurface uncertainty should be driven by geological ambiguity (faults, pinch-outs, poor imaging, conceptual model), not just distance from wells. Uncertainty should jump at faults, not fade with distance.

## Problems with the original framing
1. **3D U-Net ensembles with calibrated probabilities are not new.** Deep Ensembles, Concrete Dropout and SWAG were compared for seismic interpretation by Mosser & Zabihi Naeini (2021, arXiv:2105.12115); Bayesian facies classification is also published. Ensembles can be a component, not the differentiator.
2. **Kriging/SGS without seismic is a straw-man baseline.** Required baselines: collocated cokriging/cosimulation with a seismic attribute; geostatistical/Bayesian seismic inversion; MPS with seismic soft data.
3. **Parihaka labels are not ground truth.** The public labels (SEG 2020 ML workshop, Chevron, CC BY-SA 4.0) are one interpreter's seismic-facies interpretation of the same seismic. Calibration against them measures agreement with that interpreter. Real well control in/near the survey is thin — check NZP&M open-file data.
4. **Per-voxel metrics (ECE, CRPS) miss decision-relevant joint uncertainty** (connected volume, GRV, fault seal). Need joint and decision-level scoring.

## Where the gap is
Three uncertainty sources distance-based methods miss: **structural** (fault position/throw, horizon connectivity across faults), **conceptual** (depositional scenario), **imaging** (gas clouds, low S/N, sub-tuning).

### Options
- **A. Conditional generative posterior sampler** — 3D latent diffusion producing full realizations conditioned on wells + seismic + structural framework. Literature (Miele & Linde 2025, arXiv:2507.15809; DiffSIM 2026, arXiv:2603.07383; Di Federico & Durlofsky, arXiv:2508.16621) is mostly synthetic/2D → gap = validated real-field 3D.
- **B. Structural uncertainty engine** — ensembles of fault networks/horizon geometries propagated to GRV and trap integrity. Most DL fault detection is still deterministic. Building blocks: neural fields (curlew; INR + HMC, Gao/Hillier/Wellmann 2026). Transfers well to geothermal.
- **C. Decision layer** — value of information / next-well placement. Competitor: Terra AI ($20M Series A, June 2026; UQ + closed-loop drill planning, mining-first).
- **D. Spatial conformal calibration layer** — model-agnostic coverage guarantees under spatial shift; also sellable as an audit of incumbents' models (cf. GeoCP, GeoSIMCP).

**Recommendation:** A + B as one hierarchical model (structure → stratigraphy → properties), D as the calibration safeguard, C as the value demonstration. Keep the target variable swappable for geothermal (temperature, fracture density).

## Build plan
1. **Define the decision (weeks 0–4)** — target variable and decision; data audit; add a dataset with real wells (Equinor Volve; Utah FORGE for geothermal).
2. **Synthetic truth lab** — synthetic 3D geology with known faults/pinch-outs/thin beds and forward-modelled seismic; the only place true calibration can be measured.
3. **Honest baselines** — collocated cosimulation, MPS + soft data, deterministic U-Net, temperature-scaled ensemble. Spatial block holdout with buffers; leave-one-fault-block-out.
4. **GATE:** clear, repeatable edge over seismic-conditioned geostatistics? **No →** pivot to the calibration audit (D). **Yes →** continue.
5. **Generative model** — start 2.5D / small 3D patches; scale with latent diffusion; condition on logs (hard), seismic (soft/likelihood), sampled structural realizations.
6. **Three-level evaluation** — voxel (ECE, CRPS, Brier); joint (energy score, variogram score, connected-volume/GRV distributions); decision (simulated drilling outcomes, regret). Thesis test: does uncertainty depend on geological ambiguity once distance to nearest well is held fixed?
7. **Make it usable** — export realizations/probability cubes in RESQML/OSDU-compatible formats into existing interpretation and modeling software.

## Key risks
- Parihaka labels are interpreter picks, not truth.
- Few real wells → may not beat seismic-conditioned cosimulation.
- Terra AI already funded in UQ + drill planning; differentiation must be specific.
- 3D diffusion training/inference cost.

## Is it worth pursuing? (assessment, 2026-11-24)
Yes, as a staged bet. Phases 1–3 are a few months of work and decide the go/no-go. Strong as research regardless of outcome; becomes a business only with a demonstrated edge plus a design partner (operator or geothermal developer) with real well data. Fallback (D) retains value either way.
