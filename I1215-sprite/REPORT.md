# Report, issue #1215: is the 1/D expansion convergent, Δ(D) at non-integer D, centre resonances at integer D

Sprite for t5, Sonnet agent, 2026-12-05 (clock `date -u`: 17:03 to 17:30). Nothing committed, pushed or posted; `~/w1215` is unchanged (`git status` clean).

The pass rules below were written before any search or check ran on real data.

## Pass rules (written before real data)

An entry passes only if all hold:

1. **Identifier.** The arXiv number, title, authors and (if any) journal reference were read from a record fetched this
   session (INSPIRE REST record or arXiv listing), by `scripts/verify_ids.py`, which compares the claimed fields to
   the fetched record. Control: `scripts/verify_ids.py --selftest` feeds a wrong arXiv number and a wrong year and
   must report FAIL for both.
2. **Sections read.** The entry names the sections or the character range of the text actually read, from a file under
   `src/` that was downloaded this session (HTML or PDF text). A work whose text could not be opened is marked
   "abstract only" or "unread" and gets no statement on content.
3. **Quotes.** Every quoted string is found verbatim (after whitespace normalization) in the stored text by
   `scripts/check_quotes.py`. Control: `--selftest` alters one word and must report a miss.
4. **"Nothing found".** A question is closed as "nothing found" only with the searches listed (query, source, date,
   hit count) in the ledger. The ledger is in `ledger.tsv`.
5. **No novelty sentence** is proposed for any question; only what each work does and does not contain.

## Verdicts

| Q | Verdict | One line |
|---|---|---|
| 1 | **Found; asymptotic is the stated view, with no proof and no growth rate.** | Four works say the large-D series for black-hole modes is asymptotic, not convergent. They argue it from non-perturbative far-zone effects of size $`n^{-n}`$ to $`n^{-n/2}`$ and from a loss of convergence at fourth order. Only Casalderrey-Solana et al. discuss a Borel transform of a 1/D series, as an expectation they did not compute. Raman (Q1-13) Borel-resums Grandi's series in a footnote. |
| 1 | **Nothing found** on | a radius of convergence of any 1/D series; Borel summability of one; the location of singularities in the 1/D plane (negative-D branch points); late-order coefficients of any 1/D series. |
| 2 | **Found, partial.** | Δ and γ are computed at non-integer real D (Bland et al.; Ecker–Ecker–Grumiller–Jechtl; Ecker–Ecker–Grumiller 2026). The analytic structure in D is touched by Kol (exponents of the merger cone, branch point at D = 10) and by Ecker et al. Sec. 7 (centre expansion has poles 1/(D − 1)). |
| 2 | **Nothing found** on | complex D; singularities of Δ(D) or γ(D) in the complex D-plane; whether Δ's 1/D series converges (Ecker–Ecker–Grumiller call it open). |
| 3 | **Nothing found** for the question as posed | a regular centre series for a radial equation continued in D, with poles or logarithms at the non-positive integers, in any field. The general fact is textbook Frobenius and Bessel theory. Instances and near misses are listed below. |

**What this supports, and what it does not.**

- It supports: "the pole 1/(D − 1) of the centre Taylor series is noted in Ecker et al. (arXiv:2602.10185, Sec. 7), and the 1/D series for black-hole quantities is stated to be asymptotic (Emparan et al.; Casalderrey-Solana et al.)".
- It does not support any sentence that the resonances at D ≤ 1, or the asymptotic nature of Δ's 1/D series, are new. I found no source on them, but this search is not a proof of absence (gap statement below).
- It does not settle #1205's open point: a pole in a Taylor coefficient need not be a singularity of Δ(D). In the linear radial Helmholtz equation the regular solution normalised to 1 at the centre has poles at d = 0, −2, −4, … while the Γ-normalised Bessel function is entire in the order (DLMF 10.2.2, read; the pole structure is *inferred* by me from it).

**Acceptance check.** Every entry below has an identifier that `scripts/verify_ids.py` matched against INSPIRE and arXiv (PASS rows in `verified_run1.tsv` to `verified_run4.tsv`; 3 of 22 failed in run 1 and passed after I corrected my own claim, see Discrepancies; run 4 adds three papers from the sweep), a list of what was read, and quotes that `scripts/check_quotes.py` found verbatim in the stored text (102 of 102; the control fires). The DLMF entries have no arXiv number; they are identified by section, release and URL.

## What I did

1. Read the issue, #1205 comment 7441331130 and `notes/LIT_REVIEW.md`'s form (3 GitHub API calls; no raw-data clone).
2. **Pass rules first** (top of this file), then scripts with controls: `verify_ids.py --selftest` (a wrong category prefix and a wrong year must FAIL), `check_quotes.py --selftest` (a changed word and a wrong source must miss), `emden_series_check.py --mutate`.
3. **Search.** INSPIRE REST (50 queries, 16 of them harvests of whole result sets, 667 unique records whose abstracts I grepped locally), arXiv API (14), WebSearch (7), Crossref (2). Ledger: `ledger.tsv`. Harvests are in `src/*.json`.
4. **Read.** 27 arXiv texts (one of them the wrong paper, see Discrepancies) and 4 DLMF pages downloaded (`readlog.tsv` has pages, characters and a sha256 prefix for the arXiv ones), converted with pypdf, searched with listed patterns (`scripts/grep_text.py`) and read at the passages named in each entry. The `Read` column of each table says which. "Keyword only" means no statement of interest matched the pattern list, and I did not read the rest.
5. **Full-text sweep** of 75 papers that cite the large-D convergence works, for convergence statements (table in section "Sweep").
6. **Verification.** IDs against INSPIRE and arXiv (journal reference from INSPIRE, arXiv `journal_ref`, Crossref for two page ranges); every quote against the stored text.

The shell reached arxiv.org, export.arxiv.org, inspirehep.net, api.crossref.org, dlmf.nist.gov and ar5iv (HTTP 200). AGENTS.md says it reaches no websites; `notes/LIT_REVIEW.md` (#1152 addendum) and `notes/REF_CHECK.md` record INSPIRE as blocked. Not true on this sprite.

## Proposed LIT_REVIEW addendum

Text for t5 to paste. Grades follow §1 of the file: P2 shares a component; P3 is the same question with other tools or a neighbouring question with the same tools. Here the question is Q1, Q2 or Q3 of #1215, and the target statement is #1205's: "the 1/D series of Δ is asymptotic because the centre series has resonances at integer D ≤ 1".

---

## Addendum (2026-12-05, issue #1215): is the 1/D expansion convergent, Δ(D) at non-integer D, and centre resonances at integer D

For #1205. Three questions: (1) are large-D expansions in general relativity convergent or asymptotic; (2) what is published on the analytic dependence of the echo period and critical exponent on D, for non-integer or complex D; (3) Frobenius resonances at a regular centre under dimensional continuation, in any field.

- **How the sources were reached.** INSPIRE REST (records and forward citations), the arXiv API, WebSearch, and the arXiv PDFs and DLMF pages themselves, converted to text with pypdf. Hashes, page counts and queries: `I1215-sprite/` of the raw-data repository (to be made by t5).
- **What was read.** Each table has a `Read` column. "Passages" means read in full at the sections named; "keyword" means the text was searched with the listed patterns and nothing else was read. Math extracted by pypdf is often garbled, so equations are quoted only where they came out clean.
- **Quotes** were matched verbatim, after Unicode and hyphenation normalisation, against the stored text by a script with a control that fails.
- **Text addressed to an AI agent.** None in the sources read. One footnote names the author of this repository: arXiv:2611.07007, Ref. [36] (row Q2-9).

### Q1. Convergence of 1/D expansions in GR

| Row | Work | Grade | Read | What it contains | What it does not contain |
|---|---|---|---|---|---|
| Q1-1 | **R. Emparan, R. Suzuki, K. Tanabe**, *Quasinormal modes of (Anti-)de Sitter black holes in the 1/D expansion*, JHEP 04 (2015) 085, arXiv:1502.02820 | **P3** | Abstract; Sec. 1 (the convergence paragraph); Sec. 5 in full; Sec. 6 first page; Sec. 7 first paragraph. Rest not read | Abstract: "asymptotic but not convergent character of the 1/D expansion, which is due to the violation of the decoupling condition at finite D". Sec. 1: "We will explain that it is not, but is instead only asymptotic." Sec. 5 argues it from the far-zone Bessel function $`K_{(\bar n+2)/2}(kr)`$: terms of order $`i=\bar n+O(1)`$ in its large-order expansion break the decoupling condition, and this gives non-perturbative corrections $`O\big((kr_0/\bar n)^{\bar n}\big)`$ (Eq. 5.5), $`O(\bar n^{-\bar n/2})`$ for planar horizons (5.6), $`O(n^{-n})`$ for spherical ones (5.8), so "the perturbative expansion is reliable only for orders m such that" $`m\lesssim \bar n/2+O(1)`$ (5.7). The fourth-order term improves the fit to numerics only for $`\bar n\gtrsim 8`$. Sec. 6: "Although the 1/D series of quasinormal frequencies is not convergent, certain terms in them can be resummed to all orders in 1/D": the shear and sound dispersion contain $`H_{2/\bar n}`$, whose expansion $`-\sum\zeta(j+1)(-2/\bar n)^j`$ "is a convergent series" for $`\lvert\bar n\rvert>2`$; and "hydrodynamic expansion is not convergent itself" | A proof, or a growth rate of the coefficients. The authors call Sec. 5 an argument ("We now argue"). No Borel transform. No singularity location in the 1/D plane. Nothing on complex or negative D, and nothing on collapse |
| Q1-2 | **R. Emparan, C. P. Herzog**, *Large D limit of Einstein's equations*, Rev. Mod. Phys. 92, 045005 (2020), arXiv:2003.11394 | P3 for Q1, P2 for Q2 | Sec. III.F in full; footnote 27 of Sec. V; Sec. VII paragraph on Bjorken flow; **Sec. X.C in full** (the row of §1 marks it unread). Rest by keyword | III.F is titled "Asymptotic non-convergence of the expansion": "is the 1/D expansion in the decoupled sector convergent, or is it instead only asymptotic?"; "A first hint comes from the fact that the potential is non-analytic in 1/D"; the Hankel-function argument of Q1-1 gives $`O(n^{-n})`$; "The non-decoupled quasinormal modes can be thought of as non-perturbative, or trans-series, corrections to the decoupled sector". Footnote 27, for the Gregory–Laflamme critical dimension: "its large coefficient probably reveals that the expansion does not converge". Sec. VII: the large-D expansion "is only asymptotic in nature" and the gradient series of Bjorken flow is too; the corrections "can be cast as trans-series", citing Casalderrey-Solana et al. and Heller–Spaliński. **X.C:** $`\gamma\approx0.374`$ and $`\Delta\approx3.44`$ at D = 4; "as D grows large, γ approaches the value 1/2" (Sorkin–Oren; Bland et al.); fits $`\tfrac12(1-\tfrac1D)`$ and $`\tfrac12(1-\tfrac1{D+1})`$; "The behavior with D of the echoing period is less clear"; the Rozali–Way scaling; the problem is "linked by double analytic continuation to that of critical collapse (Kol, 2006)"; "these observations provide a good motivation to attack the problem of critical collapse using a large D approach" | Any statement on the convergence of a critical-collapse series. No Δ(D) formula. No radius of convergence. "Borel" does not occur; it points to Aniceto et al. (2019) for resurgence, which I did not read |
| Q1-3 | **R. Emparan, R. Luna, R. Martínez, R. Suzuki, K. Tanabe**, *Phases and Stability of Non-Uniform Black Strings*, JHEP 05 (2018) 104, arXiv:1802.08191 | P3 | Sec. 3.4 in full; footnote 12; rest by keyword | "Ref. [26] argued that the large-n expansion is not convergent, but only asymptotic" ([26] is arXiv:1502.02820). At 4NLO the critical dimension reads $`n_*=8/9.48/9.65/9.93`$ order by order, with a last coefficient of 42.0 against 2.26 before it, "which signals a loss of convergence in the last correction". The authors add that the effect depends on the quantity, and that "Perhaps in these cases one needs to go to 5NLO to find evidence of non-convergence in these dimensions". Footnote 12 concerns another series, in the non-uniformity amplitude ϵ: "We have found evidence that the power series in ϵ may have finite convergence radius", from a ratio of successive coefficients near 1/2. This is a **ratio test on a computed series in the same group's work** | A ratio test for the 1/n series. No Borel analysis |
| Q1-4 | **J. Casalderrey-Solana, C. P. Herzog, B. Meiring**, *Holographic Bjorken Flow at Large-D*, JHEP 01 (2019) 181, arXiv:1810.02314 | **P3, the closest to a Borel statement** | Abstract; Sec. 1 last paragraphs; Sec. 4 intro and 4.4 first paragraph; **Sec. 5 pp. 23–26**. Rest by keyword | Abstract: "We discuss the consequence of this trans-series in the non-convergence of the large-D expansion." Sec. 5: "this boost invariant set-up clearly shows that the 1/D expansion does not converge, as already noted in [8]" (their Ref. [8]); the non-perturbative modes $`\Omega_j^{NH}(\tau)=e^{-in\hat\omega_j(1+\Lambda\tau)}`$ (Eq. 4.23) are non-analytic in 1/n; and "would lead to factorial growth of the D-expansion coefficients of the energy and, consequently, its Borel transform would have a finite radius of convergence". They then add: "the non-analytic D-dependence of the lowest QNMs may lead to interesting patterns in the behaviour of large order perturbation theory", left to future work | Computed late-order coefficients: the expansion is carried to $`O(n^{-3})`$ only. The Borel sentence is an expectation, and says "finite radius of convergence of the Borel transform", not Borel summability. No D-plane singularities. Nothing on collapse |
| Q1-5 | **S. Bhattacharyya et al.**, *Currents and Radiation from the large D Black Hole Membrane*, JHEP 05 (2017) 098, arXiv:1611.09310 | P2 | Keyword; pp. 9–11 | The coupling of membrane modes to radiation is "nonperturbatively small in the 1/D expansion", of order $`(2\omega r_0/D)^{D/2}`$. Its "radius of convergence of this expansion is of order D/K" refers to a series in the distance from the membrane, not in 1/D | A statement on the 1/D series' convergence |
| Q1-6 | **R. Suzuki, K. Tanabe**, *Non-uniform black strings and the critical dimension in the 1/D expansion*, JHEP 10 (2015) 107, arXiv:1506.01890 | P2 | Keyword; Fig. 1 caption and Sec. 5 | "While the series in ǫ converges, the expansion in 1/n is not so good around the neck", at n = 10 | A general statement |
| Q1-7 | **C. Ecker, F. Ecker, D. Grumiller**, PRL 136, 191401 (2026), arXiv:2601.14358 | P3 for Δ's own series | Main text p. 4; Supplement p. 10 (already row 3 of §1) | "it would be important to understand whether the 1/D series converges and, if so, with which radius of convergence"; for one example profile, "indicating that the large-D expansion is not convergent for D ≲ 100" and convergent at D = 500, from NNLO against NNNLO NEC lines | Coefficient growth; any Borel or singularity analysis |
| Q1-8 | R. Emparan, R. Suzuki, K. Tanabe, JHEP 06 (2013) 009, arXiv:1302.6382; JHEP 07 (2014) 113, arXiv:1406.1258; R. Emparan, D. Grumiller, K. Tanabe, PRL 110, 251102 (2013), arXiv:1303.1995 | P1–P2 | Keyword (1302.6382, 1406.1258); abstract and last paragraph (1303.1995) | 1406.1258: for frequencies near the peak of the potential "the transmitted amplitude is not suppressed factorially in n", so elsewhere it is. 1303.1995 conjectures $`\gamma=\tfrac12`$ at large D "plausible to us", "also numerical evidence at D ∼ O(10)" | A statement on convergence (patterns: converge, asymptotic series/nature, Borel, trans-series, radius of convergence) |
| Q1-9 | **S. F. Brandt, A. Pelster**, J. Math. Phys. 46, 112105 (2005), quant-ph/0504146 | P1 | Abstract; introduction; keyword | Large-D coefficients of the D-dimensional anharmonic oscillator from variational perturbation theory. "perturbation expansions, but they are usually divergent and need resummation" is said of weak-coupling series | A statement on the convergence of the 1/D series |
| Q1-10 | **V. Asnin et al.**, CQG 24, 5527 (2007), arXiv:0706.1555 | P2 for Q2 | Abstract; keyword | Schwarzschild negative mode: "We analyze the eigenvalue as a function of space-time dimension" by perturbing around high and low d; "Joining the two expansions we obtain an interpolating rational function accurate to better than 2% through the whole range of dimensions including d = 4" | A statement on convergence (keyword) |
| Q1-11 | **R. Suzuki**, *Black hole interactions at large D: brane blobology*, JHEP 02 (2021) 131, arXiv:2009.11823 | P2 | Sweep hit; the passages of Sec. 5 and the appendix quoted here | For the non-uniform black string at large D: "Including higher orders of the tension will result in the trans-series of 1/L2" and $`e^{-L^2/8}`$, and the large-D conifold limit "is consistent with the large D conifold analysis in which the back reaction from the pinching region becomes non-perturbative in 1/D" | A convergence statement for a 1/D series; the expansion in question is in $`1/L^2`$ |
| Q1-12 | **M. Rozali, E. Sabag, A. Yarom**, *Holographic Turbulence in a Large Number of Dimensions*, JHEP 04 (2018) 065, arXiv:1707.08973 | P1 | Sweep hit; Sec. 3 first paragraph | One sentence on fluid transport coefficients: "it seems likely that such a behavior will affect the radius of convergence of the large d expansion" | Any computation or estimate of that radius |
| Q1-13 | **M. Raman**, *Horizon Tunneling Revisited: The Case of Higher Dimensional Black Holes*, JHEP 12 (2017) 144, arXiv:1711.00287 | P2 | Sweep hit; Secs. 1, 6 and Appendix A first page | The 1/D series of the tunneling entropy is summed in closed form ("the integrals in question can be done exactly—effectively, a resummation of the series in 1/D"). Footnote 6: evaluated at d = 1 (D = 4) the formula gives Grandi's series 1 − 1 + 1 − 1 + …, which "can be Borel resummed, and this procedure yields the answer 1/2", the correct entropy at D = 4. Appendix A and Sec. 6: "the coefficients in the 1/d expansion were easier to identify and resum than those in the 1/D expansion", because of "mixing beyond subleading order in the 1/D expansion" (d = D − 3 is the better variable) | A radius of convergence of the entropy series or a statement on its singularities (*inferred:* a geometric series in 1/d has radius 1, the pole at d = −1; I did not check the closed form) |

### Q2. Δ(D) and γ(D) at non-integer, real or complex D

| Row | Work | Grade | Read | What it contains | What it does not contain |
|---|---|---|---|---|---|
| Q2-1 | **J. Bland, B. Preston, M. Becker, G. Kunstatter, V. Husain**, *Dimension-dependence of the critical exponent in spherically symmetric gravitational collapse*, CQG 22, 5355 (2005), gr-qc/0507088 | P3 | Whole text (6 pp.) | Footnote 16: "mathematically there is no impediment to considering non-integer dimension", and "The equations are however singular at D = 3." Table I has D = 3.5 (γ = 0.349 ± 0.003, no Δ), then D = 4 to 14 (Δ to D = 13). Two fits to γ(D): the exponential $`0.466(1-e^{-0.408D})`$, "which also suggests that the critical exponent is finite at D = 3", and $`\gamma=0.4727-1.527/(D-3)`$, "which goes to minus infinity at D = 3"; they cannot decide ("we need to explore the region near D = 3 more thoroughly"). "If indeed the D = ∞ limit of the questions is well defined" both γ and Δ approach finite limits | Any argument on analytic structure; complex D; a series in 1/D |
| Q2-2 | **E. Sorkin, Y. Oren**, *On Choptuik's scaling in higher dimensions*, PRD 71, 124005 (2005), hep-th/0502034 | P2–P3 | Abstract; Sec. 1 first page; Sec. 3 (series expansion at the axis); first paragraph of Sec. 5; keyword | 4 ≤ D ≤ 11, the word "integer" does not occur in the text. "the dimension of space-time may and should be considered a parameter of the theory". The code uses "analytical series expansion near the origin" (about D grid points) and a friction term. For Δ(D): "Assuming that this regularity continues" and "otherwise, a discontinuity in ∆ will mark a phase transition", they fit a second-order polynomial and extrapolate to a minimum near D ≃ 12 | Non-integer D, analytic structure, 1/D series. The γ maximum near D = 11 was not found by Bland et al. ("We see no evidence for the maximum", Q2-1) |
| Q2-3 | **B. Kol**, *Choptuik scaling and the merger transition*, JHEP 10 (2006) 017, hep-th/0502033 | P2–P3 | Abstract; Sec. 1; Sec. 2 around Eq. (2.5); Sec. 3.4 start (Eqs. 3.15–3.18); keyword | For the black-string merger: "predicted to disappear above a critical dimension D∗ = 10"; "For D ≥ D∗ := 10 we see that s± become purely real"; "The scaling constants, ∆(D), γ(D), are shown to combine naturally to a single complex number" ($`-1/s=\gamma(1\pm i2\pi/\Delta)`$, Eq. 3.16). Eq. (2.5) reads $`s_\pm=\tfrac{D-2}{2}\big(-1\pm i\sqrt{8/(D-2)-1}\big)`$ as extracted. *Inferred (my reading of Eq. 2.5):* an algebraic function of D with a square-root branch point at D = 10, complex below it | A formula for Choptuik's own Δ(D). It states no analytic structure of Δ(D) for collapse |
| Q2-4 | **C. Ecker, F. Ecker, D. Grumiller, T. Jechtl**, *Critical spacetime crystals in continuous dimensions*, SciPost Phys. 20, 176 (2026), arXiv:2602.10185 | **P3, the closest on Q2 and Q3** | Abstract; Secs. 1, 2 first page, 4.1 (series cut-offs); 6.1.6–6.1.7 (pp. 36–38); 6.2.1 (pp. 38–39); Sec. 7 pp. 43 and 45; Sec. 8.2 first page; App. A first page (p. 51); keyword for the rest | "treating the dimension as a continuous parameter"; "we first deal with general relativity in any spacetime dimension D > 3 and then analytically continue in the dimension"; "this analytic continuation just means that a certain coupling constant κ is continued from integer to real values" (2d dilaton gravity, κ = D − 3); "we pragmatically assume this to be the case also in real dimensions D > 3" (existence and uniqueness assumed). Numerics for 3.05 ≤ D ≤ 5.5; "We support these numerical results with analytical expansions in 1/D and D − 3." The small-(D − 3) system is Fuchsian and "the LO solution is always singular, either in the center or at the SSH"; the Fourier mode has a logarithm at the centre (Eq. 105): "the solution is regular in the center only if bk vanishes for every k". Conjecture 1 (strong) is that ∆ decays "more slowly than any positive power of D" (e.g. 1/ln D), which is not a power series in 1/D. **Sec. 7 (p. 45):** "From the Table it is evident that the dimensions D = 1, 2, 3, ∞ are special"; "A special point in that range is D = 1, the Minkowski ground state model conformal to JT. Our expressions for the Taylor expansion near the center become singular in this case, see the various expressions in Appendix A with poles 1/(D − 1)"; and for −∞ < D < 2 "the geometric center, x = 0, no longer corresponds to vanishing dilaton but rather to infinite dilaton". Appendix A (131): the centre coefficients carry 1/(D − 1) | Logarithms at D = 1 or at D < 1. The poles at D = 0, −1, −2, … (the table lists D = 0 and −∞ < D < 1 as "exotic" models without the Taylor expansion). Complex D. A claim that Δ(D) is singular at D = 1. Whether the 1/D series of Δ converges |
| Q2-5 | **C. Ecker, F. Ecker, D. Grumiller**, PRL 136, 191401 (2026), arXiv:2601.14358, and arXiv:2611.07007 | P3 | 2601.14358 as in Q1-7; 2611.07007 pp. 3–4 (fits, scaling) and Ref. [36] | 2611.07007: starts from D = 4 and "we sequentially increase D in steps of 1/2"; "a second (singular) solution branch approaches the critical solution" at larger D. "we predict a lower bound for the Choptuik echoing period" $`\lim_{D\to\infty}\Delta\gtrsim1.6439`$ (Eq. 8), a fit of Δ as a power series in ε = 1/(D − 1) with $`\Delta_0\approx1.6439`$, $`\Delta_1\approx10.37`$. This contradicts conjecture 1 of Q2-4, which has Δ → 0 | Any test of convergence or analytic structure of that fit |
| Q2-6 | **C. Gundlach, D. Hilditch, J. M. Martín-García**, arXiv:2507.07636 | P2 | Sec. IV.A.2, the paragraph on Kol and higher D (p. 15); keyword | "claims to obtain analytic estimates for γ and ∆ in arbitrary dimension" (Kol); "numerical determination of γ and ∆ for the spherical massless scalar field in noninteger dimension up to 14, see Sorkin and Oren, Bland et al., Taves and Kunstatter". *Discrepancy:* Sorkin–Oren has 4 ≤ D ≤ 11 and no non-integer D; Taves–Kunstatter has D = 4 to 7; only Bland et al. has a non-integer value (D = 3.5) | A statement on analytic structure in D. No Ecker et al. (2026 papers are after it) |
| Q2-7 | **T. Taves, G. Kunstatter**, PRD 84, 044034 (2011), arXiv:1105.0878 | P2 | Abstract; introduction; keyword | The abstract of the PDF: "our value for the critical exponent in seven dimensions is consistent with that obtained by Bland et al, who argued that the critical exponent increases monotonically with dimension to an asymptotic value of 1/2". INSPIRE's abstract is another text ("we address the issue of the asymptotic behaviour of the critical exponent as the number of spacetime dimensions gets large") | A statement on analytic structure |
| Q2-8 | **B. Porto Veronese, C. Gundlach**, PRD (2022), arXiv:2209.08404; **M. Rozali, B. Way**, arXiv:1807.10283 | P2 | Porto Veronese–Gundlach: abstract, Appendix excerpt; Rozali–Way: keyword | Porto Veronese–Gundlach: "we first revisit the problem of critical spherical scalar field collapse in n + 2 dimensions with large n", with the critical solution shown in 8+1 dimensions. Rozali–Way: the patterns converge, asymptotic series, Borel, radius of convergence, non-integer, exponentially small and Stokes found nothing; it cites Bland et al. and Sorkin–Oren and plots their data (Fig. 5) | A statement on analytic structure or convergence |
| Q2-9 | arXiv:2611.07007, Ref. [36] | note | Footnote | "A similar result was obtained independently by Nathan Moinvaziri, who used the AI Claude to determine the critical solution in dimensions up to D = 61". It is data, not an instruction | |
| Q2-10 | **H.-C. Kim, S.-H. Moon, J. H. Yee**, JHEP 02 (2002) 046, gr-qc/0108071; **A. V. Frolov**, CQG 16 (1999), gr-qc/9806112; **E. Hatefi et al.**, arXiv:1912.06103, 2005.11646, 1108.0078, 2010.11603; **I. Glogić, D. Hilditch, D. Wallauch**, arXiv:2512.16623 | P1–P2 | **Abstract only** (INSPIRE) | Self-similar scalar collapse in higher D (CSS); Choptuik exponents of the axion-dilaton system in D = 4 to 10 "depend on the dimensions of spacetime"; DSS wave-map blow-up in every integer d ≥ 1 | Unread. No claim about them is made beyond the abstracts |

The authors and titles of the abstract-only rows come from INSPIRE records (`src/cc_titles.json`).

### Q3. Frobenius resonances at a regular centre under dimensional continuation

| Row | Work | Grade | Read | What it contains | What it does not contain |
|---|---|---|---|---|---|
| Q3-1 | **NIST DLMF**, §2.7(i) "Regular Singularities: Fuchs–Frobenius Theory", release 1.2.8 of 2026-09-15, https://dlmf.nist.gov/2.7 (cites Olver 1997, pp. 148–152, not opened) | the general fact | §2.7(i) in full | Exponents from the indicial equation $`Q(\alpha)=\alpha(\alpha-1)+f_0\alpha+g_0=0`$ (2.7.3); "is not zero or an integer, equation ( 2.7.1 ) has independent solutions"; the recurrence $`Q(\alpha_j+s)a_{s,j}=-\sum\ldots`$ (2.7.5); "If α1 − α2 = 0, 1, 2, …" the series applies only to the larger exponent and "there is an independent solution" with a term $`c\,w_1(z)\ln(z-z_0)`$ (2.7.6); the radii of the series "are not less than the distance of the next nearest singularity" | The radial Laplacian or any continuation in a parameter |
| Q3-2 | **NIST DLMF** §10.2 (10.2.2), §10.4 (10.4.1), §10.8 (10.8.1) | the standard instance | The three equations | $`J_\nu(z)=(\tfrac12z)^\nu\sum(-1)^k(\tfrac14z^2)^k/(k!\,\Gamma(\nu+k+1))`$ is entire in ν; $`J_{-n}(z)=(-1)^nJ_n(z)`$ for integer n, so the two exponents give one solution there; $`Y_n`$ carries $`\ln(\tfrac12z)J_n(z)`$ (10.8.1). *Inferred (mine, from DLMF 10.2.2):* the radial Helmholtz equation $`u''+\tfrac{d-1}{r}u'+k^2u=0`$ has exponents 0 and 2 − d, and its regular solution normalised to 1 at r = 0 is $`{}_0F_1(;d/2;-k^2r^2/4)`$, with coefficients $`1/((d/2)_k\,k!)`$ that have poles at d = 0, −2, −4, …; the Γ-normalised function has none | That this was written for the dimension of a radial Laplacian. The mapping is mine |
| Q3-3 | **C. Sire, P.-H. Chavanis**, *Thermodynamics and collapse of self-gravitating Brownian particles in D dimensions*, PRE 66, 046133 (2002), cond-mat/0204303 | **the nearest nonlinear example found** | Abstract; Sec. 2.2 in full (Eqs. 13–21); keyword | D is a continuous parameter throughout. "which is the D-dimensional generalization of the Emden equation"; "For ξ → 0, we can expand the solution in Taylor series" with Eq. (16) $`\psi=\xi^2/(2D)-\xi^4/(8D(D+2))+(D+1)\xi^6/(24D^2(D+2)(D+4))+\ldots`$. **My check** (`scripts/emden_series_check.py`, sympy; the mutated control changes the sign of the ξ⁴ term) reproduces these three terms, gives a fourth, and shows that the denominators vanish at D = 0, −2, −4, −6. "It exhibits two critical dimensions D = 2 and D = 10" (the discriminant of the ξ → ∞ linearisation, $`(D-2)(D-10)`$): exponents complex below 10, as in Q2-3. "We derive exact expansions for αmax and f in the limit of large D" and "already up to order O(D−2), the results of the large D expansion agree remarkably well" with D = 3 | Any comment on the poles of Eq. (16) at non-positive D, on logarithms, or on convergence of the large-D expansions |
| Q3-4 | **C. Ecker, F. Ecker, D. Grumiller, T. Jechtl**, arXiv:2602.10185 | P3 | As in Q2-4 | The centre series (App. A, 131) has $`1/(D-1)`$ and Sec. 7 says it "becomes singular" at D = 1. The D → 3⁺ Fuchsian system has a logarithm at the centre, Eq. (105): the indicial exponents coincide there. *Inferred:* 0 and 3 − D coincide at D = 3, so (105) is a case of the resonance of Q3-1 | Resonance at D ≤ 0 for the regular series; logarithms at D = 1 |
| Q3-5 | **S. de Haro, K. Skenderis, S. N. Solodukhin**, CMP 217, 595 (2001), hep-th/0002230 | P2 (another field) | Introduction pp. 3–5 (Eqs. 1.1–1.4); keyword | The Fefferman–Graham expansion $`g=g_{(0)}+r^2g_{(2)}+\dots+r^dg_{(d)}+h_{(d)}r^d\log r^2`$: "The logarithmic term appears only in even dimensions". For a scalar: "The logarithmic terms appears only when 2∆ − d is an integer". Exponents 0 and d differ by an integer exactly there | Continuation in d, or a regular centre. Fefferman–Graham's own papers: not opened |
| Q3-6 | **B. Cardona, P. Figueras**, JHEP 11 (2018) 120, arXiv:1806.11129 | P2 (another instance) | Abstract; Sec. 1 pp. 4–5 | For the merger cone of Q2-3: "for D > 10 the approach to the critical point should be given by two independent power laws, with no oscillations. D = 10 is the marginal case and the approach to the critical point should be controlled by a power law with a logarithmic correction. In this paper we confirm this in D = 10." *Inferred:* at D = 10 the two exponents of Kol's Eq. (2.5) are equal, so this is the same resonance as DLMF 2.7.6 | A regular centre |
| Q3-7 | Searches for Lane–Emden, Gelfand–Bratu and Emden–Fowler in non-integer D, the radial Laplacian's exponents 0 and 2 − n, Frobenius with dimension and logarithm | | See the ledger | Sire–Chavanis above is the only hit with a Taylor series in D. WebSearch snippets mention Joseph–Lundgren's dimension thresholds (n ≤ 10, n > 10) for the Lane–Emden and Gelfand problems; not opened | **Nothing found** on poles or logarithms of a regular series at non-positive integer D |

### Against the notes

- **#1205's centre divisor.** The comment says A's series divides by (k + n − 1), with a logarithm needed at D = 1, −1, −3, …. Ecker et al. (Q2-4) state poles 1/(D − 1) in the Appendix A expressions and call D = 1 special: consistent with the first of these (D = 1). They do not mention D = −1, −3, … or the P, M poles at D = 0, −2, …. The notes need to cite them where the prediction is stated.
- **The mechanism in the literature is another one.** Q1-1 to Q1-4 locate the divergence in far-zone corrections of size $`n^{-n}`$ to $`n^{-n/2}`$. #1205's is a string of branch points at ε = −1/j. These are different objects. The literature estimate "reliable only up to m ≲ n/2" assumes coefficients of order one up to that order; it does not give $`c_k\sim k!`$ (*inferred*). A ratio test is the only tool in these papers (Q1-3, footnote 12).
- **Conjecture 1 of Ecker et al. (Δ → 0)** and **Δ∞ ≳ 1.6439** of arXiv:2611.07007 disagree (Q2-4, Q2-5). The notes' README already says the former is not supported; no change.
- **Emparan–Herzog X.C is now read.** The §1 row can drop "FULL-TEXT-UNREAD" for X.C; X.C has nothing on convergence.
- **The review's "noninteger dimension" (Q2-6)** is wrong for Sorkin–Oren and Taves–Kunstatter.

### Proposed wording (no novelty claim)

- For #1205 or the README: "The 1/D expansion of black-hole quantities is stated to be asymptotic, not convergent, by Emparan–Suzuki–Tanabe (arXiv:1502.02820) and Casalderrey-Solana–Herzog–Meiring (arXiv:1810.02314), who expect factorial growth of its coefficients. Ecker et al. (arXiv:2602.10185, Sec. 7) note that the centre Taylor series of the critical solution has poles 1/(D − 1)."
- Do not write that the resonances at D ≤ 1 or the asymptotic nature of Δ's series are new. Write: "were not found in the sources read (searches in `I1215-sprite/ledger.tsv`)".

### Search ledger

See `ledger.tsv` (73 rows with query, source, UTC time and hit count). Summary:

| Source | Queries | Notes |
|---|---|---|
| INSPIRE REST | 50 | 3 harvests of large-D titles (87 + 107 + citations of 1302.6382), forward citations of 12 papers, two critical-collapse harvests (189 + 19) |
| arXiv API | 14 | phrase AND-queries are brittle; 9 of the 14 returned 0 or unrelated records |
| WebSearch (standard) | 7 | none returned a source on Q3 |
| Crossref | 2 | page ranges of Bland et al. and Asnin et al. |

The first harvest of citations of 1302.6382 used a malformed query (`refersto:arxiv:`, 25,384 hits); it was replaced by `refersto:recid:1221232` (238 hits). The bad file is kept as `src/bad_cites_EST_malformed_query.json`.

### References checked

Per REF_CHECK.md, against INSPIRE and the arXiv API (`verified_run*.tsv`); Crossref for two page ranges.

| Entry | Checked against | Verdict |
|---|---|---|
| Emparan–Suzuki–Tanabe, JHEP 06 (2013) 009, arXiv:1302.6382; JHEP 07 (2014) 113, arXiv:1406.1258; JHEP 04 (2015) 085, arXiv:1502.02820 | INSPIRE, arXiv | OK |
| Suzuki–Tanabe, JHEP 10 (2015) 107, arXiv:1506.01890 | INSPIRE, arXiv | OK after fixing my title ("the critical dimension") |
| Emparan–Luna–Martínez–Suzuki–Tanabe, JHEP 05 (2018) 104, arXiv:1802.08191 | INSPIRE, arXiv | OK |
| Casalderrey-Solana–Herzog–Meiring, JHEP 01 (2019) 181, arXiv:1810.02314 | INSPIRE, arXiv | OK |
| Suzuki, JHEP 02 (2021) 131, arXiv:2009.11823; Rozali–Sabag–Yarom, JHEP 04 (2018) 065, arXiv:1707.08973; Raman, JHEP 12 (2017) 144, arXiv:1711.00287 | INSPIRE, arXiv | OK |
| Emparan–Herzog, RMP 92, 045005 (2020), arXiv:2003.11394 | INSPIRE, arXiv | OK |
| Bhattacharyya et al., JHEP 05 (2017) 098, arXiv:1611.09310 | INSPIRE, arXiv | OK |
| Asnin et al., CQG 24, 5527–5540 (2007), arXiv:0706.1555 | INSPIRE (no page), arXiv `journal_ref`, Crossref | OK |
| Emparan–Grumiller–Tanabe, PRL 110, 251102 (2013), arXiv:1303.1995 | INSPIRE, arXiv | OK |
| Bland et al., CQG 22, 5355–5364 (2005), gr-qc/0507088 | INSPIRE (no page), arXiv (no `journal_ref`), Crossref | OK |
| Sorkin–Oren, PRD 71, 124005 (2005), **hep-th**/0502034 | INSPIRE, arXiv | OK (gr-qc/0502034 is Bromley–Owen–Price) |
| Kol, JHEP 10 (2006) 017, hep-th/0502033 | INSPIRE, arXiv | OK |
| Gundlach–Hilditch–Martín-García, arXiv:2507.07636 | INSPIRE, arXiv | OK; no journal reference in either |
| Ecker–Ecker–Grumiller–Jechtl, SciPost Phys. 20, 176 (2026), arXiv:2602.10185 | INSPIRE, arXiv | OK |
| Ecker–Ecker–Grumiller, PRL 136, 191401 (2026), arXiv:2601.14358; arXiv:2611.07007 | INSPIRE, arXiv | OK |
| Taves–Kunstatter, PRD 84, 044034 (2011), arXiv:1105.0878 | INSPIRE, arXiv | OK |
| Porto Veronese–Gundlach, arXiv:2209.08404 | INSPIRE, arXiv | OK for title and authors; journal reference not checked |
| Rozali–Way, JHEP 11 (2018) 106, arXiv:1807.10283 | INSPIRE, arXiv | OK |
| de Haro–Skenderis–Solodukhin, CMP 217 (2001) 595, hep-th/0002230 | INSPIRE, arXiv | OK |
| Brandt–Pelster, J. Math. Phys. 46, 112105 (2005), quant-ph/0504146 | INSPIRE, arXiv | OK |
| Sire–Chavanis, PRE 66, 046133 (2002), cond-mat/0204303 | INSPIRE, arXiv | OK |
| Cardona–Figueras, JHEP 11 (2018) 120, arXiv:1806.11129 | INSPIRE, arXiv | OK |
| DLMF §§2.7, 10.2, 10.4, 10.8, release 1.2.8 | the pages themselves | read; no arXiv number |

### Gap statement

- **Not read (titles or abstracts only):** Heller–Janik–Witaszczyk (the factorial growth of the gradient expansion) and Aniceto–Başar–Schiappa (resurgence review), cited by Emparan–Herzog; Olver's book; Fefferman–Graham, *The ambient metric*, and Graham's volume renormalisation, the mathematics behind Q3-5; Joseph–Lundgren (1973); the dimensional-scaling literature of Herschbach, Avery, Goodson and others (1/D expansions in atomic physics, not on arXiv and not searched; only Brandt–Pelster, Q1-9, was reached by INSPIRE); the stat-mech literature on complex dimension and complex CFTs; the rest of Bland's thesis (covered by the #1152 addendum).
- **Searches are not a proof of absence.** INSPIRE has no full-text search. The abstract greps cover 667 unique records; the full-text sweep covers 75 papers that cite the convergence works (table below).
- **Dryness.** Q1: five rounds; the last two (forward citations of 4 papers; the sweep of 75 full texts) found only the three weak hits of Q1-11 to Q1-13, so Q1 is close to dry for statements about convergence, not for Borel. Q2: four rounds; the last one added only abstract-only works. Q3: one round of 7 WebSearch and 7 arXiv queries, 2 of which found anything, plus the read instances. **Q3 is not dry:** it is a single pass.

### Recommended tasks (for the coordinator to file)

1. Read Fefferman–Graham (ambient metric, even n) and Graham for the exact form of their obstruction at even n and the dimension-continuation treatment, as the closest "resonance under dimension continuation" in mathematics.
2. Read Heller–Janik–Witaszczyk and Aniceto et al. for a late-order/Borel test that #1205 can copy: the ratio-and-Padé analysis of factorial growth.
3. Ask whether a resonance coefficient vanishes: in #1205, compute the numerators of the regular centre series at D = 1, 0, −1. In Q3-3's Emden series the first coefficient is $`1/(2D)`$, with numerator 1, so the pole at D = 0 is genuine in that equation; the Taylor coefficients alone do not say whether Δ(D) is singular.
4. Read Ecker et al. (2602.10185) Appendix A and Sec. 7 in full for the claim that D = 1 is "singular" and why D = 0 is listed as "exotic".

---

## Sweep: full-text search of 75 papers citing the convergence works

Input: all records with an arXiv number in `cites_Bjorken1810`, `cites_QNM1502`, `cites_EH2003`, `cites_ELMST1802`, `cites_SuzukiTanabe1506` whose title matches `large|1/D|1/n|dimension|membrane|brane|string|Gregory|decoupl|inverse|Bjorken|quasinormal|hydrodynamic`, first 75 in harvest order. Pattern: `Borel|asymptotic (series|but not convergent|nature|character)|not convergent|does not converge|do not converge|divergent (series|expansion)|radius of convergence|factorial growth|non-?convergen|trans-?series|resurgen|Gevrey`. Command: see Reproduction. Output: `sweep_largeD_conv.tsv`, texts under `src/sweep_*/`.

Result: 75 papers; 74 downloaded and searched; 1 failed (1607.04713 (HTTP Error 404: Not Found)); 18 with at least one match; 56 with none.

| arXiv | Title | Matches | Where it is treated |
|---|---|---|---|
| 1904.12862 | The complex life of hydrodynamic modes | 55 | hydrodynamic dispersion series, radius of convergence set by mode collisions in complex q² (not 1/D) |
| 2109.15081 | Hydrodynamic attractors in heavy ion collisions: a review | 51 | heavy-ion hydrodynamic attractors review (gradient series; not 1/D) |
| 1810.02314 | Holographic Bjorken Flow at Large-$D$ | 31 | row Q1-4 |
| 2207.00013 | Correlation functions of the Bjorken flow in the holographic Schwinger | 13 | Bjorken-flow correlators (gradient series; not 1/D) |
| 2009.11823 | Black hole interactions at large $D$: brane blobology | 9 | row Q1-11 |
| 2003.11394 | Large D limit of Einstein’s equations | 8 | row Q1-2 |
| 2001.07220 | Entropy production from quasinormal modes | 8 | late-time transseries in e^{-iωt} for entropy currents (not 1/D) |
| 1908.09957 | Exact hydrodynamic attractor of an ultrarelativistic gas of hard spher | 4 | kinetic-theory attractor (gradient series; not 1/D) |
| 1712.09400 | An Action for and Hydrodynamics from the improved Large D membrane | 4 | large-D membrane; matches are references to resurgence papers |
| 1802.08191 | Phases and Stability of Non-Uniform Black Strings | 3 | row Q1-3 |
| 2202.08826 | Gravitational quasinormal modes for Lifshitz black branes | 2 | 'resurgence of interest'; a remark on the hydrodynamic radius of convergence (not 1/D) |
| 1806.04637 | Stationary Solutions from the Large D Membrane Paradigm | 2 | large-D membrane; radius of convergence of a series in x², not 1/D |
| 1711.00287 | Horizon Tunneling Revisited: The Case of Higher Dimensional Black Hole | 2 | row Q1-13 |
| 2601.14358 | Analytic Discrete Self-Similar Solutions of Einstein-Klein-Gordon at L | 1 | row Q1-7 |
| 2308.01371 | Reconstruction of the quasinormal spectrum from pole skipping | 1 | hydrodynamic dispersion has finite radius of convergence (not 1/D) |
| 1707.08973 | Holographic Turbulence in a Large Number of Dimensions | 1 | row Q1-12 |
| 1611.09310 | Currents and Radiation from the large $D$ Black Hole Membrane | 1 | row Q1-5 |
| 1511.08706 | Quasinormal modes of Gauss-Bonnet black holes at large D | 1 | a wavefunction 'not convergent' at large R; not the 1/D series |

The pattern also matches "resurgence" in other senses and hydrodynamic-gradient trans-series, which is why most hits are not about 1/D. The three new rows (Q1-11 to Q1-13) are weak: none gives a growth rate or a radius for a 1/D series. **The sweep is a bound on what these 75 texts say, not on the literature.**

## Discrepancies with the notes, the issues and the literature

Reported, not fixed.

| # | Where | Discrepancy |
|---|---|---|
| 1 | AGENTS.md, "Web access" | "The shell cannot reach websites at all (only package registries and GitHub)". On this sprite `curl` got HTTP 200 from arxiv.org, export.arxiv.org, inspirehep.net, api.crossref.org, dlmf.nist.gov and ar5iv. `notes/LIT_REVIEW.md` (#1152 addendum) and `notes/REF_CHECK.md` ("Blocked channels") say INSPIRE and arXiv were refused from the shell. The note is stale or machine-specific. |
| 2 | `notes/LIT_REVIEW.md` §1, row Emparan–Herzog | "Sec. X.C ... is FULL-TEXT-UNREAD, so this grade is a ceiling". Read now (Q1-2). It has no content on convergence or on Δ(D) beyond "less clear". The ceiling P2 stands. |
| 3 | `notes/LIT_REVIEW.md` §6 | Sorkin–Oren listed "abstract or metadata only". I read the abstract, Sec. 1, the series-expansion paragraph and the first paragraph of Sec. 5 (Q2-2). |
| 4 | Gundlach–Hilditch–Martín-García, Sec. IV.A.2 | "noninteger dimension up to 14, see Sorkin and Oren, Bland et al., Taves and Kunstatter". Sorkin–Oren: 4 ≤ D ≤ 11, "integer" does not occur in the text; Taves–Kunstatter: D = 4 to 7. Only Bland et al. has a non-integer D (3.5). |
| 5 | arXiv:1105.0878 | The abstract on INSPIRE ("we address the issue of the asymptotic behaviour of the critical exponent as the number of spacetime dimensions gets large") is not the abstract of the PDF I downloaded ("our value for the critical exponent in seven dimensions is consistent with that obtained by Bland et al ..."). I quote the PDF. Not resolved which version is which. |
| 6 | Ecker et al. 2602.10185 vs 2611.07007 | Conjecture 1 of the first, Δ → 0 as D → ∞ (weak form), against the second's $`\Delta_0\approx1.6439`$ and a lower bound $`\lim\Delta\gtrsim1.6439`$. |
| 7 | arXiv:2611.07007, Ref. [36] | Names Nathan Moinvaziri and this repository ("used the AI Claude to determine the critical solution in dimensions up to D = 61"). `grep -i moinvaziri notes/LIT_REVIEW.md` finds nothing: not recorded in the notes. |
| 8 | My own first pass (caught by `verify_ids.py`) | (a) I fetched gr-qc/0502034 for Sorkin–Oren; it is Bromley–Owen–Price. The right number is hep-th/0502034 (the repo notes had it right). (b) I wrote the Suzuki–Tanabe title with "critical dimensions"; it is "the critical dimension". (c) INSPIRE lacks the page for Bland et al. and Asnin et al.; Crossref gives 5355–5364 and 5527–5540. The three failures are in `verified_run1.tsv`. |
| 9 | INSPIRE title search | `t "large D"` finds 87 titles. Many titles write "large $D$" (for example arXiv:1611.09310), which I assume the phrase search misses; I did not test this. The citation harvests below compensate. I added citation harvests (`refersto:recid:`), e.g. 238 records citing arXiv:1302.6382. A first citation query, `refersto:arxiv:1302.6382`, was malformed (25,384 hits) and was redone. |

## What could not be done, and why

- **Read in full.** Most texts were searched by pattern and read at the passages named, not read end to end; the `Read` columns say which is which.
- **Items not opened:** see the gap statement (Heller et al., Aniceto et al., Olver, Fefferman–Graham, Graham, Joseph–Lundgren, the atomic dimensional-scaling literature, the stat-mech complex-dimension literature).
- **Equations.** pypdf garbles math. I quote an equation only where the extraction was clean, or after re-deriving it (the Emden series, `emden_series_check.py`). I did not re-derive Kol's Eq. (2.5) or Ecker et al.'s (131); the former is read as extracted, the latter is quoted only as "1/(D − 1)".
- **Whether the resonances make Δ(D) singular.** Not a literature question; no source read decides it.
- **The INSPIRE REST API has no full-text field.** Convergence statements in body text were found by downloading texts; the sweep (below) bounds this for 75 papers only.
- **Raw-data repository.** I made no `~/raw1215` clone and wrote no folder there. The texts and records are in `~/out1215/src/` (120 MB of PDFs and extracted text; not pushed; sha256 prefixes of the arXiv PDFs are in `readlog.tsv`).
- **Counts of API use.** GitHub API: 3 calls. INSPIRE REST: about 100 requests (50 queries or harvests, with paging, plus one lookup per verified identifier). arXiv API: about 50 (14 searches plus one lookup per identifier). Neither is GitHub.

## Reproduction

All commands from `~/out1215`. Python for the scripts that read downloaded text is `pdfvenv/bin/python -I` (own venv with pypdf; `~/venv` unchanged).

| Output | Command |
|---|---|
| Control for the ID checker | `~/venv/bin/python -I scripts/verify_ids.py --selftest` (prints `SELFTEST OK`) |
| All identifiers | `~/venv/bin/python -I scripts/verify_ids.py claims.tsv; ~/venv/bin/python -I scripts/verify_ids.py claims2.tsv; ~/venv/bin/python -I scripts/verify_ids.py claims3.tsv; ... claims4.tsv` (each overwrites `verified.tsv`; the saved copies are `verified_run1` to `verified_run4.tsv`) |
| Control for the quote checker | `pdfvenv/bin/python -I scripts/check_quotes.py --selftest` |
| All quotes | `pdfvenv/bin/python -I scripts/check_quotes.py quotes.tsv` (`102 quotes, 0 missing`) |
| Emden series | `~/venv/bin/python -I scripts/emden_series_check.py` and with `--mutate` |
| A text | `pdfvenv/bin/python -I scripts/fetch_text.py <arxiv-id>` then `scripts/grep_text.py <dir> '<regex>' [context] [n]` |
| A harvest, a search | `scripts/harvest.py <name> '<query>' [max]`; `scripts/inspire_search.py '<query>' [n]`; `scripts/arxiv_search.py '<query>' [n]`; `scripts/grep_corpus.py '<regex>' <name> ...` |
| Counts quoted above | ledger rows by source: `awk -F'\t' '{c[$2]++} END{for(k in c) print k,c[k]}' ledger.tsv` (INSPIRE 50, arXiv 14, WebSearch 7, Crossref 1 row for 2 lookups, NOTE 1); texts downloaded: `cut -f2 readlog.tsv \| sort -u \| wc -l` (27); unique harvested records: `~/venv/bin/python -I -c "import json,glob,os; print(len({h['metadata']['control_number'] for f in glob.glob(os.path.expanduser('~/out1215/src/*.json')) if 'bad_' not in f for h in json.load(open(f))}))"` (667); sweep: `awk -F'\t' 'NR>1 && $3!~/^0 /' sweep_largeD_conv.tsv \| wc -l` (19 rows: 18 with hits and 1 download error) |
| Rebuild this file | `pdfvenv/bin/python -I scripts/build_report.py` (joins `REPORT_head.md`, `REPORT_body.md`, the sweep table and `REPORT_tail.md`) |
| The sweep | `TITLE_RE=... pdfvenv/bin/python -I scripts/sweep_fulltext.py sweep_largeD_conv.tsv '<regex>' 75 cites_Bjorken1810 cites_QNM1502 cites_EH2003 cites_ELMST1802 cites_SuzukiTanabe1506` |

The `Error bar` question does not arise: nothing here is a measured quantity. The counts (records, hits) are exact counts of what the stated query returned on 2026-12-05; INSPIRE totals change with time.
