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
