# AC75c-sprite3: implosion profiles at gamma = 7/5, third step: non-radial counts of r^(3) to l = 40, its pair to l = 64, and the non-radial sectors of r^(5)

Machine: Fly sprite 3 (x86-64 Linux), run 2026-12-11 16:11 to 18:39 UTC. Third step of the work in AC75-sprite3/ and
AC75b-sprite3/. Code: `solver/harmony/implosion/euler_nonradial_checks.py` (options `--n`, `--im0`, `--plant`,
`--root_offset`), `euler_nonradial_pair.py`, `euler_nonradial_locate.py`, `euler_nonradial_pair_csv.py` and
`euler_nonradial_counts_csv.py` in main. Results: notes/HARMONY.md, "Non-radial unstable modes of r⁽³⁾ and r⁽⁵⁾ at
γ = 7/5".

```
counts.csv pair_l.csv            every count run, and the pairs followed in l (rebuilt by euler_nonradial_counts_csv.py and euler_nonradial_pair_csv.py on this folder)
pair_res1.csv pair_res2.csv ...  the pair of r^(3) and the two pairs of r^(5) at the two resolutions
counts/    one NAME.json, .err, .exit per count box; failed_malformed_tiles/ 15 tiles from a broken queue (exit 2, not used)
locate/    the grid locator's zeros (jsonl)
logs/      checks, scans, accuracy, float64 RK, scheduler logs, with .exit files
scripts/   the run scripts as they were run on the sprite (home-folder paths; main holds the ported ones)
queue*.txt q_*.txt   the job queues
```

Rerun on arm64 macOS from main's code: see notes/HARMONY.md; counts.csv and pair_l.csv rebuild byte for byte from this
folder.
