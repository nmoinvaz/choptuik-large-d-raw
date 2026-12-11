# AC65b-sprite1: wave maps, the ℓ = 0 spectrum of the explicit f₀ = 2 arctan(r/√(d − 2)) at finite d and its series in 1/d

Machine: a Fly sprite (sprite 1, Linux x86-64, mpmath, sympy, python-flint), 2026-12-11 21:43–22:38 UTC; checks rerun on an M5 MacBook Air (arm64 macOS) the same day.
Code: choptuik-large-d `solver/harmony/magnetism/wavemap_spectrum.py`, `wavemap_hierarchy.py`, `wavemap_symbolic.py`, `wavemap_closed.py`, `wavemap_compare.py`, `wavemap_tail.py`, main 3374e2013. notes/HARMONY.md, "Wave maps at large d", states the result.

- `final_*.txt`, `final2_*.txt`: every check and control of the final code, with `run_all.txt` listing each command, its exit code, the expected exit and the time. `run_all.sh`, `run_controls.sh`, `run_K40*.sh` are the drivers.
- `spec_*.json`, `final_spec_*.json`, `specneg_*.json`: eigenvalues at finite d (runs A and B: 40 digits with 150 terms and 80 digits with 260), and at negative d. `zeros_N130.json`, `zeros_N400.json`, `final_zeros_*.json`: the d = ∞ eigenvalues. `hier_A_*`, `hier_B_*`: the λ_k to k = 40 for branches 1–4 in both expansion variables (δ = 1/(d − 2) and ε = 1/d); `hmut_*`: the same made with a mutated coefficient, for the comparison's control.
- `pslq_branch4_mu2.py`: an exploratory integer-relation search on λ₂ of the λ = −5 branch; it found nothing and nothing rests on it.
- `mac_rerun/`: the Mac's rerun (`summary.txt`, 21 runs as expected) and an independent check, `indep_wavemap.py`: the mode equation derived from the PDE in r, its own Frobenius series, eigenvalues at d = 4, 20, 100 against the sprite's roots and the summed series (`indep.log`; `--mutate=coef` must fail, `indep_mut.log`). Paths are shortened to CHECKOUT, MAC_OUT, SPRITE_OUT, SPRITE_OUT_STEP1 (the earlier cubic-NLW folder, raw `AC65-sprite1/`) and VENV.

Every number is numerical evidence (floating point at 40 to 1200 digits; sympy for the closed forms). Radii are spreads over estimators, not bounds.
