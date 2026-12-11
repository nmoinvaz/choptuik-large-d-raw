# AC22b-sprite1: Brownian alpha_max(D), step 3: 1/D coefficients by Cauchy sums on circles about u = c > 0, and the singularity estimator

Machine: Fly sprite 1 (x86-64 Linux), run 2026-12-11 16:11 to 18:31 UTC. Third step of the work in AC22-sprite1/.
Code: `solver/harmony/brownian/` in main (`sweep_cnode.py`, `series_center.py`, `make_outputs.py`, `dyadic_check.py`,
`sing.py`, `analyze_center.py`, `darboux_fit.py`, `sweep_path.py`, `pole_detour.py`, `check_path.py`). Results:
notes/HARMONY.md, section "Brownian α_max(D) to D = 500, and its 1/D series".

```
series.csv singularity.csv   the coefficients a_0..a_30 about u = 0 (reliable to k = 13) and the singularity readings
cc/        the three circles about c = 0.05, 0.07, 0.10 (jsonl per node, 160 bits; c070 nodes j = 27..30 rerun separately); aside/ an abandoned c = 0.03 start
circ/      origin-centred arcs at 160 bits (r = 1/17, 1/21) and the logs of two stopped 224/256-bit chains in aside/
an/        Taylor coefficients about each centre (b_*.csv), series_c*.csv, singularity readings sing_*.csv, planted creep controls
est/ final/  every planted test and control log with its exit; final/run_final.sh reruns them; final/realaxis_*.log the creep tables
t1/ work/  first tests at D = -11, -15, -21, debugging probes; work/aside_code/ scripts set aside
```

Rerun on arm64 macOS from main's code: the three circles' Taylor coefficients are bit-identical to `an/three/`;
`series_center.py --mutate=sample` fires; the planted test on the three centres gives 53 of 56 (exit 1, as here) and
its `--mutate=rho` 0 of 56.
