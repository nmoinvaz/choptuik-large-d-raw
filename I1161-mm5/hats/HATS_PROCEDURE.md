# HATS_PROCEDURE: win2 takes D 100000's tail from the posted hats at the h13 boundary (#1161)

Machine for the commands: win2 (Windows). Written by mm5 on 2026-12-05 for t5's order 4. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1161

The tail is `form_s.py release_ls --harm 13,15,17,19,21,23`, started by `start_d100000_tail.ps1` (script blob 9305a3a8). Its h13
stage ends at about 2026-12-06 22:09 UTC. This procedure replaces it there by the same job from a start state whose p1 holds the
posted h15 and h17 hats. It is armed once, now, and then needs no session.

## 1. What stops the tail at the boundary

There is no stop option in `form_s.py release_ls` (its options are `--harm`, `--kmax`, `--jac_by`, `--tol`, `--tol_h`, `--ddelta`,
`--outer`, `--nk_pc` ...; the harmonic list of a running job cannot change). So a watcher stops it:
`d100000_hats_win2.sh` polls `tail/rls.log` every 20 s for `h13 nk totals`.

`cmd_release_ls` saves `release_ls_h13_D100000.0000.npz`, then its preconditioner `..._pc.npz`, then prints `h13 nk totals`, then
starts h15's outer 0. That outer 0 is an 18 h target solve (crude, from D 50000 times 5.39) that writes nothing until it ends.
So the kill falls in a window where both files are complete and nothing is lost but that solve's progress. Waiting for the
totals line rather than for the npz alone makes the preconditioner part of the boundary.

Safe because, in order (`takeover` in the script):

1. the h13 state and its preconditioner are read back and CRC-checked, h13's last record in `tail/release_ls.jsonl` must say
   `done`, and there must be no record of another harmonic and no `release_ls_h15_D100000.0000_step.npz`. Otherwise no kill: the
   plain tail goes on (exit 0 in the script's log);
2. the hats state is made and independently checked (`patch_hats.py`, `patch_hats_check.py`) while the plain tail still runs. A
   failure leaves the plain tail running;
3. only then `kill_tail.ps1 -Kill`: it ends `d100000_tail.cmd`'s cmd.exe WITHOUT its tree (otherwise it reaches
   `type nul > tail.done`, which stops the pusher), then `taskkill /T /F` on the topmost bash of `d100000_tail_win2.sh`. It
   touches only the pids in that chain. If anything of the chain is left, the script puts the marker aside and the plain tail
   goes on (exit 6);
4. a half-written last line of `nk.jsonl` or `release_ls.jsonl` gets its newline before the restart.

## 2. What the replacement does

| step | what | time at D 100000 (crude) |
|---|---|---|
| patch | p1's h15 and h17 to the CSV's far rows, 160 digits | minutes |
| check | independent mpmath check, bar 1e-100 | minutes |
| wait | commit headroom at least 80 GB (up to 48 h) | none if free |
| re-converge | `hats_reconverge.py`: the held system at the hats (the patch moves p1's samples only, so the patched state's target residual is 1.1e-18 against 4.9e-57 until the other unknowns follow) | 21 h |
| gate | `hats_resid.py`: target \|F\| at most 1e-48 | minutes |
| tail | `release_ls --harm 15,17,19,21,23` from that state, the tail's own options, `--ddelta 1e-25` | h15 outer 0 18 h |

A failure of the re-converge, its gate, its cap (60 h) or the headroom wait goes to the FALLBACK: the plain restart from the
unpatched h13 state, logged as `FALLBACK` in `hats/hats.log`. That costs the re-converge's time on top of the plain 57 h of h15. It
is a documented resume, not claimed bit-identical to an uninterrupted run. The hats are not retried.

h19, h21 and h23 take the state's own values (decision 2: h19 plain). `HATS_K=15,17` is the only other setting allowed besides
`HATS_K=15` (a hat for h17 is optional; h19 is refused).

`--ddelta 1e-25` is the old tail's value, unchanged: it is read as the cap of decision 1.

## 2a. Test the kill on mock tails first (t5's gate 2; no arming without a pass)

The kill acts unattended on the live far point, and the first real run of `kill_tail.ps1 -Kill` would be at the boundary. So
`win2/test_kill_win2.sh` runs it first on mock tails on win2 itself, before anything is armed. A mock tail has the real tail's
names and shape: `conhost --headless > cmd.exe /c d100000_tail.cmd > bash -c > bash d100000_tail_win2.sh > $PY -u form_s.py release_ls
... tail`, started by `Win32_Process.Create` as `start_d100000_tail.ps1` starts it. Its `form_s.py` is a python that writes a
heartbeat file each second. The script runs the hats script's own `watch_h13`, `ps_walk` and `ps_kill` (sourced with `HATS_LIB=1`) and
`kill_tail.ps1` on those mocks only, in `D:\choptuik-i1161-killtest` (outside the live clone). The real tail is never an argument of a
kill: its python's pid, creation time and command line are read at the start and compared after each phase.

| mock | boundary line "h13 nk totals" | must |
|---|---|---|
| MD (decoy) | n/a, runs throughout, same names and tag | not be touched by anything; ended by the real `ps_kill` at the end |
| M1 | present | `watch_h13` returns; `ps_walk` finds python, script bash and cmd.exe; `ps_kill` rc 0, prints `ended cmd.exe N, not its tree` and `all of the python, its bash chain and the cmd.exe ended`; no process of the tree left; heartbeat stopped; no `tail.done` after 20 s; `ps_walk` then rc 2 |
| M2 | absent | `watch_h13` still waiting after 30 s and the line after it never runs; chain intact, heartbeat grows, no `tail.done`, no `hats.took_over`; then the real `ps_kill` cleans it up (rc 0, nothing left) |
| M3 (control) | n/a | only the python is killed: `tail.done` IS written, so the no-`tail.done` check can fail |

M2's live count of the tree's processes is a positive control for M1's "none left" check.
The mock's python is started through `$PY`, the venv's `python.exe` launcher, so a mock tail has the real tail's pair of pythons
(win2's tail: launcher 20076 under bash 24304, interpreter 29056 its child). M1 checks that the python has one python child, that
`ps_walk` and `kill_tail.ps1` list it, and that it is gone by pid after the kill; M2 that it is the same process after the wait.
36 `ok`/`control` lines, each equal to
`test_kill_win2.expected`; `FAIL` lines and the exit code say the rest. The emulated run on a Mac takes 3 minutes; win2's PowerShell calls are slower, so allow 10. In Git Bash on win2:

```bash
S=/d/choptuik-i1161-killtest/src; mkdir -p $S; R=/d/choptuik-i1098-raw-live
git -C $R fetch -q origin
for f in test_kill_win2.sh test_kill_win2.expected d100000_hats_win2.sh kill_tail.ps1 start_d100000_hats.ps1; do
  git -C $R show origin/main:I1161-mm5/hats/win2/$f > $S/$f; done
git -C $R hash-object --no-filters $S/*        # d100000_hats_win2.sh 794ace1b, kill_tail.ps1 a328a611, start_d100000_hats.ps1 6b57da47,
                                                 # test_kill_win2.expected 7d382663, test_kill_win2.sh 6f9b5cce (any other: stop)
cd $S && PY=C:/Users/nathan/Source/venv-i1098/Scripts/python.exe bash test_kill_win2.sh D:/choptuik-i1161-killtest; echo rc=$?
```

Pass: the last line is `PASS: no FAIL, 36 ok/control lines equal to test_kill_win2.expected` and rc 0. The log is
`D:\choptuik-i1161-killtest\test_kill.out`; copy it to a raw folder `I1161-win2/killtest/` (README first line `# I1161-win2/killtest: ...`)
and push it. On any `FAIL`, do not arm: the tail runs plain. `info` lines (pids, times) differ per run and are not compared.

What it does not test: the real tail's own process (a 5-thread python with a large state; the mock is a small python started
through the same `$PY`, so the launcher-and-child pair has the same shape), and the takeover's steps before and after the kill (the Mac
mock covers them). Its own checks were exercised on a Mac with a POSIX emulation of the Windows calls (`win2/test_kill_win2_emu.sh`;
outputs in `win2/test_kill_win2_emu/`): the clean run passes, and each planted fault in the emulated kill fails it (`order`:
cmd.exe ended after its tree, so `tail.done` appears; `wide`: the kill reaches the decoy; `noop`: a kill that ends nothing and says it
did; `child`: a kill that ends the python and leaves its child, and says all ended). That shows the script's checks can fail. It does not show that the PowerShell works: that is what win2's run is for.

## 3. Arm it (once, before 2026-12-06 22:09 UTC; the tail must be running)

Only after section 2a has printed `PASS` on win2 and its `test_kill.out` is pushed (t5's gate 2). Section 2a itself is run only
after t5 has passed the rehearsal (gate 1) and the expected-saving statement (gate 4); if either fails, it is not run and the tail
stays plain.

Pins, on raw origin/main (`I1161-mm5/hats`):

| file | blob |
|---|---|
| `win2/start_d100000_hats.ps1` | 6b57da47aaf9bbd53864b450ffb1d271d2ec6479 |
| `win2/d100000_hats_win2.sh` | 794ace1b915974a24bf6450093121b41566b1159 |
| `win2/kill_tail.ps1` | a328a611ef13ff37d9ee5d992bb0a824bd892557 |
| `tools/patch_hats.py` | 070e54453b37bff9abbf0126caa57604f9ef6768 |
| `tools/patch_hats_check.py` | 405e522d7dcdc231c3291f89b199b2ffb2d96193 |
| `tools/hats_resid.py` | 53ff1a158108969365946cd7f539a8be39e69f2d |
| `tools/hats_reconverge.py` | 886c8f242af9763de7ed6e04f815ec0b6c18d10f |
| `refit_d100000.csv` | 1795b1ddb904b25427d43d73264c41fd39005846 |

The script fetches and blob-checks every one of them itself. Only the ps1 has to be fetched by hand. In PowerShell:

```powershell
$d  = 'D:\choptuik-i1098-raw-live\I1098-win2\ladder\D100000'
$sh = 'C:\Program Files\Git\bin\bash.exe'
& $sh -c "git -C /d/choptuik-i1098-raw-live fetch -q origin && git -C /d/choptuik-i1098-raw-live show origin/main:I1161-mm5/hats/win2/start_d100000_hats.ps1 > /d/choptuik-i1098-raw-live/I1098-win2/ladder/D100000/start_d100000_hats.ps1"
& $sh -c "git -C /d/choptuik-i1098-raw-live hash-object --no-filters /d/choptuik-i1098-raw-live/I1098-win2/ladder/D100000/start_d100000_hats.ps1"
```

The last line must print `6b57da47aaf9bbd53864b450ffb1d271d2ec6479`. Then the dry run, which launches nothing:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "$d\start_d100000_hats.ps1" -DryRun
```

It fetches the script by its pin, runs it with `HATS_DRY=1` (blob-checks the tools, makes the hats state from the tail's own
start state `h13_M48_ph.npz` with the real far rows and checks it independently, walks the running tail's process chain without
ending it), writes `d100000_hats.cmd` and prints it. Expect `launch checks passed, d100000_hats.cmd written` and
`DryRun: nothing launched`, and in `hats\hats.log` the line `launch: tools and CSV blob-checked; the start state (blob 46a18250) takes the hats 15,17 (check: written hats vs the CSV ... (bar 1e-100) ...)` and
`launch: the tail's chain found, nothing ended: python <pid>; ...`.

| exit | meaning |
|---|---|
| 0 | checks passed |
| 3 | `hats_driver.log` exists (re-arming needs `-Restart`), or `hats.took_over` exists |
| 4 | the script's blob differs from the pin, or `h13_M48_ph.npz` is missing, or the patch or its check failed (`hats\launch_patch.log`, `launch_check.log`) |
| 5 | no tail chain found (`hats\launch_walk.log`): the tail is not running, or it is not the chain `kill_tail.ps1` expects |

If the dry run fails, do not arm. The plain tail goes on untouched.

Arm:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "$d\start_d100000_hats.ps1"
```

It prints `d100000_hats cmd.exe pid N return 0`. It is launched like the tail itself (Win32_Process.Create under
`conhost --headless`, outside any terminal), so it survives a closed session. Its output goes to `hats_driver.log`; the log
that matters is `hats\hats.log` (also copied into `run.log` with a `hats:` prefix). Check it:

```powershell
Get-Content "$d\hats\hats.log" -Tail 8
```

It must end `armed: hats 15,17, the tail ends at h13's end`, then each hour `waiting for h13's end: <h13 outer line>`.

## 4. What the log shows at the boundary

In order, in `hats\hats.log`:

1. `h13's end seen in tail/rls.log`
2. `h13 state check rc 0: h13 released at outer N, Delta ...`
3. `patch_hats rc 0, check rc 0 (check: written hats vs the CSV ... )`
4. `ending the plain tail: its h15 outer 0 target solve is discarded`, then `kill_tail rc 0`
5. `re-converge at the hats (hats_reconverge.py, cap 216000 s)`; its log is `hats\reconverge.log`, its NK steps `hats\reconverge_nk.jsonl`
6. `re-converged, target |F| X (gate 1e-48): the tail goes on from the hats`
7. in `run.log`: `tail: start at 5 threads from h13_hat_rc.npz`; the job's output is `hats\rls_restart.log`; its records go to `tail\release_ls.jsonl` as before

At step 2, `rc 1` (state unreadable after 12 tries), `2` (h13 ended unreleased) or `3` (too late: another harmonic has a record
or a step state) means no takeover: the plain tail runs on and the script exits.

The pusher `d100000_tailpush.cmd` copies the whole OUT folder, so `hats\` (logs, the hats states) and `tools\` go to the raw repo
with the rest. It stops at `tail.done` or 800 h. The cmd of the hats run writes `tail.done` only if `hats.took_over` exists, that is,
only after the takeover.

## 5. Disarm (before the boundary), or stop a takeover

Before the takeover the hats driver is a separate chain from the tail, so ending it leaves the tail untouched:

```powershell
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'd100000_hats' -and $_.ProcessId -ne $PID } |
  Select-Object ProcessId, Name, @{n='cmd'; e={$_.CommandLine.Substring(0, [Math]::Min(110, $_.CommandLine.Length))}}
taskkill /T /F /PID <the cmd.exe whose command line has d100000_hats.cmd>
powershell -NoProfile -ExecutionPolicy Bypass -File "$d\tools\kill_tail.ps1" -RunLog "$d\run.log"   # prints the tail's chain, ends nothing
```

(`$d\tools\kill_tail.ps1` exists after the dry run.) After `hats.took_over` exists, ending the
hats chain ends the restarted job; resume it as in 6.

## 6. By hand (what the script does, command by command)

Git Bash, from anywhere:

```bash
export PATH=/usr/bin:/bin:/mingw64/bin:$PATH HP=C:/Users/nathan/Source/choptuik-nk/hp SITE=C:/Users/nathan/Source/site_d100k \
  PY=C:/Users/nathan/Source/venv-i1098/Scripts/python.exe HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
export PYTHONPATH=$SITE
O=/d/choptuik-i1098-raw-live/I1098-win2/ladder/D100000; cd $HP
H13=$O/tail/release_ls_h13_D100000.0000.npz
$PY $O/tools/patch_hats.py $HP $H13 $O/hats/h13_hat.npz $O/hats/refit_d100000.csv --k=15,17 --kind=far
$PY -I $O/tools/patch_hats_check.py $H13 $O/hats/h13_hat.npz $O/hats/refit_d100000.csv --k=15,17 --kind=far
$PY -u $O/tools/hats_reconverge.py $HP $O/hats/h13_hat.npz $O/hats/h13_hat_rc.npz 15 --kmax=23 --threads=5 \
  --nk_pc=${H13%.npz}_pc.npz --nk_log=$O/hats/reconverge_nk.jsonl
$PY -u $O/tools/hats_resid.py $HP $O/hats/h13_hat_rc.npz 15 --kmax=23 --threads=5     # target |F| must be at most 1e-48
```

Resume the tail from any state the script left (no wait, no kill; `HATS_RESUME_HARM` defaults to `15,17,19,21,23`; the
preconditioner defaults to `<state>_pc.npz`, else `HATS_RESUME_PC`):

```bash
cd $O && HATS_RESUME=$O/hats/h13_hat_rc.npz THREADS=5 bash d100000_hats_win2.sh $O                  # the hats start
cd $O && HATS_RESUME=$H13 THREADS=5 bash d100000_hats_win2.sh $O                                     # the plain start from h13
cd $O && HATS_RESUME=$O/tail/release_ls_h15_D100000.0000.npz HATS_RESUME_HARM=17,19,21,23 THREADS=5 bash d100000_hats_win2.sh $O   # after h15's state
```

Run these under the same hidden launch as the arming (a `.cmd` through Win32_Process.Create), or the job ends with the terminal.
The script ends with the tail's own end (kmax_rule.py, the k* stage), copied line for line from `d100000_tail_win2.sh`.

## 7. Posted before the run (#1161), and where the numbers go

Hats, bars and the h17 criterion are in the #1161 comment of 2026-12-05 (mm5, "hats"). The hats are the far rows of
`refit_d100000.csv`. Scores after the run: h15 by its outer-0 pending and by the k* stage's re-converged h15 against the hat; h17 by
its outer-0 pending minus the carried h15 pending, the bands posted before the run.

## 8. What was verified, and what was not

| piece | how | where |
|---|---|---|
| `patch_hats.py`, its independent check, `hats_resid.py` | `controls.sh`: 30 controls at D 50000, every output equal to the stored one; mutated hat, mutated old value, wrong D, moved h13, changed array each fail | `controls/` |
| the script's logic (`takeover`, fallbacks, options, tail end) | `win2/test_hats_mock.sh` on a Mac with stubs for the Windows calls: 78 checks over 18 scenarios, each failure path forced once (S9b: a survivor reported by the kill, rc 4, ends the takeover; S9c: its control) | run it with `bash test_hats_mock.sh` (header says how) |
| the real pipeline on win2's real start state | on a Mac, with the stored `h13_M48_ph.npz` (blob 46a18250): the CSV's `patch_vs_hat` matches, so the launch checks will pass | `hats/` of this folder |
| `hats_reconverge.py` end to end | rehearsal at D 50000 on mm5 (bars written 2026-12-05 07:37 UTC, before the run) | `rehearsal_D50000/` |
| the kill and the wait on mock tails | `win2/test_kill_win2.sh` (section 2a): NOT yet run on win2. Its own checks: Mac emulation, clean pass and four planted faults each fail | `win2/test_kill_win2_emu/` |
| `start_d100000_hats.ps1`, `kill_tail.ps1`, `taskkill`, `conhost`, `headroom` | NOT verified on Mac. Verified only by `-DryRun` on win2, which runs the real chain walk and the real tools but ends nothing and does not exercise the kill, the headroom wait or the launch | section 3 |

The kill itself is run for the first time at the boundary, unless section 2a has passed on win2 first (it must before arming). Its
failure modes are covered by the script (exit 6, the marker put aside, a `tail.done` moved aside), by the mock with stubs, not on
Windows, and its Windows behavior by section 2a's mock tails.
