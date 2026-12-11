#!/usr/bin/env bash
# REGISTRY #18: regression kriging with an attribute folder (baseline_ik.py --mode map --cv blocks), on the existing
# benchmark well sets, then scoring with realizations (joint metrics) and pooling vs ik_mapblk.
# Usage: bash experiments/ik_attr_runs.sh DATASET(parihaka|f3) NAME ATTR_DIR "THICK_ATTRS" "DEPTH_ATTRS"
#   e.g. bash experiments/ik_attr_runs.sh f3 mapseisblk /tmp/f3/attributes "bright_samples rms" "bright_center_t envelope_peak_t"
set -euo pipefail
cd "$(dirname "$0")/.."
DS=$1; NAME=$2; ATTR=$3; TH=$4; DE=$5; PY=${PYTHON:-python3}
if [ "$DS" = parihaka ]; then
  LAB=/mnt/user-data/uploads/phase1/data/parihaka_full/parihaka_labels_train.npz; CFG=phase1.toml
  SPLIT=/tmp/apf_h20/split.json; LIN=/tmp/apf_h20/lineament_map.npy; B=/tmp/ikpar_map
else
  LAB=/tmp/f3/f3_labels.npy; CFG=/tmp/f3/f3.toml; SPLIT=/tmp/f3/audit/split.json; LIN=/tmp/f3/audit/lineament_map.npy; B=/tmp/f3/bench
fi
for t in n5 n15 n40 n300; do
  for f in 0 1 2 3; do
    w=$B/wells_${t}_f$f.npz; R=$B/ik_${NAME}_${t}_f$f
    $PY baseline_ik.py --labels $LAB --config $CFG --split $SPLIT --fold $f --wells $w --n-real 16 --mode map --cv blocks \
        --attributes $ATTR --thickness-attrs $TH --depth-attrs $DE --seed 0 --out $R > /dev/null
    $PY scoring.py --labels $LAB --config $CFG --split $SPLIT --fold $f --wells $w --lineament $LIN --realizations $R \
        --window-only --name ik_$NAME --out $B/scores/${NAME}_${t}_f$f > /dev/null
    rm -f $R/real_*.npy
  done
  $PY pool_scores.py --runs $B/scores/${NAME}_${t}_f{0,1,2,3} --model ik_$NAME --out $B/paired_${NAME}_${t} \
      --ref-runs $B/scores/mapblk_${t}_f{0,1,2,3} --ref-model ik_mapblk > /dev/null
  echo "$DS $t: $(grep -o 'Δ Brier [^,]*, Δ regret[^.]*' $B/paired_${NAME}_${t}/report.md | head -1)"
done
