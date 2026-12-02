# I1150-mac: the angle of the null-energy-condition lines on stored critical solutions, D 3.04315 to 1000

Machine: the Mac (Apple silicon, macOS 27), one process at nice 10. Python 3.14.7, numpy 2.5.4, sympy 1.14.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1150

The paper: C. Ecker, F. Ecker, D. Grumiller, "Angle of null energy condition lines in critical spacetimes",
PRD 112, L021505 (2025), arXiv:2411.09233. Its formula is α = 2 arccot(D − 1). No new solves: every state is a stored
one, read from this repository.

## Files

| file | what it is |
|---|---|
| `nec_map.py`, `map.txt` | the map from hp's fields to the paper's, checked with sympy (exit 0) |
| `map_sign.txt`, `map_factor.txt`, `map_dim.txt`, `map_tau.txt` | its four controls (`--mutate=sign`, `factor`, `dim`, `tau`), each exit 1 |
| `formula.py`, `formula.txt` | α(D) and α(D + 0.1) − α(D) |
| `fetch_states.sh`, `states.sha256` | fetches the 18 states into `states/` and checks their sha256 |
| `nec_angle.py` | the measurement per state (one JSON line); its docstring gives the method and the pass criterion |
| `run_all.sh`, `run_all.log` | all states, the flip3 control and the recursion control; 54 runs, every exit 0 |
| `runs.jsonl`, `flip3.jsonl`, `mutate_rec.jsonl` | the records of the three |
| `nec_report.py`, `report.txt` | the verdict per D, exit 0 when every row passes and every control fires |
| `nec_angle.csv` | the issue's columns, one row per D |
| `nec_angle_detail.csv` | each row's error terms, the cross-check, the series and the controls |

To rerun, from this folder: `bash fetch_states.sh <raw clone>`, then `bash run_all.sh` (set `PY` to a Python with
numpy), then `python3 nec_report.py .`.

## The states

The prediction (issue comment 7351191069) listed `I652-mac/out/sm_eta1_D10.0625_M32.npz` for D 10. That state is the
sigma-model's (five fields, I652-mac/README.md), not hp's scalar field, and it fails `nec_angle.py`'s layout check. No
scalar state in hp's layout is stored near D 10, so D 8 (`T79-win/m64_D8.0000.npz`, `down_D8.0000.npz`) replaces it.
The D 20 and D 40 states are at D 20.043653 and 40.020065; the formula is evaluated at each state's own D.

| D | state of record | second state | what the second state changes |
|---|---|---|---|
| 3.04315 | `I945-win2/leg/states/lowD343_D3.043150_M384.npz` | `…_M320.npz` | M 384 vs 320 |
| 3.5 | `T39-win/hp/data/lowD_states/lowDvh_D3.5000_M128.npz` | `T35-win/…/lowDvh_D3.5000_M80.npz` | M 128 vs 80 |
| 4 | `T45-win/hp/data/lowD_states/d4hm15_D4.0000_M192.npz` | `…_M128.npz` | M 192 vs 128 |
| 5 | `T79-win/m64_D5.0000.npz` | `T79-win/down_D5.0000.npz` | M 64 vs 48 |
| 8 | `T79-win/m64_D8.0000.npz` | `T79-win/down_D8.0000.npz` | M 64 vs 48 |
| 20.043653 | `I254-mac/states/up2_D20.0437_M48.npz` | `I1088-mac-a/form_s/states/s_D20.0437.npz` | M 48 (form A) vs 32 (form S) |
| 40.020065 | `I254-mac/states/up7_D40.0201_M48_kf13.npz` | none | |
| 85 | `T138-win2/chain/anm_pin3_D85.0000.npz` | none | |
| 250 | `I1098-mac-a/ladder_records/D250/release_ls_h31_D250.0000.npz` | `I1088-mac-a/form_s/j250_held/jump_s_D250.0000.npz` | horizon series order (ks) 422 vs 257, M 32 both |
| 1000 | `I1098-mac-a/ladder_records/D1000/release_ls_h31_D1000.0000.npz` | `I1098-dh610/budget1000/base/release_ls_h13_D1000.0000.npz` | M 48 vs 32 |

## Error terms

- **node drop:** the change of the vertex angle when the extrapolation of σ₂ = lim (p + m)/x² uses the first 3 nodes
  instead of 4.
- **resolution:** the change between the state of record and the second state of the same D (the table above).
- `alpha_err` is the larger of the two. The pass criterion, written in `nec_angle.py` before the run:
  |α − α(D)| ≤ 3 `alpha_err` + 1e-13.

These are changes under a choice, not rigorous bounds.

## Result

From `report.txt`:

| D | α measured | `alpha_err` (kind) | α(D) | diff | diff / err | zeros | min rel v₁′ |
|---|---|---|---|---|---|---|---|
| 3.04315 | 0.910072583644 | 1.7e-04 (node drop) | 0.91032847799 | −2.6e-04 | 1.48 | 2 | 50.1 |
| 3.5 | 0.758265518539 | 1.1e-03 (resolution) | 0.761012754225 | −2.7e-03 | 2.40 | 2 | 14.2 |
| 4 | 0.643501109866 | 9.3e-08 (node drop) | 0.643501108793 | +1.1e-09 | 0.01 | 2 | 9.06 |
| 5 | 0.489947121781 | 6.2e-05 (node drop) | 0.489957326254 | −1.0e-05 | 0.17 | 2 | 5.55 |
| 8 | 0.283794164065 | 5.4e-08 (node drop) | 0.283794109208 | +5.5e-08 | 1.02 | 2 | 3.06 |
| 20.043653 | 0.104925622447 | 5.2e-07 (node drop) | 0.104925497744 | +1.2e-07 | 0.24 | 2 | 1.75 |
| 40.020065 | 0.0512466410188 | 3.9e-06 (node drop) | 0.0512444639699 | +2.2e-06 | 0.57 | 2 | 1.47 |
| 85 | 0.0238084510347 | 2.6e-07 (node drop) | 0.0238083991166 | +5.2e-08 | 0.20 | 2 | 1.35 |
| 250 | 0.0080320855063 | 4.0e-09 (node drop) | 0.00803208533168 | +1.7e-10 | 0.04 | 2 | 1.28 |
| 1000 | 0.0020020013335 | 1.6e-11 (node drop) | 0.00200200133333 | +1.7e-13 | 0.01 | 2 | 1.25 |

- Every D passes. Every control fires at every D: the formula at D + 0.1, the flip of p₁'s third harmonic (the zero
  count goes from 2 to 10 at D 3.04315 and to 6 at D 3.5, 4 and 5; at D ≥ 8 the angle changes), and the recursion
  mutation.
- The angle is an identity of hp's centre equations at O(x²) (the prediction, point 1). The measurement checks that the
  stored node fields carry it, and that the paper's assumption holds: exactly 2 simple zeros of v₁ per period at every D.
- At low D the zeros are steep. min |dv₁/dθ| / max |v₁| is 50 at D 3.04315 and 14 at D 3.5, against the prediction's
  "of order 1". The centre series' radius in x (the root-test estimate, `radius_est`) is then small: 2.2e-4 at
  D 3.04315 and 0.011 at D 3.5, against first nodes at 1.57e-4 and 0.005. This limits the extrapolation of σ₂ from the
  nodes, and it is why these two D differ from the formula by 2.6e-4 and 2.7e-3.
