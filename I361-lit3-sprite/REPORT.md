# REPORT, issue #361 lit3: the earlier work on three certified statements, and three references

Start 2026-12-24 14:27 UTC, end 14:54 UTC (clock, `date -u`). Branch `wip/i361-lit3`, from 7f4888785. Patches:
`~/out361lit3/patches/0001..0010`. Files changed: `notes/LIT_REVIEW.md` (new section at the end),
`notes/REF_CHECK.md` (new addendum at the end). Nothing else in the repository.

## Verdict

**No work read has any of the three statements.**
- **(1) Existence for every real D ≥ 772.** Closest: Reiterer and Trubowitz, CMP 368, 143 (2019): the same equations and
  the same kind of proof (contraction in a weighted ℓ¹ space of Fourier–Chebyshev coefficients), D = 4 only. Nothing
  covers another D for the Einstein–scalar system; no large-D work (Emparan–Herzog, Rozali–Way, Ecker et al.,
  Clark–Pimentel) proves anything.
- **(2) Exactly one growing spherical mode.** No work counts the growing modes of Choptuik's solution at any D;
  Gundlach's 2024 talk lists a proof as open. Counts of the *same kind* exist for other problems and must be cited:
  Lanford's computer-assisted proof (IHES preprint April 1981, Bull. AMS 1982) that the Feigenbaum fixed point has one
  expanding eigenvalue, in an ℓ¹ space of Taylor coefficients, with interval arithmetic; Guo, Hadžić, Jang and
  Schrecker (arXiv:2509.12435) for the Larson–Penston profile (exactly one eigenvalue with non-negative real part,
  energy estimates and interval arithmetic); Arioli–Koch and Barker–Zumbrun by the argument principle on an Evans
  function. None counts by a winding number in Fourier modes and powers at once.
- **(3) Period enclosed.** Reiterer and Trubowitz enclose K (half the period) at D = 4 to 10⁻⁸⁰. At D = ∞ only
  numerics (Ecker, Ecker, Grumiller, arXiv:2611.07007, 1.6439).

## Earlier work (for a public text; each reference verified, see REF_CHECK.md)

1. Reiterer, Trubowitz, Commun. Math. Phys. 368, 143–186 (2019): computer-assisted existence of Choptuik's solution at D = 4, half-period K enclosed to 10⁻⁸⁰; perturbations not studied.
2. Gundlach, Phys. Rev. D 55, 695 (1997), and Martín-García, Gundlach, Phys. Rev. D 59, 064031 (1999): the numerical count of one growing mode; Gundlach's 2024 talk lists a proof as open.
3. Guo, Hadžić, Jang, Schrecker, arXiv:2509.12435 (2025, preprint): proof, with interval arithmetic, that the Larson–Penston collapse has one non-negative eigenvalue.
4. Lanford, Bull. Amer. Math. Soc. 6, 427–434 (1982) (IHES/P/81/17; Physica A 124, 465–470 (1984)): computer-assisted proof of one expanding eigenvalue at the Feigenbaum fixed point.
5. Arioli, Koch, Nonlinear Anal. 113, 51–70 (2015); Barker, Zumbrun, Math. Models Methods Appl. Sci. 26, 2451–2469 (2016): eigenvalue counts by the argument principle on an Evans function.
6. Lessard, Mireles James, J. Comput. Dyn. 7, 123–158 (2020); Gameiro, Lessard, SIAM J. Appl. Dyn. Syst. 16, 687–728 (2017): validated Morse indices in a Chebyshev basis; Floquet exponents of periodic orbits in a Fourier basis.
7. Gohberg, Sigal, Mat. Sb. 84 (126), 607–629 (1971) (Math. USSR-Sb. 13, 603–625): operator Rouché theorem.
8. Ecker, Ecker, Grumiller, Jechtl, SciPost Phys. 20, 176 (2026); Emparan, Herzog, Rev. Mod. Phys. 92, 045005 (2020): the echoing solution at continuous D and the large-D programme (numerical and formal).

## The three references (item 5)

| Reference | What was read | Our use |
|---|---|---|
| Gohberg, Sigal 1971 | English translation, §2 incl. Theorem 2.2 and the definitions of "normal" and M; start of §6 | Hypotheses fit. The note's condition on 1 − X′(1 − K_s) is Theorem 2.2's ‖A⁻¹S‖ < 1 when X′ is the exact inverse of the block; the homotopy needs Theorem 2.2 between neighbouring s. |
| Ehlich, Zeller 1964 | zbMATH review only (paper: Springer 503) | Case 2 of the review: zeros of T_m, degree n < m, constant 1/cos(πn/2m). `nk_box.py` uses the zeros of T_K with d < N: same constant and hypothesis. A linear-program check (ez_check.py) finds it attained at N = 6, d = 3 and never exceeded; `--mutate` (d − 1) fails with exit 1. |
| Trefethen, ATAP, Thm 8.2 | chapter 8's source file on the book's site (printed book not seen) | Thm 8.2 is ‖f − f_n‖ ≤ 2Mρ^(−n)/(ρ − 1): the note's ε. The coefficient bound is Thm 8.1 in this source. The Banach-value step (a functional) is right and not in the book. |

## Branch's commits

```
5339e1865 notes: reword one 'searched and not found' item in the #361 addendum
d9f55ed69 notes: state Gohberg-Sigal's multiplicity and fix two quoted lines in the #361 addendum
3e786be56 notes: record the Einstein-Vlasov self-similar works in the #361 addendum
089d6fcea notes: table of self-similar collapse results by dimension in the #361 addendum
ec265a1fd notes: add the Floquet-exponent proofs of Gameiro-Lessard to the #361 addendum
f63d95f10 notes: REF_CHECK rows for the three references and the earlier-work entry
5b601c56d notes: cite Koch 2016's abstract in the #361 addendum
b38219b0a notes: add Lanford's count of the expanding eigenvalue to the #361 addendum
d3dd2018a notes: fix quotes and rows in the #361 earlier-work addendum
f9b9fa0ca notes: LIT_REVIEW addendum on earlier work for #361 (draft)
```

## Commands, exit codes, decisive lines

| Command (from the root unless said) | Exit | Decisive line |
|---|---|---|
| `scripts/ez_check.py 6 3 zeros` | 0 | `N 6 d 3 zeros: worst ratio 1.414214, formula 1.414214, OK` |
| `scripts/ez_check.py 10 4 zeros --mutate` | 1 | `worst ratio 1.211146, formula 1.122326, EXCEEDS` |
| the 14 cases of `ez_check.log` | 0 | every ratio at most the formula |
| `wrap_prose.py --since 7f4888785` | 0 | `0 of 208 files gained prose lines over 120` |
| `proof_status_lint.py` | 0 | `0 lines listed, 52 results in the reference` |
| `check_links.py` | 0 | `1923 links checked, 0 broken` |
| `make_doc_index.py check` | 0 | `check: pass` (`write` changed nothing: no new note file) |
| `check_csv_makers.py` | 0 | `354 tracked CSVs: 299 named by a script, 66 covered by the registry` (no CSV added) |
| `solver/proof/check_la_sites.py` | 0 | `3005 sites, 3005 exempt, 0 left, 0 stale exemptions, 0 false premises` |

Fetching, not repository commands: curl to arXiv e-print, export.arxiv.org, inspirehep.net, api.crossref.org, mathnet.ru,
zbmath.org, chebfun.org, par.nsf.gov, IHES and Harvard archives, author pages; hashes in `read_log.md`. Scripts used
(not added to the repository, they are search helpers and a one-off check): `~/out361lit3/scripts/`
(`ez_check.py`, `arxiv_q.py`, `arxiv_abs.py`, `inspire_q.py`, `inspire_ids.py`, `crossref_q.py`, `crossref_s.py`,
`ocr_pdf.py`). `ez_check.py` is real-valued, no `np.longdouble`. For the raw-data repository folder of this issue:
`read_log.md`, `search_log.md`, `ez_check.log`, `ez_check_mutate.log`, `rt_citing.json`, `s2_rt.json`, `scripts/`.
No run took over 10 minutes, so no forecast file.

## Not done

- Ehlich and Zeller's paper itself (Springer 503), Trefethen's printed book (edition and page of "Theorem 8.2"),
  Lanford's Bull. AMS version (AMS 403), Eckmann–Koch–Wittwer 1984, Eckmann–Wittwer 1985, Koch 2016's text.
- Proofs of W7's energy estimates; the proof of Gohberg–Sigal Theorem 2.2 beyond its first page.
- Per-author sweeps only for Reiterer, Trubowitz, Ecker (both), Grumiller, Jechtl, Hadžić, Jang, Schrecker. Not for
  Lanford, Koch, Arioli, Barker, Zumbrun, Lessard, Donninger, Gundlach.
- No search of earlier counts in other fields before 1981. Semantic Scholar and OpenAlex citation lists beyond the 24
  entries of Reiterer–Trubowitz. The Einstein–Vlasov and Christodoulou papers by abstract or record only.
- Not iterated to dry.

## Anything wrong in the notes (reported, not fixed)

1. **AGENTS.md: "The shell cannot reach websites at all."** On this sprite the shell reached arXiv, INSPIRE, Crossref,
   Mathnet, zbMATH, chebfun.org, par.nsf.gov, IHES and Harvard archives; not the AMS (403), Springer (503), uu.se.
2. **LIT_REVIEW.md, #1326 entry, "The count of growing modes, by method"**: "No proof of the count for a solution that
   is not explicit was found" holds for DSS only. For a CSS, non-explicit profile, arXiv:2509.12435 has one (energy
   estimates plus interval arithmetic), and the list of methods (i)–(v) lacks it. The same entry has no computer-assisted
   count before 2014; Lanford's is of 1981.
3. **proof/A_all_spacetime_review.md, Theorem M**: "I read secondary statements of it, not the paper." The translation's
   Theorem 2.2 was read here and fits.
4. **proof/A_all.md §7**: "the N Chebyshev nodes" should say the zeros of T_N (first kind): that is the case of Ehlich
   and Zeller's paper the constant comes from. `nk_box.py` has the zeros.
5. **Lanford 1982's pages**: Crossref has 427–435, the task and the AMS page 427–434. Unresolved.
6. **The task's "Barker, Nguyen, Sandstede, Ventura, Wahl"**: arXiv:1710.02500 spells the third author "Sandstone"; the
   paper (Physica D 367, 2018) is a numerical Evans-function scheme, not a count.
7. Trefethen: arXiv:2604.19725 cites "Theorem 8.2" for the coefficient bound; the chapter source has it as 8.1.

## Proposed findings row (≤400 characters)

Earlier work on the three certified statements read (#361, LIT_REVIEW.md): no work read proves existence of the echoing solution for D ≠ 4 or any count of its growing modes. Reiterer–Trubowitz (D = 4, K to 1e-80); counts of one unstable eigenvalue exist for other problems (Lanford 1981, Guo–Hadžić–Jang–Schrecker 2025). *certified* (our statements); literature statement limited to works read.

## Proposed issue comment

Literature read for #361 (branch `wip/i361-lit3`, LIT_REVIEW.md last section, REF_CHECK.md last addendum). None of the works read has any of the three statements. Closest: Reiterer–Trubowitz (existence at D = 4 and K to 1e-80; perturbations not studied); Gundlach's 2024 talk lists a proof of the codimension-one count as open. Counts of one unstable eigenvalue by computer exist for other problems and should be cited: Lanford (IHES 1981, Bull. AMS 1982, Feigenbaum fixed point), Guo–Hadžić–Jang–Schrecker (arXiv:2509.12435, Larson–Penston), Arioli–Koch and Barker–Zumbrun (Evans function, argument principle). No large-D work proves anything. Three references: Gohberg–Sigal Thm 2.2 read and fits (hypotheses match when the block inverse is exact; the homotopy uses it between neighbours); Ehlich–Zeller from the zbMATH review (zeros of T_m, constant 1/cos(πn/2m), the constant `nk_box.py` uses; an LP check hits it at N=6, d=3); Trefethen Thm 8.2 is the truncation bound used (coefficient bound is 8.1 in the chapter source). Corrections for the coordinator: LIT_REVIEW #1326 entry on non-explicit counts (CSS exists), A_all.md §7 "N Chebyshev nodes" -> zeros of T_N, Theorem M's "secondary statements". No novelty sentence added.
