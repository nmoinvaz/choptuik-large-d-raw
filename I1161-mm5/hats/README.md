# I1161-mm5/hats: the hats start for D 100000's h15 and h17 (tools, controls, win2's takeover script), #1161

Machine: mm5 (Mac mini M5 Pro, arm64), runner under t5; the files for win2 run on Windows. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1161. Written 2026-12-05 for t5's order 4.

Code: branch `wip/i1161-hats` of nmoinvaz/choptuik-large-d (`hp/patch_hats.py`, `patch_hats_check.py`, `hats_resid.py`,
`hats_reconverge.py`). `tools/` holds blob-equal copies for win2 to fetch from here (`make_pins.sh` checks that they are equal).
The hats are the far rows of `../refit_d100000.csv` (blob 1795b1dd).

Read `HATS_PROCEDURE.md` first: arming on win2, what the log shows, disarming, the commands by hand, and what was verified.

| path | what |
|---|---|
| `HATS_PROCEDURE.md` | win2's procedure |
| `win2/d100000_hats_win2.sh` | waits for the tail's h13 end, ends the tail, makes and re-converges the hats state, restarts the tail |
| `win2/start_d100000_hats.ps1` | `[-DryRun] [-Restart]`: launch checks, then arms the script outside any terminal |
| `win2/kill_tail.ps1` | the tail's process chain, and with `-Kill` its end without writing `tail.done` |
| `win2/test_kill_win2.sh`, `test_kill_win2.expected` | runs on win2 before arming: `kill_tail.ps1` and the wait on mock tails started as the tail is (HATS_PROCEDURE.md 2a); 36 expected `ok`/`control` lines (it also checks the launcher-and-child pair of pythons); NOT yet run on Windows; run only after t5's gates 1 and 4 pass |
| `win2/test_kill_win2_emu.sh`, `win2/test_kill_win2_emu/` | Mac self-test of that script's own checks (POSIX emulation of the Windows calls): the clean run passes, each of four planted faults fails it; stored outputs |
| `win2/test_hats_mock.sh` | Mac mock of the script, stubs for the Windows calls: 78 checks, 18 scenarios, each failure path forced |
| `tools/` | copies of the four tools on the branch, as win2 fetches them |
| `controls.sh`, `controls/` | the tools' controls at D 50000 and their stored outputs (30 controls, every output equal to the stored one) |
| `make_pins.sh` | after any edit: re-writes the blob pins in the script and the ps1 |
| `ev_hats.py`, `ev_hats.out`, `ev_hats_selftest*.out` | gate 4's expected saving in hours (`--selftest`: 14 checks, 0 FAIL; each of four planted faults fails its own check); R in the cost table's units (f = 1.874) |
| `../rehearsal_D50000/` | the whole pipeline at D 50000 (patch, re-converge, gate, release), bars written before the run |

## Controls

Every check can fail; the run shows each of them failing on a planted fault (`controls/`):

- `patch_hats.py --self` writes the state's own coefficients back: every array equal to the input (D 50000's h13 and the real
  D 100000 start state), the independent check passes.
- Planted truth: a CSV written by the checker's own solve, hats at 15, 17, 19 and at 15 alone: written hats equal the CSV and the 21
  other harmonics (13, 21, 23 included) moved by less than 1e-100.
- A hat with one coefficient moved by 1e-12 (`--mutate=k17`): the patch exits 1 and writes nothing; the independent check on a
  state made from a mutated CSV fails and names harmonic 17 and no other.
- The old-value check (the state's own value against the CSV's `patch_vs_hat`) fails at 1% off and on far rows used at the
  wrong D.
- The checker fails on h13 moved by 1e-30 (and names 13) and on a changed array outside p1's samples (names `zh`).
- `hats_resid.py` on the stored D 50000 h13 state prints 4.876934e-57, the run's h15 outer 0 |F|, and on a patched state 1.14e-18.

"Bit for bit" is measured, not asserted: the written hats equal the CSV to 1e-100 (the 160-digit values re-round into eight
doubles, so 1e-134 is the floor), and the `--self` control is array-identical.
