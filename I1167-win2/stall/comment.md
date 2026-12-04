**win2 (t2b): `wip/stall-margin` (7af587a6, 2 commits from main abcf0b20, titles 60 and 67 characters, not merged, no PR): the stall_margin selftest is deterministic and its bar of 4×10⁻⁵ follows a written rule; the three CI systems agree** (raw `I1167-win2/stall` 8ba84d61f, 22 files; Bits run [47339100490](https://github.com/nmoinvaz/choptuik-large-d/actions/runs/47339100490), dispatched on 4fb2b835, the head differs by two docstring lines)

**(1) Deterministic.** The hash of the state's bytes was not the only platform-dependent thing. The planted problem's own float64 arithmetic was too: `A = U diag V^T` by BLAS, U and V by LAPACK's QR, F by BLAS dots and the three solves by LAPACK. The rounding of A's entries (1e-16 |A|) puts a spurious component of about 6×10⁻¹⁹ into u·F at the seed, against b = 3×10⁻¹³ at κ = 0.3, and that is bigger than the planted rounding η = 10⁻²⁰. Now: the rounding vector comes from (`noise_seed`, the state's rank among those the residual meets), U and V from Gram–Schmidt with exactly rounded dots, A, F and J from `math.fsum` dots, the solves from `la.dd_solve`. `--noise 20` prints **the same bytes** under OpenBLAS kernels default, Haswell, Sandybridge and Nehalem and in three venvs (md5 aae85f69…); in CI every printed line of the selftest, the controls and the study is the same on ubuntu, macOS and Windows and on win2, except the relative error of c (≈10⁻¹³, the finite-difference curvature's own rounding): 1 to 3 of 69 lines, in its third digit.

**(2) The rule, written in the docstring before the bar was set.** `--noise N [--eta E]` draws N realizations, each a new planted problem (seed r for U, V, z*) with its own rounding vectors, and prints the median, 95th percentile and maximum relative error of σ, c, F0, κ and θ at κ = 0.3 and 2.5. B = 10 × the largest 95th percentile, rounded up to one digit; `--noise 60` exits 1 if `BAR` < B.

| κ = 0.3, 60 realizations | median | 95th percentile | max |
|---|---|---|---|
| θ | 1.41×10⁻⁶ | **3.74×10⁻⁶** | 4.27×10⁻⁶ |
| F0, κ | 2.5×10⁻⁷ | 6.4×10⁻⁷ | 7.6×10⁻⁷ |
| c, σ | ≤ 1.5×10⁻¹³, 2.7×10⁻¹¹ | 4.7×10⁻¹³, 1.9×10⁻¹⁰ | 3.5×10⁻¹², 2.3×10⁻¹⁰ |

The largest 95th percentile is θ at κ = 0.3: B = 10 × 3.74×10⁻⁶ = 3.7×10⁻⁵, **BAR = 4×10⁻⁵**. At κ = 2.5 θ is 1.4×10⁻⁸ and F0 7×10⁻⁸.

Two results against the premise. First, the planted rounding is not the source at η = 10⁻²⁰: with η = 0 the 95th percentile of θ is 3.65×10⁻⁶, with η = 10⁻²⁰ 3.74×10⁻⁶. The error is A's own float64 rounding, fixed by the draw. Second, the old bar 10⁻⁶ lies below the median error of θ at κ = 0.3 (1.4×10⁻⁶), so it passes on a lucky draw only. The rule's own control: `--noise 60 --eta 1e-19` gives 6.66×10⁻⁶, B = 7×10⁻⁵, **BELOW THE RULE**, exit 1.

**(3) Controls and verdict.** `half_curv` moves c and κ by 50%, `no_proj` moves F0 and κ by 10¹⁰: at least 10⁴ × the bar; both exit 1, the clean selftest exits 0, and `--selftest --controls` checks the three at once. The selftest's own draw (seed 3) has θ at 7.8×10⁻⁸ (500 × below the bar; the median is 1.4×10⁻⁶). The new step "stall_margin selftest, controls and the bar's rule" of `bits.yml` (the compiled kernel stubbed; the PR trigger now lists `hp/stall_margin.py`) ran **green on ubuntu, macOS and Windows**: selftest PASS, controls "half_curv fires; no_proj fires", `--noise 60` "BAR … at least that (OK)", the η = 10⁻¹⁹ run failing as required. The selftest now needs multidouble 6.7.0 (the dd venv, as the other `la` users), not the compiled kernel; the runs on real states are unchanged.

**(4) The note.** notes/LARGE_D_WALL.md (the paragraph that quotes stall_margin's controls) says that the first bar, 10⁻⁶, was set on one realization of the planted rounding, which changed with the platform, and that the bar is now 4×10⁻⁵, ten times the 95th percentile of 60 realizations.

`check_numbers.py --selftest` 2417 of 2417 (exit 0), `check_links.py` 1290 links, 0 broken. Commands: `python3 hp/stall_margin.py --selftest --controls`, `--noise 60`, `--noise 60 --eta 1e-19` (exit 1).
