# I364-sprite/lcj2: Lemma J at M = 3, full-mode Lemma LC(3), lemma S(3) and the levers with the u* cap (numerical evidence and certificates) (final, matching point 0.003495)

Machine: Fly sprite (x86-64 Linux, 8 cores), `~/venv` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, numpy), under `nice -n 10`,
2026-12-23 03:35 to about 06:05 UTC. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364
Branch `wip/i364-lemmaj3` of the main repository; write-up `proof/B3_scope.md` section 17; scripts `solver/proof/b8m3_lc.py`
(`--outer=full --zb`), `b8m3_lcj.py`, `b8m3_lcj_probe.py`, `b8m3_sigma.py`.

| Folder or file | What it holds |
|---|---|
| `forecast.md` | the forecast (03:42 UTC, before any scan) and its score (05:20) |
| `lc/scan_<ln n>_<Z_B>.jsonl, .log` | `b8m3_lc.py scan L --M=3 --box=uniq --outer=full --zb=Z`: closure records; `closes` is the slack (1.1, 1.5) or null |
| `lc/lip_<ln n>_<Z_B>.jsonl, .json, .log` | the same with `lip`: record with the Lipschitz contraction, and the saved matrix (`b8m_lc.py --lipcheck`) |
| `lc/scan_k06_180.*` | the default radius kappa_1 = 0.6 at ln n = 180 (Z_B = 0.003489) |
| `lc/monotone_66_*`, `exponents_*`, `check_M3.log`, `arc15_default.*`, `ctl_exits.txt` | Lemma D' at M = 3 (and its `nmono` control), exponents, `check`, the default-path control |
| `lcj/` | `b8m3_lcj.py` outputs (json, mutation logs) at M = 1 and M = 3, `lemmaS_*` records |
| `jarc/` | arc records and J-arc outputs (M = 1 ln n 45, M = 3 ln n 20) |
| `inner/`, `levers/` | `n0_inner.py` rows at u* = 0.003, 0.0034, 0.00347, 0.005, 0.0055 (M = 3) and 0.0092 (M = 1); `n0_levers.py levers` tables and the control |
| `lemmaS/` | `lemma6_sector_M.py` logs, M = 3 (r_p 0.10 to 0.14, k = 8, 12, 20) and M = 1 (control) |
| `m1ctl/` | the M = 1 controls: `m1check`, `--zb` 0.0101, 0.0090, 0.0095, `--kappa1=0.6/73.89`, `b8m_lc.py` at ln n = 45 |
| `sigma/`, `probe/` | `b8m3_sigma.py` and `b8m3_lcj_probe.py` logs with their mutations |
| `final/` | the quick checks rerun from the committed tree (`exit_codes.txt`) |
| `runscan.sh`, `runlip.sh`, `final_checks.sh`, `show.py` | the launchers |

The first runs in `lcj/` (`j3_100_0.0033_*`, `j3_*_0.00345_*`, `j3_*_0.00348*`) are at smaller Z_B than the certified 0.003495 and are kept for the table
(theta 0.15584 at 0.0033, 0.16467 at 0.00345, 0.16648 at 0.00348). `lc/lip_*_0.003495.*` are the certified records.
