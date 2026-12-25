# REPORT: task 1195d3, the equations at D = 3 in W = eps w and eps

Start 2026-12-25 00:47 UTC (`start.txt`), end 07:00 UTC. Branch `wip/i1195-d3` of ae2ba0698 in `~/w1195d3`, 13 commits, patches in
`~/out1195d3/patches/`. This folder is the raw output (logs, states, tables); it should become `I1195-d3-sprite/` in the raw-data repository.
States: `states/` (walks `walk_eps`, `walk_eps2`, `walk_eps3`, `walk_m192b`, the M 192 solves, the tests). Note: `notes/LOW_D_AT_3.md` (100 lines).

## Verdict

**Δ(3) was not obtained, and a regular solution at eps = 0 with W not zero cannot exist.** A negative answer with an exact place:

1. **Analytic (homogeneity checked symbolically, 33 checks; the rest by hand).** At eps = 0 the W row is ξ W′ = −W − ξ · 4 W (s₃ − s₂) / (8 μ), linear and
   homogeneous in W. The centre series gives W = 0 at every order, so W = 0 everywhere, and the light cone's W² = −c needs c = 0 at every t. On the walk
   c lies in −0.39 … −0.03 and falls. So the D → 3 limit of the branch, where W is 0.2 to 9, is singular (a layer at the centre), not a root of the eps = 0 system.
2. **Numerical, eps = 0.** Newton failed at once from every start (extrapolated from six states in D or in eps, M 64 and 96; the state at eps 0.002624 with eps set
   to 0, with and without W = 0, M 128): non-finite pivot in the cone's series after the first full step, or the Taylor path fails on the start itself.
3. **The walk in eps, resolved to eps = 0.0027 (D − 3 = 7.3e-6) at M 192, does not go to Δ ≈ 1.94:** Δ has a minimum 1.9171 at D − 3 = 1.1e-3 (eps 0.033), then rises
   to 2.2599 at eps 0.0027, slope dΔ/deps = −280 and growing, μ from 0.1130 to 0.1361, the centre amplitude max_t |d₃(t, 0)| as eps^−0.38 (3.5 to 11.4).
   LOW_D_LIMIT's Δ(3) = 1.94 ± 0.15 and Δ(3.001) = 1.909 ± 0.005 are wrong (Δ(3.001) = 1.9174).
4. **Turning point: not shown.** Square-root fits of Δ and μ agree on eps_s = 0.0025 to 0.0032 (Δ_s 2.2 to 2.4; the estimate falls from 0.0030 to 0.0025 as the window moves down;
   1/slope² of the M 192 points falls to zero near eps 0.0026, a little slower than linearly). The Jacobian's smallest singular value (inverse iteration, M 128) is 1.3 to 1.6e-7 from eps 0.0047 to
   0.0029 and does not fall, so the fold is not demonstrated (a fold mode could still sit above another small singular value). Last resolved eps: 0.0027 at M 192 (constraint eps C 8e-7);
   points at M 128 down to 0.00262 are marked "not resolved" in the note.

## Answers to t5's three hints (read late, see below)

1. M 192 at eps 0.00292 (nodes 0.0177 … 0.9646 from your hint, f64 Jacobian): Δ 2.21220092188011 against M 128's 2.21220092180919 (differ 7.1e-11), constraint eps C 3.7e-4 → 1.8e-7. The steepening is real there.
   Also 0.00297, 0.00286, 0.00280, 0.00274, 0.00270 at M 192 (Δ moves from M 128 by 5e-11, 7e-11, 4e-11, 7e-13; none at 0.00270).
2. Turning-point test: see 4 above. I did not follow the branch past it (no arclength continuation; the walk steps in eps).
3. Last resolved eps 0.0027 (M 192); M 128 rows below 0.0027 are "not resolved" in the note's table and are not used in the claims about eps_s of the final fits except as part of the
   spread over windows.

## Commands (exit code, decisive line)

| command | exit | decisive line |
|---|---|---|
| `cargo build --profile quick --features large-sizes --bins --examples` (builds of 5m46s to 6m33s) | 0 | Finished |
| `rt_shoot_weqs_check.py` | 0 | 33 ok (`weqs_final.txt`); `--old` runs `rt_shoot_eqs_check.py`, exit 0 |
| `rt_shoot_weqs_check.py --mutate=src, sign, pole, coef, cone, sym` | 1 each | FAIL lines (`weqs_mut.txt`) |
| `rt_w_check.py RTSHOOT D3.01.rts D3.003.rts` | 0 | max\|F\| 8.7e-30, 9.3e-30; Δ equal in 27 digits after convert, back and mirror (`--root=sgn`) |
| `rt_w_check.py ... --mutate=wsrc, eps, coef` | 1 each | max\|F\| 4.0, 0.14, 6.7e-5 |
| `rtshoot resid` of the mirror without `--root=sgn` / with | 0 | 0.90 / 8.7e-30 |
| `rtshoot newton` in W from neighbours' fields, D 3.01 and 3.003 | 0 | Δ 2.06459436135533343072636018, 1.94106498847471958634877316; 334.6 s, 359.1 s |
| `jac_check` W state eps 0.0548 (h 1e-12) | 0 | exact 1.3e-9, f64 2.2e-8 (w and D state: 7e-11, 3.7e-7) |
| `jac_check --fd_mutate=eps`, `--fd_mutate=wsrc` | 1, 1 | 3.0e-2, 1.1 |
| `rtshoot walk` M 96 eps 0.0548 → 0.0292; M 128 `--ends=dd --kc=160 --ks=160` → 0.0045; first node 0.02, `--kc=240` → 0.00262 | 0 | `walk_eps*.log`; stops: Newton refusals at M 128 with default ends, top quarter 1e-7 then 1e-5 |
| `rtshoot newton --jac=full` M 128 at eps 0.0292 | 0 | Δ differs from M 96's by 3.8e-19; 580 s |
| `rtshoot newton --jac=full` M 96 at eps 0.00887, at 0.00347 | 1 (flagged false root by `--constraint=1e-6`), 0 | Δ differs from M 128 by 2.1e-13, 6.2e-9 |
| `rtshoot newton` M 192 at eps 0.00292, 0.00297 | 0, 0 | Δ 2.21220092188011, 2.20456874600728; 511 s, 1085 s |
| `rtshoot walk` M 192 `--slow=6 --step=0.00005` to eps 0.0027 (stopped by me) | killed | 4 points, 1258 s to 431 s each (`walk_m192b.log`) |
| `rtshoot newton` at eps 0 (M 64 start, near state, near state with W = 0) | 2 | `series_lus: ... non-finite pivot (NaN)` |
| `rtshoot newton` M 96 from three extrapolated starts at eps 0 | 2 | `segment 4 at order 40: step 0e0 at x = 0.4176` |
| `rtshoot newton` at eps = −0.01, −0.02 (smooth root) | 2, 2 | NaN pivot after 1.6 and 8.6 min |
| `rtshoot newton` at eps = +0.01, +0.02, M 96 | 0 | Δ 2.00520985560534, 1.93772920546279 |
| `sigma_min` at eight states | 0 | 5.35e-6 (0.0548), 1.86e-6 (0.0292), 6.30e-7 (0.0089), 4.17e-7 (0.0060); nodes 0.02 set: 1.31e-7 (0.0047), 1.56e-7 (0.0035), 1.32e-7 (0.0029), 8.2e-8 (0.00262) |
| `rt_d3_fit.py planted` / `--mutate=shift` | 0 / 1 | each family recovered to 1e-6 |
| `rt_d3_fit.py fold CSV --mutate=shift`, `at CSV 3.002 3.001 --mutate=shift` | 1, 1 | planted fold check; held-out miss 1e-3 |
| `rt_d3_fit.py fit`, `fold`, `at` on rt_d3.csv | 0 | in the note |
| `wrap_prose.py --since ae2ba0698`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py write` then `check`, `check_la_sites.py` (solver/proof), `check_csv_makers.py` | 0 each | `lints.txt` |

Needs: no script needs an 80-bit `np.longdouble`. `rt_d3_start.py`, `rt_d3_fit.py` use `solver/proof/la.py` (multidouble's double-double, needs the package of `requirements-dd.txt`).

## Forecast score (`forecast.md`)

Right: the W row at eps = 0 (point 1), the symmetry (2), the failure of Newton at eps = 0 (3), tests at D 3.01 and 3.003 to 27 digits (7), build time (8). Wrong: Δ(3) = 1.94 ± 0.10, μ = 0.1115, max W 3.6 to 4 (they were the
conditional "if a root exists"; the walk shows μ 0.136 and max W 9.3); my forecast of harmonics (M 96 enough to eps 0.03, 128 to 0.0045) held, but not that the constraint stays at 1e-9 (M 128: 1e-6 at 0.0047).

## What I did wrong or late

- t5's hint files (`HINT_from_t5.md`, 02:32, 03:20, 03:55 UTC) sat in this folder from 03:51 on and I read them at 04:58 after listing it. The M 128 walk had already reached 0.00262 by then, and I
  had stopped it by my own criterion (top quarter), not at 0.0029. Your M 192 points at 0.0089, 0.013, 0.0057 were not repeated.
- My first turning-point fits used M 128 rows below 0.003; they gave eps_s = 0.00245. With the resolved rows the estimates are 0.0025 to 0.0032 (note verdict).
- The M 96 solve at 0.00887 was flagged NOT SOLVED only by its constraint (1.7e-5); its Δ agrees with M 128 to 2e-13.
- The M 192 walk with the default `--slow=2` stalled twice at about 10 min each (lost about 40 min); `--slow=6` worked.

## Not done

- Past the turning point (arclength continuation; mu or Δ as the given number with eps unknown).
- dΔ/deps from ±0.01 and ±0.02: the negative side did not converge with the smooth root. With `--root=sgn` the negative side is the mirror (Δ equal, residual 9e-30), so dΔ/deps = 0 by construction.
- Points at M 192 below 0.0027, the physical metric beyond B at the horizon and at its minimum (in the note), the M 128 and 192 checks of t5's other eps points.
- `hp` kernel untouched; no cloud runs.

## Anything wrong in the notes

- LOW_D_LIMIT.md: verdict 1 (Δ(3) finite, 1.94, ±0.15 read), Δ(3.002) = 1.923 ± 0.001 (here 1.92457, interpolated through 6 rows with a held-out miss of 1.2e-5) and Δ(3.001) = 1.909 ± 0.005 (here 1.91742): the fits cannot see the upturn below D − 3 = 1.1e-3.
- LOW_D_LIMIT.md section 2 asks whether "the leading-order problem has a solution": with a regular centre it has only W = 0 (note section 1).
- `examples/bench.rs` read a state's header with `_ => break`, so a `vars` or `eps` line would have been taken for data; fixed here.

## Proposed findings row (status: numerical evidence)

RT's equations in W = eps w, eps (no pole at D = 3): at eps = 0 the W row is homogeneous, so a regular centre forces W = 0 and c = 0 (checked symbolically); all solves there fail. Walk to D − 3 = 7e-6 (M 96 to 192): Δ has a minimum 1.9171 at D − 3 = 1.1e-3, rises to 2.26 at eps 0.0027; Δ(3) ≈ 1.94 not supported.

## Proposed issue comment

Task 1195d3 (#1195, #1328): the RT equations are now solved in W = eps w and eps (`rtshoot`, state line `vars W`; Δ equal to the old to 27 digits at D 3.01 and 3.003; both Jacobians checked against differences; the mutations fail). At eps = 0 the W row is linear and homogeneous, so a regular centre forces W = 0 and the cone then needs c = 0, which the branch does not approach (c −0.39 … −0.03); Newton at eps = 0 failed at once from every start. The walk down in eps (M 96, 128, and 192 from eps 0.0029 to 0.0027) gives Δ = 1.9171 at D − 3 = 1.1e-3 (minimum), 2.0052 at eps 0.01, 2.2122 at 0.00292, 2.2599 at 0.0027, slope −280 and growing; the centre amplitude grows as eps^−0.38. Δ(3.001) = 1.9174, so LOW_D_LIMIT's 1.909 ± 0.005 and Δ(3) = 1.94 ± 0.15 do not hold. Square-root fits of Δ and μ put a turning point at eps_s = 0.0025 to 0.0032; the Jacobian's smallest singular value does not vanish down to 0.0029, so it is not shown. Rows below 0.0027 are M 128 only and not resolved. Note: notes/LOW_D_AT_3.md; data: solver/rt/data/rt_d3.csv.
