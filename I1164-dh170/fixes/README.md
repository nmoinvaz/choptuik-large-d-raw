# I1164-dh170/fixes: t5's review items F1, F2, F4, the b5_label and xi 0.3 regenerations, with controls

Machine: dh170-fedora (Linux x86-64, python 3.14.10, numpy 2.5.4, python-flint 0.9.0, FLINT 3.6.0). Only this machine was run.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1164 (second order by t5, 4 Dec 2026, from review comment 7403858216).
Branch: `wip/i1164` at efcd81e9 (11 commits on 5f1dc10d). Scripts are copies of what ran; the code is in the branch.

| path | what |
|---|---|
| `pow_samples.{py,txt}`, `call_audit.txt` | detla pow against arb on the exponents the scripts use; the audit of every exempt ball call |
| `f1/` | F1: the 15 `**` sites routed to `la.pow_arb` (`pow_audit.py`, `survey.py`, `binds.py`), audit of every chain command (`audit_*.json`), `c3/` b5_bounds before and after, `regen/` the cascade reruns (b5_bounds, b5_jump x3, b5_threshold, b7_ift x3, b5_path, b7 mutations), `jdiff.py` leaf comparison |
| `f1/radii_probe.{py,txt}` | the 1.3e-9 leaf move: the same 21 leaves move for a 6e-58 and a 1e-51 change of the last cell radius, so it is a step |
| `f2/` | F2: radius of each exempt ball call over the commands that reach it (`table.py`) |
| `f4/` | F4: numpy (old path) against flint on every chain command (`cmp_chains.txt`, `chains/`), detla/old radius ratios (`ratios_chains.txt`, `audit_gu_*.json`, `gamma_ratio.txt`), mutation controls (`mut_*`), check_numbers selftest |
| `f4/step5/` | step 5 stage 1 (52 ids) run in flint and in numpy mode from a `git archive`, the comparison tables, exits and step logs |
| `f4/control_EFG/` | chains E, F, G in numpy mode at the pre-routing tree against the routed tree's numpy hashes |
| `f4/start_radius/` | the p-hat start-box radius of the xi 0.3 pilot under four BLAS and mode configurations |
| `xi03/out`, `out_v`, `rep` | the regenerated xi 0.3 pilots (default environment, the verbose x-hat log, and a repeat with `OPENBLAS_CORETYPE=Nehalem OPENBLAS_NUM_THREADS=1`) |

The chain-hash rerun at the branch head is `../ball/hashes/hashes_dh170_efcd81e9.txt` (comparison `cmp_b183eaf8_efcd81e9.txt`, 964 s at `--procs=3`); `f1/hashes_AD/` holds the numpy and flint hashes of chains A to D before and after the F1 edits.
