# I360-dh370: the covering of Theorem A(7) integrated again with CAPD

Machine dh370 (Fedora 45, i7-8700). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/360.
Code: `solver/proof/capd_flow/` at b0d88cfc (branch wip/i360-capd7). Stored covering it is compared with: `I360-win2/m7_cert015/cover/`.

- `capd7/out_cover/`, `cover_run.log`: the ray and rows 0 to 21, 22 Dec 07:49 to 14:19 UTC, 54 CPU hours. 613 stops: 601 agree, 12 only overlap, 0 disjoint. ALL FLOWS: PASS.
  The two controls (`rows/control_row21_*.jsonl`: a flipped sign, 2 changed to 2.000001) are disjoint at row 21's first disc.
- `capd7/pilot_run.log`: the pilot (PASS). `mut_run.log`: one stored number shifted, stopped at row 0's first disc. `field_mutation.log`: the field check with a flipped sign, FAIL as it must.
- The box path (`i360.sh box`) is still running and is added when it ends.
