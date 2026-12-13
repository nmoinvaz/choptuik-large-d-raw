# I1153-dh610/nh/D3.0109375f/ab: residual-only A/B of three kernels at the call-2 state of D 3.0109375

Machine dh610 (i7-12700, 20 threads), issue https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Ordered by t5 (hc 10:13 UTC 13 Dec 2026), run 10:58:37 to 11:02:34 UTC, nothing else on the machine (call 3's unit had ended).

State: the call-2 checkpoint of `nh3109375f` (copied at 10:13 UTC before call 3 overwrote it; sha256 in `call2_ckpt.sha256`; Fs 1.880e-03, 1.645e-03, 1.678e-03). Each run: `pilot.py STATE OUT --it_max 0 --no_resume --threads T --allow_unraw` under `nice -n 10`, from its own worktree with its own venv (`run_ab.sh`, log `ab.out`). Order ABC ABC ABC at T 10, ABC at T 16, then a control: the build's start npz on venv-main at T 10.

Kernels: v1153 = venv-1153 with worktree choptuik-1153-nhf (82a1c9cf5; hpkernel from hp 448c64b8, multidouble 6.4.0, multishoot 5.1.0, multisolver 0.3.1, rustc 1.99.1); vmain = venv-main with choptuik-main (b9064340b; 8.0.0, 8.1.0, 0.7.0, rustc 1.100.1); v1274 = venv-1274 with choptuik-1274 (0aa61ad79; multidouble 7.3.0, multishoot 7.2.0 plus mode_jvp at git cbe898f, multisolver 0.6.0, rustc 1.100.1). The runners' 8259d1c46 is not on dh610: v1274 is five commits before it. All three are avx2 builds with `RUSTFLAGS=-C target-cpu=native`.

Result (`ab_table.md`): max|F| is 0.0016783940528241638 in all 12 runs (bit for bit equal across kernels and thread counts, and equal to the checkpoint's own Fs[2]). The `state 0` seconds (residual and tilt profile, whole seconds as the log prints them) are 15 on every kernel at T 10 and 14 to 15 at T 16: this test does not separate the kernels, and the residual does not speed up from 10 to 16 threads. Control: the start npz reads 0.0018803500354730807, as at the build, so the readout moves with the state.

The slowdown of the Newton calls on venv-main (t 2956 s and 2950 s at 10 threads against 1882 s expected on venv-1153) is therefore not in this residual evaluation. The Newton step's own residual (`t_res` 28 to 35 s) is a different call from this one.
