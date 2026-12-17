# I382-win2: win2's own save, reload and compare of lemma 6a(5)'s B at p̂ (lemma6_jump_M.py)

Machine win2 (Core Ultra 7 265K, Windows 11), one process, BelowNormal, OMP/OPENBLAS/MKL threads 1. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/382 (coordinator t5, m433; #381's closing comment 7795219456). Written 2026-12-17 05:28 UTC, before the run.

**Versions.** Checkout D:/choptuik-large-d at main 02dd559d (holds 56614228). Python 3.14.10 (venv-i1239), python-flint 0.9.0, FLINT 3.6.0. Raw worktree D:/choptuik-raw-i1070 at origin/main 0b37759f9, sparse rules with `/I104-win2/` and `/I381-mac/`.

**Why.** #382 as written cannot run on main (I104's B has no `lohner_order`; #381's closing comment), so it runs as a save, reload and compare on win2 at p̂, against `I381-mac/` (the Mac's run of the same command).

**Inputs.** `I104-win2/A_M2_6a_M5_sub1e-18.json` (box) and its `p` list as `--x` (the same six numbers as `I381-mac/p5.txt`).
Command J: `lemma6_jump_M.py --M=5 --box=<box> --x=<P5> --rp=0.08 --k=20`, run from D:/choptuik-large-d/solver/proof by `run382.ps1` (copied here; `exits.txt` has each step's exit code and UTC time).

**Steps and expected results** (from the order):
1. save: J `--save-B --json`. Expect "midpoints identical 760, radii identical 760".
2. loadB: J `--load-B` of that B. Expect "loaded B (exact): 760 real balls, 760 radii as stored".
3. compare_own: `--compare-rho6a=<1>,<2>`. Expect exit 0, equal balls.
4. compare_mac: `--compare-rho6a=I381-mac's JSON,<1>`. Equal if #1159's same-bits claim covers this run; otherwise the difference is the finding (report both ρ₆ₐ balls; no rerun).
5. reload_check_I104: `--reload-check=I104-win2/B_M5_sub1e-18.json`. Expect radii up to about 5.3e-9 larger and the exact copy reproducing them.
6. `xb_equal.py`: json equality of the `X` and `B` fields of `I381-mac/B_M5_sub1e-18_phat.json` and win2's B. Equal if the same-bits claim covers it.
Stop at the first failing step among 1, 2, 3 and 5 (4 and 6 are findings, so they do not stop the run).

**Predictions, registered before the run:** steps 1, 2, 3 and 5 as expected (about 90%). Step 4 equal (about 50%) and step 6 equal (about 50%): the Mac and Windows both run FLINT 3.6.0 (Mac version not checked yet) but Lohner integration and the ball arithmetic may take different paths through libm. Wall about 10 min.

## Results (steps ran 05:28:21 to 05:41:46 UTC; written from the clock at 05:43 UTC)

All six steps exit 0 (`exits.txt`). The step logs were written by PowerShell as UTF-16; they are converted here to UTF-8 (content unchanged).

| Step | Result | Expected |
|---|---|---|
| 1 save (798 s) | "saved B reloads: 760 real balls, midpoints identical 760, radii identical 760 (largest relative inflation 0.00e+00)"; ρ₆ₐ = 2.105e-01 < 1; max radius of B 3.34e-05 | as expected |
| 2 loadB (2 s) | "loaded B (exact): 760 real balls, 760 radii as stored, the others up to 0.00e+00 larger" | as expected |
| 3 compare_own | exit 0, "equal balls: True", radius, midpoint and upper end differences 0 | as expected |
| 4 compare_mac | exit 0, "equal balls: True", all differences 0 | equal if same bits: **equal** |
| 5 reload_check_I104 | I104's B (decimal format): 0 radii as stored, the others up to 5.257e-09 larger; exact copy: 760 of 760 identical; "EXACT COPY REPRODUCES THE LOADED B" | up to about 5.3e-9 |
| 6 X and B fields vs `I381-mac/B_M5_sub1e-18_phat.json` | X equal, B equal | equal if same bits: **equal** |

ρ₆ₐ ball (win2 = Mac): [0.21050559791766873913854744733183781439379314118600244130252726914286219091718043716829826514437114449699 ± 4.23e-97] (digits as in the JSON's `rho6a`).
The whole of win2's `B_M5_sub1e-18_phat.json` and `lemma6a_M5_sub1e-18_phat.json` equal the Mac's except the `sec` field (win2 798.35 s, Mac 2197.31 s): `B`, `X`, `balls`, `steps`, `lohner_order` and `rho6a_ball` are equal as JSON.
Mac versions (`I381-mac/versions.txt`): python 3.14.7, python-flint 0.9.0, FLINT 3.6.0, macOS arm64. win2: python 3.14.10, python-flint 0.9.0, FLINT 3.6.0, Windows 11 (x86-64).

**Predictions against the result:** steps 1, 2, 3, 5 as expected (yes). Steps 4 and 6 equal (predicted about 50% each): both equal. Wall predicted 10 min, was 13.4 min.
Nothing disagrees with #381's text. ρ₆ₐ at p̂ is 0.2105056 on win2 as on the Mac, against 0.2081 in #196 (win2, older code); that spread was already flagged in #381 and is not explained here.
