# I1164-dh370: dh370 runs for #1164 (the WATCH items of its independent review)

Machine: dh370-fedora (Fedora, i7-8700, one process, `nice -n 10`). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1164

Code: origin/main 56a57533 (`solver/proof/lemma6_jump_M.py`, `det_ivp.py`, `la.py` flint mode). Python 3.14.10, numpy 2.5.4, python-flint 0.9.0, FLINT 3.6.0.
Run 2026-12-04 (UTC).

`f1/`: the pilot's start-box radius at xi1 = 0.3 against the flow's rtol (review item F1).

- `f1/start_box_rtol.py`: `python3 start_box_rtol.py <solver/proof> RTOL...` builds the pilot's start box (`pilot_state` with 1e-10, then
  `start_box`, as `lemma6_jump_M.py --M=3 --pilot=1e-10 --xi1=0.3 --rho=0.2 --x=<centre>`) with `det_ivp.path`'s rtol set to each RTOL, and prints
  its largest radius. The centre is the `x` of `lemmas_M_runs/lemma6a_pilot_M3_xi0.3_phat.json`.
- `f1/start_box_rtol.out`: rtol 1e-11 to 1e-15. The pilot's own rtol, 1e-13, gives 4.287e-09, the 4.29e-09 of
  `lemmas_M_runs/lemma6a_pilot_M3_xi0.3_phat.log` (the control that the script reproduces the log). The radius does not converge with rtol (it is
  not monotone), so it is flow-error scatter that `det_ivp` makes reproducible.
