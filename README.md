# Research

## `subsurface-uncertainty/`
Geology-aware subsurface uncertainty: can a model trained only on simulated geology, reading sparse wells and
label-free seismic features, give better-calibrated drill-target probabilities in blind areas than kriging and
seismic-aware geostatistics? Imported with its full git history (tags `split-v1`, `synth-gen-v1`).

- **Start here:** `subsurface-uncertainty/docs/` (plan, decision spec, results write-ups) and
  `subsurface-uncertainty/experiments/REGISTRY.md` (every experiment, registered before it ran, with every result).
- **Code map and how to run:** `subsurface-uncertainty/README.md`.
- **Current state (2026-12-11):** B2′ (`pfn23.py`) beats wells-only kriging on F3 at every well count and ties it on
  Parihaka with random wells (#23); it is robust to clustered, campaign-style wells where kriging degrades (#34); and it
  beats seismic-aware geostatistics chosen by cross-validation in 11 of 16 cells, losing 1 (#35). Both surveys are
  development data; the frozen methods await a blind survey.
- **Not in git:** seismic volumes and labels (public sources listed in the project README), model weights (on Kaggle).
