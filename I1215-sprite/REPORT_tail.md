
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
