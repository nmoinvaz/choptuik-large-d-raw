# I354-mac: independent review of Lemma B3.7's Gevrey certificate (M = 1), logs and records

- Machine: MacBook Air (Apple M5, Mac17,3, macOS 27.0.1), Python 3.14.7, mpmath 1.3.0, python-flint 0.9.0 (only through
  `b3_outer_m1.py` and the certificate).
- Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/354 (part 1, B3.7's Gevrey certificate).
- Code: `solver/proof/review_354/` (`phi_prime.py`, `outer_rec.py`, `review.py`) of choptuik-large-d, branch
  `wip/i354-gevrey`, commit c62393ee for the runs here. Notes: `notes/P2_remaining.md` §8.

| file | what it holds |
|---|---|
| `run_i354.sh` | the commands: the review on the three configurations, then the three controls |
| `review_all.log`, `review_all.json` | (C1)–(C5) for centre ρ 0.75, centre ρ 1.05, light cone ρ 1.05; all pass, exit 0 |
| `review_mutate_m0.{log,json}` | control K1, ‖D₀‖/10 in Φ′: (C3) and (C5) fail, exit 1 |
| `review_mutate_drop_mu_m.{log,json}` | control K2, ½(1 + t)μm dropped from Φ′: (C3) fails, exit 1 |
| `review_mutate_sign.{log,json}` | control K3, sign of [UΔ]_k flipped in the recursion: (C4) fails, exit 1 |
| `exit_codes.txt` | the four exit codes |
| `first_run/` | the first run (commit 66c23bf7): (C4) failed on lc ρ 1.05 because G_k(1), zero by the gauge, has no relative difference (0 against 10⁻⁹⁴); the metric was changed in c62393ee |
