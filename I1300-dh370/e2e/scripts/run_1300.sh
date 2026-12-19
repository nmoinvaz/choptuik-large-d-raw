#!/bin/bash
# run_1300.sh : #1300's end-to-end set on dh370, by #1301's protocol. Arm M = abe5d47e (main + the packing, off by
# default: main's layout and bits), arm K = fcac8afa (the packed layout as the default). Prep, the two builds
# (build_1300.sh, #1301's recipe), then the bench in the order M K K M (bench_1300.sh) and decide_prab.py's bars.
S=$HOME/Source; C=$S/choptuik-large-d; D=$S/raw-1300/I1300-dh370/e2e; O=$D/build
stamp() { date -u '+%F %T'; }
git -C "$C" fetch -q origin wip/i1300-lean || exit 1
for A in M K; do
  case $A in M) H=abe5d47e ;; K) H=fcac8afa ;; esac
  W=$S/prab-$A; mkdir -p "$O/$A"
  git -C "$W" checkout -q --detach "$H" || { echo "$A: checkout failed"; exit 1; }
  { echo "arm $A"; echo "HEAD $(git -C "$W" rev-parse HEAD)"; echo "tree $(git -C "$W" rev-parse HEAD^{tree})"; } > "$O/$A/arm.txt"
  echo "$(stamp) $A: $(sed -n 2p "$O/$A/arm.txt")"
done
bash "$D/scripts/build_1300.sh" M K
for A in M K; do [ "$(cat "$O/$A/build_rc.txt")" = 0 ] || { echo "$(stamp) build $A failed: no bench"; exit 1; }; done
bash "$D/scripts/bench_1300.sh"
