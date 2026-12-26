# I1330-mm5: growing modes of echoing solutions 6 to 10 at D = infinity, counted on a test field

Machine: macmini-m5-pro (arm64 macOS). https://github.com/nmoinvaz/choptuik-large-d/issues/1330

Program: `solver/inner_conv/mode_field.py` of the code repository, branches wip/i1330-modes67 and wip/i1330-modes8up.
float64, one thread a
process, python-flint 0.9.0, scipy 1.18.1, numpy 2.5.4.

The bar, written before the runs (the task's): the same whole winding number from 48 and from 96 pieces and equal to
the list; every growing rate moves by less than 1e-3 when J and M are raised; 0, 1, 2 come out to 1e-3; a mutated
operator exits 1.

| folder or file | what it holds |
|---|---|
| `sN/spectrum_J*_M*.json` | the eigenvalues of solution N in the rectangle, at each block |
| `sN/walk_J*_M*_p*.jsonl`, `_summary.json` | the points and result of each winding walk |
| `sN/state2/` | the list of solutions 8 to 10 from a second state (another a or J) |
| `s7_top105/` | solution 7 at `--top=1.05`: walks 23 = 23, both lists FAIL on the margin to the top side |
| `mutations/` | the outputs of the mutated and unmutated small runs |
| `second/` | the second program's fields of solutions 1, 6 and 7, its solves of 1 to 7, its count on 6 and its winding count on 7 |
| `logs/`, `scripts/` | what ran, with exit codes |
| `forecast.md` | forecasts written before the long runs, and their scores |

The states are those of `I1326-law-mm5/law_states.tar.xz`: `st/n1.txt`, `st/n2.txt`, `e25/n3.txt` to `e25/n7.txt`; each JSON
records its state's sha256. Solutions 8 to 10 use larger states:

| solution | state | second state |
|---|---|---|
| 8 | `I1326-ninth-mm5/newton/nodes/s8h/s8_Dinf_M49_J170_a0.0205.txt` | the same folder's `a0.0225` |
| 9 | `I1326-ninth-mm5/newton/nodes/s9n0/s9_Dinf_M57_J170_a0.028.txt` | `nodes/s9a/s9_Dinf_M41_J130_a0.028.txt` |
| 10 | `I1326-s10-win2/nodes10/s10_Dinf_M57_J250_a0.0171022.txt` | `s10_Dinf_M49_J210_a0.0177863.txt` there | The `FAIL` lines in `logs/` are those of the mutated runs, of `s7_top105` and of the second
program's run without `--near` (its list missed the shift 0).

Result: solutions 6 and 7 have 11 and 13 growing spherical modes besides the shifts 0 and 1. The second program counts
11 on solution 6.
Solutions 8, 9 and 10 have 15, 17 and 19.

The second program on solution 7 (`logs/second7*.log`) counts winding 15, so 13 growing, at J 130, M 25 on
`second/sol7.npz`, the field of the first solve (step 8e-22, its `FAIL` line in `second7.log`). `second/sol7_again_M41.npz`
is the rerun at M 41 (step 2e-33), not used by the count. Its grid searches (`second7b.log`, `second7c.log`,
`second7_re3.log`, `second7_re5.log`) were stopped before they printed any rate.
