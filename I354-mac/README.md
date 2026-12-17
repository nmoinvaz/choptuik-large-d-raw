# I354-mac: independent review of Lemma B3.7's Gevrey certificate (M = 1), logs and records

- Machine: MacBook Air (Apple M5, Mac17,3, macOS 27.0.1), Python 3.14.7, mpmath 1.3.0, python-flint 0.9.0 (only through
  `b3_outer_m1.py` and the certificate).
- Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/354 (part 1, B3.7's Gevrey certificate).
- Code: `solver/proof/review_354/` (`phi_prime.py`, `outer_rec.py`, `review.py`) of choptuik-large-d, branch
  `wip/i354-gevrey`: commit c62393ee for `run_i354.sh`, 5a3dd419 for `run_i354_compare.sh`. Notes: `notes/P2_remaining.md` §8.

| file | what it holds |
|---|---|
| `run_i354.sh` | the commands: the review on the three configurations, then the three controls |
| `review_all.log`, `review_all.json` | (C1)–(C5) for centre ρ 0.75, centre ρ 1.05, light cone ρ 1.05; all pass, exit 0 |
| `review_mutate_m0.{log,json}` | control K1, ‖D₀‖/10 in Φ′: (C3) and (C5) fail, exit 1 |
| `review_mutate_drop_mu_m.{log,json}` | control K2, ½(1 + t)μm dropped from Φ′: (C3) fails, exit 1 |
| `review_mutate_sign.{log,json}` | control K3, sign of [UΔ]_k flipped in the recursion: (C4) fails, exit 1 |
| `exit_codes.txt` | the four exit codes |
| `run_i354_compare.sh` | after the review's own results were committed: the certificate's four commands, then `compare.py` and its control |
| `cert_{rho0.75,rho1.05,lc_rho1.05,mutate_m0}.log`, `cert_exit_codes.txt` | `b3_gevrey_certificate.py` rerun here: exit 0, 0, 0 and 1 (`--mutate=m0`), each identical to the log committed beside it |
| `compare_all.log` | `compare.py`: the certificate's t1 and V replicated and re-checked (T1), its terms against Φ′ (T2), audited (T3), and the printed 2Φ intervals (T4); exit 1, because (T4) fails at the upper end of two printed intervals |
| `compare_mutate_widen_centre1.05.log` | control of (T4): both ends moved out by 10⁻⁴ on the configuration where (T4) passes; exit 1 |
| `compare_exit_codes.txt` | the two exit codes of `compare.py` |
| `first_run/` | the first run (commit 66c23bf7): (C4) failed on lc ρ 1.05 because G_k(1), zero by the gauge, has no relative difference (0 against 10⁻⁹⁴); the metric was changed in c62393ee |

`sector_m3/`: part 2a of #354, lemma S(3) and lemma 6b₀(3) reviewed by a second implementation in mpmath intervals
(`solver/proof/review_354/sector_m3/`, branch `wip/i354-sector-m3`, code at 265640aa; notes `notes/P2_remaining.md` §9).
`run_sector_m3.sh` runs `review.py --scan` (exit 0) and its five controls `--mutate=coef|drop|rp|sector|series` (each
exit 1); `exit_codes.txt` has the six exit codes, and each run has its `.log` and `.json`.
After those were committed, the certificate's own M = 3 commands were rerun from `solver/proof/` of the same branch
(python 3.14.7, python-flint 0.9.0, FLINT 3.6.0; `cert_exit_codes.txt`): `lemma6_sector_M.py --M=3 --rp=0.1 --k=20
--box=1e-6 --Z=0.004489 --json=cert_sector_M3.json` (exit 0; JSON equal to `lemmas_M_runs/`'s, log equal but for the
wording of the structural-order line), `--M=3 --scan --json=cert_scan_M3.json` (exit 0; equal but for the timings), and
the `mutations_M.py` entries `S_series_M3`, `S_series_M3_box` (`--mutate=series`, exit 0: caught) and `S_control_rp`
(`--rp=0.13 --k=10`, exit 2: fails), each to `cert_<name>.log`. `compare.log` and `compare.json` are
`review_354/sector_m3/compare.py` at 0c66f3b9 (exit 0): the two implementations entry by entry (§9.3).
