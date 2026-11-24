#!/usr/bin/env bash
# Wells-only baselines (MODE=map (default) or voxel) and the seismic-conditioned one (MODE=mapseis).
# 4 scenarios x N_VOL volumes x 4 folds; cross-fault wells where faults exist, random otherwise.
# Usage: bash experiments/baseline_ik_synthetic.sh [OUT_ROOT] [N_VOL] [N_WELLS]
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT=${1:-runs/ik_synthetic}; NVOL=${2:-3}; NW=${3:-16}; PY=${PYTHON:-python3}; MODE=${MODE:-map}
mkdir -p "$ROOT"
case "$MODE" in mapseis) BASE=map ;; *) BASE=$MODE ;; esac
for sc in easy faulted pinchout noisy; do
  $PY synthetic_lab.py --out "$ROOT/vol" --n "$NVOL" --scenario "$sc" --seed 11 > /dev/null
  for v in $(seq 0 $((NVOL - 1))); do
    d="$ROOT/vol/${sc}_r$(printf %03d "$v")"
    [ -f "$d/audit/split.json" ] || $PY parihaka_audit.py --seismic "$d/seismic.npy" --labels "$d/labels.npy" --config "$d/audit.toml" --out "$d/audit" > /dev/null
    [ "$MODE" = mapseis ] && { [ -f "$d/attributes/rms.npy" ] || $PY seismic_attributes.py --seismic "$d/seismic.npy" --window 0 256 --axis-order ilxlz --out "$d/attributes" > /dev/null; }
    mode=cross_fault; [ "$sc" = easy ] && mode=random
    MODEARGS="--mode $BASE"; [ "$MODE" = mapseis ] && MODEARGS="--mode map --attributes $d/attributes"
    for f in 0 1 2 3; do
      w="$d/wells_f$f.npz"
      $PY wells.py --labels "$d/labels.npy" --config "$d/audit.toml" --split "$d/audit/split.json" --fold $f \
          --n "$NW" --mode $mode --fault-block "$d/fault_block.npy" --out "$w" > /dev/null
      $PY baseline_ik.py --labels "$d/labels.npy" --config "$d/audit.toml" --split "$d/audit/split.json" --fold $f \
          --wells "$w" --n-real 16 $MODEARGS --out "$d/ik_f$f" > /dev/null
      $PY scoring.py --labels "$d/labels.npy" --config "$d/audit.toml" --split "$d/audit/split.json" --fold $f \
          --wells "$w" --fault-block "$d/fault_block.npy" --quality "$d/imaging_quality.npy" \
          --lineament "$d/audit/lineament_map.npy" --realizations "$d/ik_f$f" --window-only \
          --name ik_$MODE --out "$ROOT/scores/${sc}_r$(printf %03d "$v")_f$f" > /dev/null
      rm -f "$d"/ik_f$f/real_*.npy   # realizations are large and re-creatable
    done
    echo "[run] $sc volume $v done"
  done
  $PY pool_scores.py --runs "$ROOT"/scores/${sc}_r*_f* --model ik_$MODE --out "$ROOT/pooled_$sc" > /dev/null
done
$PY pool_scores.py --runs "$ROOT"/scores/*_f* --model ik_$MODE --out "$ROOT/pooled_all" > /dev/null
echo "[run] done -> $ROOT/pooled_*"
