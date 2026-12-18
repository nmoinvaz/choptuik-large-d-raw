# Read log, issue #365 (2026-12-18, UTC)

Every URL came from a WebSearch result or from a page that a search result linked. The two author copies were
downloaded with curl into an empty scratch directory, outside both repositories, and nothing in them was run.

## Searches

| time (UTC) | query | what it gave |
|---|---|---|
| 10:30 | Xie Tanveer "Rigorous results in steady finger selection in viscous fingering" pdf | the MaRDI record (title, DOI 10.1007/S00205-002-0235-4), arXiv:1610.00076, Crowdy's papers; no full text |
| 10:30 | Tanveer Xie "Analyticity and nonexistence of classical steady Hele-Shaw fingers" | a zendy.io listing (DOI 10.1002/cpa.3030, abstract); no full text |
| 10:30 | Saleh Tanveer Ohio State publications list pdf finger selection | other people of similar name; nothing |
| 10:30 | Xuming Xie Morgan State publications Saffman-Taylor finger rigorous | arXiv:1610.00076 and a talk of Tanveer's on people.math.osu.edu |
| 10:31 | people.math.osu.edu tanveer.1 Xie finger selection (domain people.math.osu.edu, math.osu.edu) | the two author copies below and Tanveer's home page |

## Fetches

| item | URL | outcome |
|---|---|---|
| Tanveer's home page | https://people.math.osu.edu/tanveer.1/ | HTTP 200 (WebFetch). Under "Recent Preprints" it links `paper1.revised.new.pdf` as "Rigorous Results in Steady Finger Selection (with X. Xie), Archives for Rational Mechanics and Analysis V166, pp 219-286 (2003)" and `finalpaper2.pdf` as "Analyticity and nonexistence of classical steady Hele-Shaw fingers (with X. Xie), Communications on Pure and Applied Mathematics, V56, pp 353-402 (2003)" |
| Xie–Tanveer, ARMA 166 (2003) 219–286, author copy | https://people.math.osu.edu/tanveer.1/paper1.revised.new.pdf | HTTP 200, 684902 bytes, sha256 2ed7dc1444dec0dac4397b0b1d0fe1552d70f56f093536a6ad8f04124686e0c0. 68 pages, "ARMA manuscript No. (will be inserted by the editor)"; PDF title paper1.revised.new.dvi, created 2002-07-19. The published article also has 68 pages (219–286) |
| Tanveer–Xie, CPAM 56 (2003) 353–402, author copy | https://people.math.osu.edu/tanveer.1/finalpaper2.pdf | HTTP 200, 405649 bytes, sha256 233a9ec6d28a42c7634de09535fdce10d324f5e6bdc9531bee89710fe2660040. 50 pages in the journal's style, header "Communications on Pure and Applied Mathematics, Vol. LV, 0001–0050 (2002)". The published article also has 50 pages (353–402) |
| Crossref record, ARMA | https://api.crossref.org/works/10.1007/s00205-002-0235-4 | Xuming Xie, Saleh Tanveer; Archive for Rational Mechanics and Analysis 166 (3), 219–286, print 2003-02-01; Springer |
| Crossref record, CPAM | https://api.crossref.org/works/10.1002/cpa.3030 | Saleh Tanveer, Xuming Xie; Communications on Pure and Applied Mathematics 56 (3), 353–402, print 2003-03, online 2002-07-17; Wiley |
| zbMATH Open, ARMA | https://api.zbmath.org/v1/document/_search?search_string=ti:"steady finger selection" | Zbl 1042.76020; review by K. Deckelnick restates Theorem 1.11 (1) and (2) as the preprint has them |
| zbMATH Open, CPAM | https://api.zbmath.org/v1/document/_search?search_string=ti:"nonexistence of classical steady" | Zbl 1180.76020; the summary is the paper's abstract |
| zbMATH Open, Xie's needle crystals | https://api.zbmath.org/v1/document/_search?search_string=ti:"steady needle crystals" au:Xie | Zbl 1040.80003: J. Differential Equations 197 (2004) 349–426, DOI 10.1016/S0022-0396(03)00184-0 |
| Crossref search, Tanveer 1987 | https://api.crossref.org/works?query.bibliographic=Tanveer+Analytic+theory+for+the+selection+of+a+symmetric+Saffman-Taylor+finger+in+a+Hele-Shaw+cell | DOI 10.1063/1.866225: The Physics of Fluids 30, 1589–1605 (1987), "Analytic theory for the selection of a symmetric Saffman–Taylor finger in a Hele–Shaw cell" |

The Springer and Wiley article pages were not fetched: the author copies made them unnecessary, and #987 found
Springer's page behind a sign-in.

## Extraction

- `pdftotext` (poppler 26.11.0), with and without `-layout`. The CPAM copy (Type 1 fonts with Unicode maps) came out
  as readable text, math included. The ARMA copy (dvips Type 3 fonts) lost its Greek letters, ligatures and most
  math, so its text served only to locate statements.
- `pdftoppm -r 90 -gray` rendered every page of both copies to PNG, and the ARMA statements and proofs were read from
  the page images.

## What was read

- **ARMA copy.** Pages 1–14 (abstract, introduction, notation, Theorems 1.5, 1.9, 1.11, the plan of proof), 17
  (Lemma 2.9), 19–21 (Lemma 2.12's Cauchy-integral estimate, Problem 1), 25–26 (the WKB pair and Properties 1–5),
  28–33 (Lemmas 2.35–2.42, the inverse operator U, Problem 2), 38–40 (Theorem 2.43's proof, the Weak Problem,
  Theorem 2.53), 46–47 (Theorem 3.18, the contraction), 48–59 (§4 in full: the inner equation, Theorems 4.1, 4.2,
  4.9, 4.16, 4.18, Lemmas 4.19–4.21, Theorem 4.22, the proof of Theorem 1.11). Pages 15–16, 18, 22–24, 27, 34–37,
  41–45 (the remaining estimate lemmas) and 60–66 (Appendix A, the proofs of Properties 1–5 of P) were not read
  closely. Their text was searched for assume, suppose, require, condition, restrict, provided, chosen and choose.
  That found δ₁ < K₁/2 (p. 16), λ in a compact subset of (0, 1) and a choice of b near 1 against |γ − 1| (pp.
  61–63), and nothing beyond the hypotheses in LIT_REVIEW.md §6.2.
- **CPAM copy.** Pages 1–7 (abstract, §1, Theorems 1.3 and 1.8, Assumptions 1–2, the outline, §2's equation),
  Theorems 2.40, 2.42, 3.12, 3.13, 3.18 with their proofs, and §4 in full (pages 26–37, the nonexistence proof).
  The rest of §§2–3 and Appendix A were skimmed.

## Text addressed to an AI agent

None was seen in either copy or on the pages fetched.
