# AC75d-sprite3: a second implementation of the non-radial modes of the γ = 7/5 implosion profiles r⁽³⁾ and r⁽⁵⁾, ℓ = 1–10, and its comparison with the first

Machine: a Fly sprite (sprite 3, Linux x86-64), 2026-12-11 18:46–20:12 UTC; reviewed and partly rerun on an M5 MacBook Air (arm64 macOS) the same day.
Code: choptuik-large-d `solver/harmony/implosion/nr2/` (its scripts find this folder through NR2_RAW, default the raw clone beside the checkout). It shares no code with `euler_nonradial_*.py`; it shares the r⁽ⁿ⁾ values, the sonic-point series of `shoot_mp.manifold` and the variables.
Numerical evidence; nothing here is certified.

- `main/`, `main_v1_unscaled/`, `d0_extra/`, `d12_extra/`, `pilot/`: float64 eigenvalues of the collocation (`sweep.py`) over resolutions N′ and domains.
- `polish/`: the eigenvalues polished in 192-bit arb (`polish_all.py`, `polish_extra.py`); `final_eigenvalues.json` is what `nr2_csv.py` reads.
- `logs/`: the run logs; `logs/final/` and `logs/checks.txt` are the final check runs.
- `compare.md`: `compare.py`'s comparison with `data/implosion_nonradial_counts_r3r5.csv` and `implosion_nonradial_pair_l.csv`.
- `mac_rerun/`: the Mac's rerun of the derivation checks, the profile checks, the controls and the comparison (`summary.txt`, one `.out` per check), and a fresh float sweep of r⁽³⁾ at ℓ = 2 (`sweep_n3_l2/`). `final_mut_control.json` is the final file with one value moved by 1e-6, on which `nr2_csv.py` must exit 1. Paths are shortened to CHECKOUT, MAC_OUT, RAW and VENV.
