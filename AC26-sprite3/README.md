# AC26-sprite3: ball-arithmetic enclosure of f1'(0) of the d = 3 wave map, its controls, the Mac rerun and an independent shooting check

Machines: a Fly sprite (the enclosure and its controls), then the coordinator's Apple M5 Mac (rerun and independent check).
Code: choptuik-large-d `solver/proof/wavemap_f1_enclose.py`, merged at e244bfece (notes/HARMONY.md, wave maps, 2dc6bdfec).

- centre_f1.json, centre_default.json: the centres; enclose_f1.json: the enclosure, f1'(0) in
  [21.7574141818783788336972776548941469786138, 21.7574141818783788336972776548941469903648] (width 1.18e-35).
- controls/, controls_table.md, run_controls.sh/.out, TABLE.txt: every check's mutation with its exit code (each must
  fail), the f0 enclosure (2 and 1 at width 2e-40), and the displaced and moved-radius passes. Helpers: make_tables.py,
  norms.py, radii.py and the *_test.sh scripts. Paths of the run machine are written <out>.
- mac_rerun/: the same commands on the Mac (run.sh, summary.txt: every row OK; mac_enclose_f0/f1.json equal the
  sprite's).
- independent/: indep_f1.py, a separate mpmath shooting code that shares only the equation (60 digits, series at r = 0
  and r = 1, matched at r = 0.5 by findroot). f0: a = 2, b = 1 to 1e-40. f1: a inside the interval, 1.2e-60 from the
  stored 80-digit value. Control `--mutate=mid` (sin 2f x 1.01 in the middle integration): a = 21.43997, outside, rc 1
  (indep_f1_mutmid2.log; the first try, indep_f1_mutmid.log, hit its 1500 s cap before finishing).
- The enclosure code has had no independent review; its output is not called certified.
