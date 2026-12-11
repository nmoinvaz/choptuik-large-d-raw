#!/bin/bash
# block_content of two stored converged states (t5 item 0)
cd "$(dirname "$0")/.."
PY=$HOME/Source/venv-macm3-i1236/bin/python; HP=$HOME/Source/choptuik-i1236m3/hp
nice -n 10 $PY -I tools/block_content.py inputs/lift1231_D3.3500_M256.npz --hp=$HP --threads=4 --out=desk/block_content_D3.35_M256_stored.jsonl > desk/block_content_D3.35_M256_stored.txt 2>&1
nice -n 10 $PY -I tools/block_content.py states/lift1231q_D3.1000_M512.npz --hp=$HP --threads=4 --out=desk/block_content_D3.1_M512_stored.jsonl > desk/block_content_D3.1_M512_stored.txt 2>&1
echo item0 done > logs/item0.done
