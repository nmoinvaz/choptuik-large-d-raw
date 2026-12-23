# I360-sprite-j: independent review of jump.py (lemma 6a(7)'s jump bound from CAPD's log) and the same bound at M = 5

Machine: Fly sprite (x86-64 Linux, 8 cores), python-flint 0.9.0, FLINT 3.6.0. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/360.
Code: `solver/proof/capd_flow/jump_second.py` and `proof/A7_jump_review.md` on branch wip/i360-jump-review (made from main 526fdac0).
Inputs: `I360-dh370/capd6a/` (CAPD's logs, hull.json, c1.txt, weights_M7.json), `I360-win2/m7_cert015/lemma6a/` (the stored B1 and B),
`I103-macm3/` (M = 5's box export). Nothing here is a flow run: CAPD's runs are in `I360-dh370/`.

- `derivation.md`: the derivation written before jump.py was opened (git hash a553d1c in the reviewer's scratch repo, 15:50 UTC 23 Dec).
- `run_all.sh`: every command; `logs/<name>.log`: its output and `exit <code>` as the last line (the controls exit 1 as they must).
- `stage2/`: `stored_M7.json`, `stored_M7_pt.json`, `stored_M5.json` (lemma S's ball radius, weights, N and the stored flat estimate's L and Lambda,
  from the stored code), `weights_M7_mine.json`, `weights_M5_mine.json` (Lambda and weights of jump_second.py's own flat estimate).
- `m5/`: `weights_M5.json` (jump.py weights at rp 0.08, k 20, xia 0.067, hbox 1e-6) and the M = 5 rho runs.
