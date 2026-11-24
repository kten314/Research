#!/usr/bin/env bash
# Distance-only baselines (indicator kriging from wells; MODE=map (default) or voxel) on the frozen Parihaka split.
# Usage: bash experiments/baseline_ik_parihaka.sh LABELS SPLIT_DIR [OUT_ROOT] [N_WELLS] [N_REAL]
#   LABELS     data/parihaka_full/parihaka_labels_train.npz
#   SPLIT_DIR  audit_parihaka_full   (split.json + lineament_map.npy)
set -euo pipefail
cd "$(dirname "$0")/.."
LAB=$1; SD=$2; ROOT=${3:-runs/ik_parihaka}; NW=${4:-15}; NR=${5:-16}; PY=${PYTHON:-python3}; MODE=${MODE:-map}
mkdir -p "$ROOT"
for f in 0 1 2 3; do
  w="$ROOT/wells_n${NW}_f$f.npz"
  $PY wells.py --labels "$LAB" --config phase1.toml --split "$SD/split.json" --fold $f --n "$NW" --mode random --out "$w"
  $PY baseline_ik.py --labels "$LAB" --config phase1.toml --split "$SD/split.json" --fold $f --wells "$w" \
      --n-real "$NR" --mode "$MODE" --out "$ROOT/ik_n${NW}_f$f"
  $PY scoring.py --labels "$LAB" --config phase1.toml --split "$SD/split.json" --fold $f --wells "$w" \
      --lineament "$SD/lineament_map.npy" --realizations "$ROOT/ik_n${NW}_f$f" --window-only \
      --name ik_$MODE --out "$ROOT/scores/n${NW}_f$f"
  rm -f "$ROOT"/ik_n${NW}_f$f/real_*.npy
done
$PY pool_scores.py --runs "$ROOT"/scores/n${NW}_f* --model ik_$MODE --out "$ROOT/pooled_n$NW"
echo "[run] done -> $ROOT/pooled_n$NW"
