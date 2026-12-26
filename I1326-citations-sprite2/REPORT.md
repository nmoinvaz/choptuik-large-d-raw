# Report, issue #1326: citation lists

Started 2026-12-26 11:02 UTC, finished 11:49 UTC (`date -u`). Branch `wip/i1326-citations`, five commits on dfe0f6f3c.
Patches: `~/outcites/patches/0001..0005`. Nothing was pushed (no credentials).

## Verdict

No paper found makes S1, S2, S3 or S5 old. One paper makes the wording of S4's neighborhood wrong: our "related
existence proofs" list omits the closest proof with gravity.

| Statement | Closest prior statement (as read) | Wording must change? |
|---|---|---|
| S1 list of DSS solutions | Bizoń–Chmaj–Schmidt, gr-qc/0608102: second DSS of 5D vacuum with two unstable modes, and "tempting to conjecture ... a countable family of DSS solutions with increasing number of unstable modes". Nothing for the scalar field in 782 citing works | No |
| S2 growing modes 2n − 1 | Fluid CSS +1 per branch (Clark–Pimentel 2612.11918); YM, wave maps, sigma model +1 (n modes); **step 2 for Abresch–Langer curves: F-index 2n − 5** (Baldauf–Sun 1808.03936, the theorem on Γ_{m,n}). No count above two for a DSS scalar solution | Physics l. 241–244: say "steps of two against their steps of one" |
| S3 every real D ≥ 200 | Reiterer–Trubowitz 1203.3766 ("Main result", D = 4, no perturbations); Cadiot–Ionescu–Palasek 2610.06678 Thm 1 (wave equation; all d ≥ 9, p = 3, by dummy variables) | No |
| S4 every real D > 3, infinitely many smooth CSS | **Bizoń–Wasserman, CQG 19, 3309, gr-qc/0201046, Theorem 1:** for 0 ≤ α < 1/2 and every n ≥ 0 an analytic solution with n oscillations, SU(2) sigma model with gravity, D = 4, by shooting. Also Dai–Duyckaerts 2004.08802 (all N ≥ 3, wave equation) | Yes: echofree l. 148–151 needs both; l. 134 should say which class Zhao's family is (Frolov 1999 and Soda–Hirata 1996 are the κ = 0 family at every n, not the same class) |
| S5 heat equation along a moving curve; mode shift 2 | Rozali–Way 1807.10283, Eqs. (2.8): "resembles a heat equation with spatial and temporal coordinates swapped"; Halldórsson 1212.0276 Thm 9.1. No link of the two, no stability, eigenvalue or index of a flow in R^{1,1}, and no shift by 2, in 14 arXiv queries, 4 web searches, 11 INSPIRE keyword searches | No |

Sentences to change or cite (file:line, nothing edited) are in the table of the addendum. The ones that matter:

- `paper/echofree/main.tex:148-151` ("Related existence proofs ..."): add Bizoń–Wasserman (gr-qc/0201046, Thm 1) and
  Dai–Duyckaerts (2004.08802); optionally Bizoń–Maison–Wasserman (0905.3834).
- `paper/echofree/main.tex:134` ("Zhao has the family in every dimension"): name the class.
- `paper/physics/main.tex:241-244` ("fit that picture, in steps of two"): their step is one.
- `paper/physics/main.tex:236`, `paper/math/main.tex:105-109`, `146-151`: stand as written.

## Commits

```
3b332f6d8 notes: add the citation-list addendum of #1326 to LIT_REVIEW
b209efecb lit: add bib_check.py and quote_check.py for #1326
4f3149f19 lit: add inspire_search.py and curve_search.py for #1326
a3075f515 lit: add cites_filter.py and tex_fetch.py for #1326
4e99cdf8f lit: add cites_fetch.py, forward citation lists for #1326
```

The last commit also holds the `make_doc_index.py write` change to SOFTWARE.md (a new folder `solver/lit/`).

## Commands and results

| Command | Exit | Decisive line |
|---|---|---|
| `cites_fetch.py ~/outcites/lists --sources=inspire` | 0 | 26 lists, e.g. Rozali–Way 14, Reiterer–Trubowitz 30, Gundlach 1997 151, Christodoulou 306 |
| `cites_fetch.py ... --sources=s2 --only=...` | 0 | 11 of 14 requests answered; 3 HTTP 429 (EEG once, Zhao twice) |
| `cites_fetch.py ... --sources=openalex` | failed | "Rate limit exceeded ... Insufficient budget" (shared IP budget spent) |
| `cites_filter.py lists out` | 0 | 782 distinct citing works, 222 kept |
| `cites_filter.py --selftest` | 0 | `selftest ok` |
| `cites_filter.py lists outm --mutate=nofilter` | **1** | kept = all 782, the control fires |
| `tex_fetch.py src $(cat ids_all.txt) --words=...` | 0 | 419 ids; 2 no TeX, 1 HTTP 403 |
| `inspire_search.py ins2` | 0 | counts 3, 0, 5, 5, 21, 2, 7, 7, 0, 4, 1 |
| `inspire_search.py ins3 --mutate=badquery` | **1** | `control hits 0` |
| `curve_search.py curve` | 0 | 14 arXiv queries (1, 4, 0, 5, 4, 0, 1, 0, 0, 0, 2, 0, 0, 1); S2 search 13 of 14 failed (429) |
| `curve_search.py ctest --mutate=badquery` | **1** | `control rows 0` |
| `bib_check.py bib_check.csv <22 ids>` | 0 | titles agree with INSPIRE for the INSPIRE-indexed ones; math papers checked with Crossref by hand (`NO` rows are "not in INSPIRE") |
| `bib_check.py ... --mutate=wrongid` | **1** | first id compared with another record |
| `quote_check.py src quotes.tsv` | 0 | 15 of 15 quotations found in the TeX |
| `quote_check.py ... --mutate=alter` | **1** | altered quotation not found |
| `wrap_prose.py --since dfe0f6f3c` | 0 | 0 of 298 files gained long prose lines |
| `proof_status_lint.py` | 0 | `0 lines listed, 53 results in the reference` |
| `check_links.py` | 0 | 2580 links checked, 0 broken |
| `make_doc_index.py check` | 0 | after `make_doc_index.py write` (first run failed: SOFTWARE.md folder list stale) |
| `check_la_sites.py` (solver/proof) | 0 | 3081 sites, 0 left |
| `check_csv_makers.py` | 0 | 648 tracked CSVs; the CSVs of this task are in `~/outcites`, untracked |

The scripts need no `np.longdouble`.

## Files in ~/outcites

- `lists/<source>_<tag>.csv`: one file per cited work and source (INSPIRE 26, Semantic Scholar 11), `lists/ledger.csv`.
- `out/all_citing.csv` (782), `out/kept.csv` (222), `out/counts.csv`; `kept_read_status.csv` (TeX status, hits, my reading).
- `ins2/inspire_search.csv` and ledger; `curve/curve_search.csv` and `curve_ledger.csv`.
- `grep_all.txt` (word-list hits in 419 e-prints), `src/` (downloaded e-prints, untrusted, never run), `bib_check.csv`, `quotes.tsv`.

## Not done

- OpenAlex lists (budget spent) and most Semantic Scholar searches (429). Halldórsson's OpenAlex count 24 against 11 in
  Semantic Scholar is unreconciled. Zhao's citers (Semantic Scholar 429; INSPIRE has 0).
- The 222 kept works were not read in full. 206 had their TeX scanned for a word list and about 30 (gravity side) had the
  hits read; about 15 were read at the passages named in the addendum. 16 kept works have no TeX or no arXiv id.
- Not obtained: Epstein–Weinstein 1987, Abresch–Langer 1986, Christodoulou 1994, Roberts 1989, Au and Halldórsson's
  Euclidean paper (search results only), the Dias–Santos–Way companion ("in preparation").
- S5's second half (a mode is a test field's mode shifted by 2) is in `proof/A_all_modes_shift.md`, which says "Not reviewed".
  The two papers do not state it; I searched for a prior statement and found none, but searched only the curve side and the
  Rozali–Way, Clark–Pimentel and Ecker et al. TeX.
- The no-gravity equations of Rozali–Way's (2.8) were compared to ours only by the sentence; I did not redo the change of variables.

## Anything wrong in the notes

1. LIT_REVIEW addendum 2026-12-24: "Bizoń–Wasserman, CQG 19, 3309 (not obtained)". It is arXiv gr-qc/0201046 and is now read.
   Its Theorem 1 is missing from the proofs lists ("Found in none", "Closest work (b)").
2. NEW_MATH.md "Prior work on solutions without an echo": omits Bizoń–Wasserman and Dai–Duyckaerts; "no citation index" lines
   (also LIT_REVIEW §7, §8 and the 2026-12-25 curve-flow addendum) are superseded by INSPIRE lists.
3. NEAR_SECOND.md l. 119: Liebling's paper also says the DSS has multiple unstable modes for κ ≳ 0.1.

## Proposed findings row (status: conditional on the channels INSPIRE, Semantic Scholar and arXiv)

F1326: Citation lists of 26 named works (782 distinct citing works, 222 on self-similarity) show no earlier second DSS
solution of the scalar field and no DSS count above two. Nearest proofs: Bizoń–Wasserman 2002 Thm 1 (countable analytic CSS
family with gravity, D = 4) and Dai–Duyckaerts (all N ≥ 3, no gravity); echofree's list lacks both. Baldauf–Sun: F-index 2n − 5.

## Proposed issue comment

Citation search for #1326 is done. 782 works cite the 26 papers named (INSPIRE and Semantic Scholar; OpenAlex refused
its lists, its daily budget was spent). 222 name self-similarity with one of the second words.

None of them reports a second discretely self-similar solution of the scalar field, a count of growing modes above two for
one, a heat equation along a moving curve with the curve flow named, or a computer-assisted existence proof at another D.
The closest items:

| Statement | Closest prior work |
|---|---|
| S1, S2 | Bizoń–Chmaj–Schmidt (2006): second DSS with two modes, conjecture of a family; fluids and YM +1 per member; Abresch–Langer curves have F-index 2n − 5 (Baldauf–Sun) |
| S3 | Reiterer–Trubowitz (D = 4); Cadiot–Ionescu–Palasek (wave equation, all d ≥ 9) |
| S4 | **Bizoń–Wasserman 2002, Theorem 1:** countable family of analytic CSS solutions with gravity, D = 4 (sigma model); Dai–Duyckaerts, all N ≥ 3 (wave equation) |
| S5 | Rozali–Way (2.8) and Halldórsson Thm 9.1, not linked to each other in any text found |

Wording to change: echofree l. 148–151 and 134, physics l. 241–244. Details, counts and the ledger are in the addendum of
2026-12-26 in notes/LIT_REVIEW.md; lists are in `~/outcites` on the sprite. The kept works were scanned, not all read in full.
