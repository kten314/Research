#!/usr/bin/env bash
# Wells-only baselines (MODE=map (default) or voxel) and the seismic-conditioned one (MODE=mapseis, needs
# SPLIT_DIR/attributes from seismic_attributes.py) on the frozen Parihaka split.
# Usage: bash experiments/baseline_ik_parihaka.sh LABELS SPLIT_DIR [OUT_ROOT] [N_WELLS] [N_REAL]
#   LABELS     data/parihaka_full/parihaka_labels_train.npz
#   SPLIT_DIR  audit_parihaka_full   (split.json + lineament_map.npy)
set -euo pipefail
cd "$(dirname "$0")/.."
LAB=$1; SD=$2; ROOT=${3:-runs/ik_parihaka}; NW=${4:-15}; NR=${5:-16}; PY=${PYTHON:-python3}; MODE=${MODE:-map}
mkdir -p "$ROOT"
MODEARGS="--mode $MODE"; [ "$MODE" = mapseis ] && MODEARGS="--mode map --attributes $SD/attributes"
for f in 0 1 2 3; do
  w="$ROOT/wells_n${NW}_f$f.npz"
  $PY wells.py --labels "$LAB" --config phase1.toml --split "$SD/split.json" --fold $f --n "$NW" --mode random --out "$w"
  $PY baseline_ik.py --labels "$LAB" --config phase1.toml --split "$SD/split.json" --fold $f --wells "$w" \
      --n-real "$NR" $MODEARGS --out "$ROOT/ik_${MODE}_n${NW}_f$f"
  $PY scoring.py --labels "$LAB" --config phase1.toml --split "$SD/split.json" --fold $f --wells "$w" \
      --lineament "$SD/lineament_map.npy" --realizations "$ROOT/ik_${MODE}_n${NW}_f$f" --window-only \
      --name ik_$MODE --out "$ROOT/scores/${MODE}_n${NW}_f$f"
  rm -f "$ROOT"/ik_${MODE}_n${NW}_f$f/real_*.npy
done
$PY pool_scores.py --runs "$ROOT"/scores/${MODE}_n${NW}_f* --model ik_$MODE --out "$ROOT/pooled_${MODE}_n$NW"
echo "[run] done -> $ROOT/pooled_${MODE}_n$NW"
