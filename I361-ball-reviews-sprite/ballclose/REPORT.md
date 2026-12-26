# REPORT: closing the gaps of the ball-arithmetic count of solution 2's growing modes (#361, P13)

Branch `wip/i361-ball-close` (from 9e48ee1d0), written 2026-12-25 21:15 UTC for t5. Started 19:36 UTC (`start.txt`).
Patches: `~/outballclose/patches/`. Forecast and its score: `forecast.md`. Logs: `controls.log`, `ctl_out/`, `small/`, `float/`, `chain/`.

## Verdict

All six steps are done; no unproved hypothesis is left in the budget, but the count stays **conditional** (not *certified*).

* **Left side of (★★), J = 80, N = 101** (float64 pipeline, K = 400, `data/mode_cut_h2plain.csv`): **2.463e-3** (first version
  1.57e-3; review's F1 alone 2.45e-3). Parts: a₁ 1.23e-3, a_Δ 1.22e-4, a_dat 1.11e-3, **a_Ω 4.1e-6**, ε_th 9.3e-4, count 5.
  J = 72, N = 101: 7.5e-3. N = 96: 4.8e-3 (J 80), 9.9e-3 (J 72). N = 91: 5e-2 (no factor 10).
* **The task's premise for step 2 is wrong.** The certificate's norm (nk_point.py at ρ = 1/36; also nk_second.py) is
  Σ|f_(j,μ)|ρ^j: no weight in μ, no weight in the power beyond ρ^j (the κ's weight only the rows of c). It carries σ = 0 and
  x = 1. So "the largest σ the weights carry" is 0, and the answer to "does (★★) still close" is: it needs no σ > 0 for the
  true solution. **Lemma D** (§10.2): the true fields enter only through the plain per-power bound r_t (all harmonics); the
  weights e^(σ|μ|) multiply the centre's own (known) coefficients. This removes "H2 for σ-weighted sums and for harmonics
  above 131".
* **A power weight is still needed** (the tail's Gershgorin d sums the slack with e^(0.2 j) up to power 800; flat r_t at
  every power gives I1 = ∞, tail not sound). **Lemma H2x** (§10.4): a weighted contraction of the map T on the rows ≥ 110
  (x = 1.25, θ_hh = 0.88, 0.50 at x = 1) gives Σ_(j ≥ 110) |Y* − Ȳ|_j x^j ≤ 2.17e-6, i.e. s_j ≤ min(r_t, s x^−j), below r_t
  from power 146.5: `--h2env=147:1:0.2231`. The tail tolerates an envelope starting at 220, so there is room. Planted truth
  (`h2xcheck`): the fixed point's weighted norm is 1.7e-8, 128 times below s.
* **ω** (§10.3, F2): a_Ω in (★★) as a line of its own, from the cell sums (4.1e-6; the review's global bound 6.1e-3 was 1500
  times too coarse), plus the factor of B_ω in δZ (small), plus a fix of the profile: the first version computed it at
  ω − 1e-4 "because μ rises with 1/ω", which is true for the head block only by convexity and false for the tail's d. Now
  the profile is at ω(1 − 5e-16) with Ω in the allowance, d at ω_hi, Δ at ω_lo.
* **H3** (§11, Lemma E): for the centre, a recursion from its own stored window (not a Cauchy estimate on majorant series: that
  was 92 times above the first version's assumption). The first version's assumption was safe by 5000 at σ = 0 and **false
  at σ = 0.6** beyond power ~130 (the weighted sums grow there); it is unused: σ > 0 sums enter only the entries to power 129.
* **H1** (§12): Tanabe–Sobolevskii evolution family on ℓ² (C is D^(1/2)-bounded, γ = 169, relative bound 0), compactness of
  M from D(D) ↪ X, the log-norm bound by an energy argument on bounded weights, and the count by rank of the exterior Riesz
  projection (no compactness and no Gohberg–Sigal needed). Theorem numbers from memory: *(unverified)*.
* **Status words** (§7): Lemmas D, Ω, E, H1 *proved*; H2x *proved from float64 constants* (so *conditional* on `h2x`); the
  float64 majorants *trusted* (series, entries, d checked in balls by the review; extension, slack series, slack matrix
  checked in balls here); the count of five *conditional* on t5's ball run and the trusted code. No *certified*.

## Commits (9e48ee1d0..HEAD)

    372a764ae mode_cut: callers without omega keep the first version's hypotheses
    378754afb proof: close the gaps of the ball count of solution 2's growing modes
    5f276a548 mode_cut: omega profile, truncation term, h2xcheck, h1const, scripts
    fea926f1c mode_cut_ball: majcheck, Omega matrix from the entry majorant
    ceac8499f mode_cut: tail extension (H3 by recursion) and Lemma H2x constants
    a9b44f744 mode_cut_ball: slackcheck, provcontrols, envelope, planted omega
    63d3a4139 mode_cut: exact slack matrix, omega term, cache bound to its centre

(`a9b44f744` added an `envelope` command, a Cauchy check that failed (92×) and was removed in `5f276a548`.)
Lints from the root, all exit 0: `wrap_prose.py --since 9e48ee1d0`, `proof_status_lint.py`, `check_links.py`,
`make_doc_index.py check` (after `write`), `check_csv_makers.py`, `solver/proof/check_la_sites.py`.

## Commands (from solver/inner_conv; CENTRE = ~/in361b/centre_36_m131.json; P = `--q=0.8 --abs=1.37e-20 --tailmult=2e4 --kappa=1e-4 --JM=128 --sigmas=0.05 --h2env=147:1:0.2231`)

Every control run is in `controls.log` (one line each: exit and wanted exit); final code, 21:00 UTC.

| command | exit | decisive line |
|---|---|---|
| `mode_cut_ball.py slackcheck CENTRE --JM=40 P` | 0 | entries_delta 4.05e-18, entries below exact: 0 (the first version's float64 difference: 2319 of 2582 below) |
| same `--mutate=oldslack` | 1 | FAIL slackcheck |
| `mode_cut_ball.py planted --L=24 --J=12 --beta=3.0 --K=64 --m=24 --domega=1e-3` | 0 | true sup\|R (M′ − M)\| 1.1e-2 ≤ a_om 1.3e2 |
| same `--mutate=noomega` | 1 | … ≤ a_om 0.0e+00: BELOW |
| `mode_cut_ball.py provcontrols CENTRE --cache=… --oldcache=… --work=…` | 0 | four cases: centre 0; ω(1+1e-6) refused, exit 1 (sha256 differs); same with `--mutate=nocheck` 0; cache without id refused 1 |
| `mode_cut_ball.py majcheck CENTRE P` | 0 | ball upper end / float64 ≤ 0.999999999998 (extension, slack series) |
| same `--mutate=maj_half` | 1 | FAIL majcheck |
| `mode_cut.py h2x CENTRE --abs=1.37e-20 …` | 0 | best x 1.25 J 110: θ 0.88, s 2.17e-6, J* 146.5 |
| same `--mutate=nogain` | 1 | FAIL h2x |
| `mode_cut.py h2xcheck CENTRE --abs=1.37e-20 --q=0.8 --Jmax=200` | 0 | weighted 1.7e-8 ≤ s 2.17e-6, plain 1.65e-21 ≤ r_t |
| same `--mutate=shrink` | 1 | FAIL h2xcheck |
| `mode_cut.py h1const CENTRE P --NUc=90` | 0 | γ 169.5, measured 9.96 |
| same `--mutate=h1small` | 1 | FAIL h1const (γ·0.05 = 8.47 below 9.96) |
| `mode_cut_ball.py planted` β = 0.02 / 3.0 / 300 (refused) | 0 | PASS planted (left side 2.0e-3, 2.3e-1, ∞) |
| `mode_cut_ball.py controls CENTRE` (first version's controls) | 0 | PASS controls |
| `mode_cut.py logprofile` + `run`, J 72, 80, N 91, 96, 101 (`final.sh`/`chain.sh`) | 0 | left side 2.463e-3 at (80, 101) |
| scan of the envelope (`chain.sh`, `data/mode_cut_h2scan.csv`) | 0 | flat: tail unsound; Jb 147, 180, 200, 220: 2.463e-3 each |
| `mode_cut_ball.py profile` J 20, JM 128, 128 cells, `--ref` (float64) | 0 | ball − float64 ≥ 4.5e-8 everywhere, 607 s on 2 processes |
| `mode_cut_ball.py run … --J=20 --N=41 --K=64 --m=36` | 1 | as it must: ε_th 339; 10 outside, \|R\| 2.04e7 (= the review's) |
| `reasm.sh` (reassembly flow at J 20) | 1, 1, 1 | same cache: all reused (9 s vs 77 s); no provenance: REFUSED; `--adopt=1` with another cache: eta made again, M.txt kept |
| `review_mode_ball.py majorants CENTRE`, `slack CENTRE --J=80` | 0, 0 | the review's checks still pass on the changed `mode_cut.py` (1.016e-18 / 1.326e-18) |

**Exact commands to finish t5's run** (steps `RAW/steps_J80_N101`, old cache `RAW/cache_J80.npz`; the old cache is refused):

    cd solver/inner_conv
    ADOPT=1 ./mode_cut_ball.sh CENTRE RAW 80 101 4

It makes `RAW/cache2_J80.npz` (about 1.9 core hours, 30 minutes on 4 processes), keeps the steps, M.txt, rows.npz and cb_*.npz,
makes eta.npz again (0.4 core hours) and appends to `data/mode_cut_ball2.csv`. `ADOPT=1` asserts the old steps were made with
K 256, m 40, prec 128, sprec 96 (the script's defaults). Exit 0 when the left side < 1 and the count is 5; the new
float64 row to compare with (`compare`) is `data/mode_cut_h2plain.csv`, (80, 101).

## Not done

* The full ball run at J = 80, N = 101 with the new budget (t5's). Its profile at J = 80 is 1.9 core hours: over my 20 minute limit.
* The float64 constants of `h2x` and `h1const`, the tail's Δ and the allowances (SVD norms) are not redone in balls; they
  are listed as trusted. Lemma H2x's constants were checked only by the planted fixed point (float64, truncated at power 200
  and harmonic 215).
* Theorem numbers of §12 (Pazy 5.6.1, Kato IV.1.1, V.3.2, IX.1.24) are from memory; a search found Tanabe's 1960 hypothesis but
  not the numbering. Marked *(unverified)* in the note.
* The identification of the eigenvalues of M outside |z| = e^(−0.1π/ω) with the growing modes was not re-proved.
* `tail_terms`' `ga` weights e^(a (index + 1)) on the sequence index, not on the layer: I did not decide whether that is
  needed or conservative; it is why the slack needs the envelope.

## Wrong or loose in the notes

* The task text (and the first version's §7) assumed weights over powers and harmonics in the certificate's norm: there are none.
* First version: "H2 radius flat in the power, 1e-4 relative beyond the stored powers": beyond power 130 that is 1e-25, no
  source; the certificate gives r_t flat (plain). Replaced by Lemma H2x.
* First version's profile at ω − 1e-4: justified by "μ rises with 1/ω" (review, F2); only the head block is convex in u, and
  the tail's d moves the other way. Replaced.
* The assumption "σ = 0.6 sums fall by 0.8 per power times 2e4 beyond power 128" is false (the weighted sums grow to 1e14
  times it at power 200); it was unused beyond power 129.
* Float fields in `profile`: the premise check compared ball fields of JF = JM + 3 layers against float layers up to JF − 2 of the
  float64 stored fields and failed for JM < 100 (Z at the last layer is 0 in balls); fixed (`Fb.JF − 2`).
* The head's fields keep harmonics ≤ 215 (every product is cut there): the review and the first version never put what that
  leaves out in the budget. Added as TRUNC × the cut bound at N = 215 (1e-28 at J = 128); negligible.
* `mode_cut_ball.csv` row for β = 300 has fewer columns than its header (old).
* First version's §9: "certified end to end" for the planted system (float64 allowances); rewritten.

## Proposed findings row (≤ 400 characters)

*Conditional*: the count of five growing modes of solution 2 (J ≥ 40) needs, of H2, only the certificate's plain per-power bound (the norm has no weight in μ) plus a weighted contraction for powers ≥ 110, and of H3 a recursion from the stored window; budget 2.46e-3 at J 80, N 101 (float64), a_Ω 4e-6. Open: t5's ball run, float64 majorant code, theorem numbers of H1.

## Proposed issue comment

P13 gaps closed on branch `wip/i361-ball-close` (from 9e48ee1d0). The review's F1 (slack matrix), F2 (ω) and F3 (cache bound to its
centre) are in `mode_cut.py` and `mode_cut_ball.py`, each with a control that fails. The certificate's norm has no weight in the harmonic or
in the power beyond ρ^j, so: the true solution enters (★★) only through its plain per-power bound (Lemma D), ω through a_Ω = 4e-6 and the
profile at ω with an allowance (Lemma Ω), a power weight for the slack from Lemma H2x (θ = 0.88 at x = 1.25 on powers ≥ 110), the centre's
fields beyond the stored powers by a recursion (Lemma E), and H1 by Tanabe–Sobolevskii and the Riesz projection (§12; theorem numbers unverified).
Float64 left side at J 80, N 101: 2.46e-3. Status: conditional on t5's ball run and the trusted float64 majorants.

| scenario | expected |
|---|---|
| J 80, N 101, new budget, ball run | left side near 2.5e-3 (≥ the float64 row), five outside |
| cache from before the fix | refused: no centre id |
| step directory of the first run | kept with `ADOPT=1`; eta.npz made again |
| ω changed by 1e-6 in the centre file | refused (sha256) |
| slack envelope starting at 147 or at 220 | same left side; flat r_t: tail unsound |
