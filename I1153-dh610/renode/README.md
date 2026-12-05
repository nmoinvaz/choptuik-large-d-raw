# I1153-dh610/renode: the stored D 3.031 state with the node x = 0.01 deleted and a designed tilt on the merged segment [0.005, 0.02] (M 320)

Machine: dh610 (Fedora, Linux 7.3.3, i7-12700, 20 threads shared, nice 10). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153

Code: `hp/i1153/renode.py` and the designed-chart path of `hp/i1153/pilot.py` at 0f7e48b3 of origin/wip/i1153-renode (from
wip/i1153-pilot 4692a7b8). Reason: sprite's #1216 study (raw `I1216-sprite`, f6e8def1b) found that the node x = 0.01 enters the sonic
oval at D 3.0271 +- 0.0004, and the tilt vanishes at nodes, so no chart that keeps that node passes about D 3.028.

Input: `../pilot/p5x_D3.0310_M320.npz` (the converged D 3.031 state at M 320, A 2.5e-3, 2103 steps, Delta 2.323165183979769).

## Commands

    python3 i1153/renode.py ../pilot/p5x_D3.0310_M320.npz <this folder> --eps0 5e-4 --threads 4 --tag rn           # the build
    python3 i1153/renode.py <same> <this folder> --model_only --tag rn                                                # model only
    python3 i1153/renode.py <same> <this folder> --mutate sign|zero|del_off --tag rn_ctl                              # controls
    bash run_rn031.sh                                                                                                  # Newton, then replan

The node's 4M block is dropped (28161 -> 26881 unknowns, nodes 21 -> 20). Node states do not depend on the chart (the tilt
vanishes at nodes), so the converted state is the stored state with one block removed. h(theta) is designed from the old
march's own profile along the merged segment (`band.design_phi`'s rule with sprite's R7 amendments: bmin per angle, mean removal
weighted by the gap, low-pass to k 80, margin raised by f until 0.9 eps0).

## Checks (bars written before the first run)

| check | bar | result | its control |
|---|---|---|---|
| C1 the old march reproduces the logged state | min(c - x) equal to the log to 1e-9 relative | pass: -7.312412e-04 and margin 1.9168e-04, both equal | |
| C2 layout of the converted state | 28161 -> 26881, every kept block bit for bit | pass | `--mutate del_off` fails (rc 1) |
| C3 model margin and chart | margin >= 0.8 eps0 (4.0e-04), min x_xi >= 0.2 | pass: 5.4281e-04 at xi 0.01355 (theta index 49), min x_xi 0.976 | `--mutate sign` margin -2.408e-03, `zero` (h = 0) -7.3124e-04: both fail (rc 1) |
| C4 the kernel on the new chart | finite, margin >= 0.7 eps0, within 0.1 eps0 of the model | pass: 5.4281e-04, differs from the model by 4.18e-10 | |

Design scan on the stored state: eps0 3e-4 gives margin 3.19e-04 (min x_xi 0.983), 5e-4 gives 5.43e-04 (0.976), 8e-4 gives
8.91e-04 (0.961). The old chart's margin there is 1.92e-04. Kernel on the new chart: 1931 steps (the stored plan has 2103),
|F| 2.888e-06, Delta unchanged (2.3231651839797691).

## Files

- `rn_D3.0310_M320.{log,json,npz}`: the build (state with `valley`, `h`, `hp`, `design`, `segs` in its meta).
- `rn_D3.0310_M320_model.json`, `rn_model_run.out`: the model-only run.
- `rn_ctl_{sign,zero,del_off}.out`, `rn_{sign,zero,del_off}_D3.0310_M320.log`: the three controls.
- `failed_save/`: the first build, which passed C1-C4 and then failed at the record's `dict(steps=...)` clash; its state was not written.
- `run_rn031.sh` (6 threads) and `run_rn031b.sh` (the same at 10 threads, resumed from the checkpoint after call 1): the Newton solve of the converted state, tag `rnp`, then its replan, tag `rnpr`. Their outputs are added when the solve ends.
