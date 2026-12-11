# AC75e-sprite3: real-L continuation of the polar non-radial modes of r^(3)(7/5) (nr2 collocation, arb-polished), the L = 0 spectrum, and the first code's E at real L

Machine: a Fly sprite (sprite 3, Linux x86-64, python-flint 0.9.0), 2026-12-11 20:33–21:20 UTC; checks rerun on an M5 MacBook Air (arm64 macOS) the same day.
Code: choptuik-large-d `solver/harmony/implosion/nr2/lpath*.py`, in main from 7c0547852 (the runs were made with it uncommitted on main 205a115a). notes/HARMONY.md, "The ℓ = 1 branch at L = 0", states the result.
Step 4's raw files (NR2_RAW) are in AC75d-sprite3.

Files
- path_A_N151.jsonl, path_A_N201.jsonl: path A (the l = 1 zero 0.71882, L = 2 down to 0), 126 points each, float64 and arb-polished (34 digits printed).
- path_B_N151.jsonl, path_B_N201.jsonl: path B (the radial 0.72717, L = 0 up to 2).
- path_Asmall_N151/N201.jsonl, path_Bsmall_N201.jsonl: the same paths at L = 1e-4 ... 1e-2 (and 0).
- track_A_overlap/nearest.jsonl, track_B_overlap/nearest.jsonl: the other trackers (float64, N' = 201). trackU_from1, trackU_from0, trackU_fromm0.2768: other radial eigenvalues continued upward.
- spectrum_real.json: real eigenvalues vs L at N' = 151, 201, 251 with convergence flags.
- first_E_spectrum.jsonl: zeros of the first implementation's E on [-0.3, 1.1] at ten L. first_E_vs_nr2_A/B.jsonl: E's root nearest each nr2 path value. first_E_follow_A.jsonl: E's root continued in L. first_E_smallL.log: E roots at L = 1e-3, 1e-4, 1e-5.
- logs/: every run's log (verify_*.log hold the exit codes of the checks); tables/: lpath_A.csv, lpath_B.csv (all 126 points of each path), tables.md.
- mac_rerun/: the Mac's rerun (summary.txt): arb assembly, planted controls and their selftest, the L = 0 checks and two mutations (exit 1), the perturbation slopes and their mutation, the first code's check and its shift control, and paths A and B at N' = 151 again (paths/), which agree with the first run to 1.5e-24 (A) and 6e-22 (B), cmp_paths.log. Paths are shortened to CHECKOUT, MAC_OUT and VENV.
