# I1187-mac: ell_eigs.py planted_ill, plain and --lift, on arm64 macOS (#1187)

Machine: Nathan's Mac (arm64, numpy with Accelerate BLAS), one BLAS thread, main b546a084 (solver/matter/ell_eigs.py), ~/venv-314. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1187

- `ell_eigs_planted_ill.log`: plain, exit 1 (BAD at rel 1e-17, the documented failure of #1115; no NaN crash here).
- `ell_eigs_planted_ill--lift.log`: --lift, exit 0 (OK at rel 1e-13 and 1e-17).
- `wip-01a8fa09/`: dh170's fixes (wip/i1187 01a8fa09) rerun on this Mac: run.sh, summary.log (every exit code as wanted), one log per run.
