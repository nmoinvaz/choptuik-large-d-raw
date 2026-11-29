# I1117-dh610: form S releases by Newton-Krylov with a reused Jacobian, tests on dh610

Machine: dh610 (Fedora 45, i7-12700), 2 threads beside the far points, nice 10, CPUQuota 200%.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1117

Kernels: dh610's fastmul7 build (`~/Source/choptuik-large-d-1088a/site_z`, Rust at c21ba40d) and the build of draft
PR #1118 (`site_nk`: c21ba40d plus `Solver.jvp_s`, low-memory recipe). Python from `wip/i1117-nk` copied over hp_z's
(form_s.py blob 6f237d97, the far points'), with HP_EXACT_RECIP=1, HP_EXACT_DMAT=1, HP_HORIZON_RELAXED=1. Each run's
log names its command and kernel site; `tools/nkjob2.sh` is the wrapper.

- `inputs/`: start states from I1098-mm5/ladder/D1291 (raw 0905af6ec): the jump state (h5's start), the h5 and h11
  release states.
- `jvpcheck/`: the difference jvp against the quad-double Jacobian's columns (criterion 1 of notes/FORM_S_NK.md),
  `jvp1.log` and `jvp2.log`; `control_delta.log`, its control (`--mutate delta`, must fail).
- `bits/`: criterion 6, `site_nk` against `site_z` bit for bit (`form_s_nk.py dump`, `bitcmp.log`), with the control
  `z_mut51.npz` (FS_MUT_FLUX, must differ).
- `jvp_s/`: criterion 7, `hp/jvp_s_check.py` of PR #1118 (`check.log`, control `control58.log`), and
  `form_s_nk.py jvpprec` (`jvpprec.log`, `nk_jvpprec.jsonl`): jvp_s and J v against jvp_s at 8 parts.
- `h5_Bexact/`, `h5_Bdiff/`: criterion 8, D 1291 h5 by release_ls with `--inner nk --target nk`, the exact product
  and then the difference product, one after the other (`tools/crit8_dh610.sh`, log `crit8.log`).
- `h5_compare.log`, `compare.jsonl`: `form_s_nk.py compare` of each against run A of I1117-mm5 (`h5_A`, copied from
  raw for the comparison and not stored again here).
- `cost/`: `form_s_nk.py cost`, the products' seconds interleaved under one load (`tools/cost_dh610.sh`).
- `tools/`: the build script and its logs (`build_nk.sh`, `build_nk.log`, `build_nk_mem.log`: free -g each minute),
  the job wrapper and the chains (`after_build.sh`, `prec_dh610.sh`, `crit8_dh610.sh`, `cost_dh610.sh`).
