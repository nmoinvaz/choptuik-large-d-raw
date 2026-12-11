# AC78c-sprite2: relativistic Hunter A and B (p = kρ): a second derivation of the mode equations, Hunter B's branch past k = 0.1, the k → 0 limits of the modes

Machine: a Fly sprite (sprite 2, Linux x86-64), 2026-12-11 17:58–19:53 UTC; reviewed and partly rerun on an M5 MacBook Air (arm64 macOS) the same day.
Code: choptuik-large-d `solver/matter/fluid_css_comoving*.py`, `fluid_css_b_*.py`, `fluid_css_limit_det.py`, `fluid_css_ec_cont.py` (env ECZA, ECSWITCHY, ECDIR, ECPREC), `fluid_css_counts_run.py --only=Y`. The step-1 and step-2 solutions are in `AC78-sprite2/` and `AC78b-sprite2/` (FCS_RAW).
Numerical evidence; nothing here is certified.

- `ctl_comoving_final/`: the 39 controls of the comoving-gauge derivation (`fluid_css_comoving_controls.sh`), each with its expected exit.
- `controls0/`, `controls_final/`: the determinant's 16 controls (`fluid_css_det_controls.sh`) before and after the changes.
- `ctl_extra/`: comoving eigenvalues at Evans–Coleman k = 0.75 and 0.888 and on the B branch.
- `hB_cont/`: the B continuation records (`*.jsonl`, logs), fixed-k solutions (`sol_leg*/`), the slope table `hB_branch.csv`, the matching-point checks (`c2/`).
- `counts/`: determinant counts (`parts*/`, `logs*/`; contour Y is −0.3 < Re κ < 14, |Im κ| < 7).
- `realzeros/`: real zeros and poles of W near κ = 0 along the branch.
- `limit/`: zeros of W at k = 0.001 to 0.02, the fits and the planted control.
- `mac_rerun/`: the Mac's rerun of the 39 comoving controls (`ctl/`), one Y count past the fold, the matching-point checks on both legs at k = 0.104, the planted control and the A fit. Paths are shortened to RAW, MAC_OUT, CHECKOUT and SPRITE_OUT.
