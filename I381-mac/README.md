# I381-mac: lemma 6a(5)'s B saved exactly by --save-B and reloaded bit for bit by --load-B

Machine: the coordinator's MacBook Air (Apple M5, 10 cores, shared with other work; runs at nice 10, one process).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/381. Code: choptuik-large-d branch proof/i381-exact-b,
b0f02c77 for the fresh run (lemma6a_M5_sub1e-18_phat), 053e50e2 for every other command (its save and load
code is b0f02c77's). Versions: versions.txt.

Inputs: I103-macm3/A_M2_6a_M5_sub1e-18.json (#103's Krawczyk sub-box 1e-18) with --x = its "p" (p5.txt), --rp=0.08
--k=20, as #184 ran it; I184-macm3/B_M5_sub1e-18_phat.json (#184's B, the 7a36683 format, no lohner_order).

Written before the runs. Pass criteria (a miss is reported, not fixed):
  1. The fresh run (--save-B, --json) exits 0, and its "saved B reloads" line has every midpoint and every radius of
     the 760 real balls identical to the computed ones.
  2. The --load-B run of that B exits 0 and prints "loaded B (exact): 760 real balls, 760 radii as stored", and
     --compare-rho6a of the two JSONs exits 0 with equal balls.
  3. Control: the same B converted to the 7a36683 format (to_7a36683.py) reloads with radii up to about 5.6e-9 larger
     (#110), and --compare-rho6a of the in-memory and that reload exits 1: the reload moves rho_6a's upper bound up, so
     its ball does not contain the in-memory one, though its upper end is on the safe side.
  4. lemma6_jump_M.py --reload-selftest exits 0, and so does each of its mutations (radbit, midulp, plain, decimal:
     exit 0 means the mutation was caught).

Results (all on this Mac, python-flint 0.9.0, FLINT 3.6.0; exits in exits.txt, logs beside them):
  1. Met. lemma6a_M5_sub1e-18_phat.log: "saved B reloads: 760 real balls, midpoints identical 760, radii identical 760
     (smaller 0, largest relative inflation 0.00e+00)". rho_6a = [0.21050559791766873913854744733... +/- 4.23e-97] < 1,
     |H| <= 64.7, |G_slow^-1| <= 5.24, max radius of B 3.34e-05, 615 steps, 2197 s (heavy load from other work). The
     exit status was not recorded (exits.txt says why); the log and the JSON show ok.
  2. Met. lemma6a_M5_sub1e-18_phat_loadB.log: "loaded B (exact): 760 real balls, 760 radii as stored";
     compare_mem_loadB.log: equal balls, exit 0.
  3. Met. B_M5_sub1e-18_phat_7a36683.json (to_7a36683.py) reloads with every radius larger, by up to 5.51e-9
     relative; its rho_6a is 6.849e-11 higher with the same radius, so compare_mem_load7a36683.log says "contains:
     False", exit 1, upper end on the safe side.
  4. Met. reload_selftest.log exit 0 (760 planted balls identical; the 7a36683 decimals reload up to 5.576e-9 wider,
     the arb strings up to 8.4 times); radbit, midulp, plain and decimal each exit 0 (caught).
Also: reload_check_*.log, the stored B files in their own format and as exact copies. The 7a36683 decimals of I103
(#103), I104 (#104) and I184 (#184) reload every radius larger, by up to 5.453e-9, 5.257e-9 and 5.453e-9 relative; each
exact copy gives back all 760 balls; with --mutate=plain (the bare constructor) 377 of I103's 760 radii come back
identical and the rest up to 1.861e-9 larger (exit 0: caught).
