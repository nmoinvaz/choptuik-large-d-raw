# I1330-modes-review-sprite: second review of the shift theorem at D = infinity and of the growing-mode counts of solutions 6 and 7

Machine: choptuik-sprite4 (8 vCPU AMD EPYC, x86-64 Linux).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1330

- `final/`: the logs of every run quoted in proof/A_all_modes_shift_review2.md, the exit codes (`exits.txt`), the lists of rates (json) and the memory record (`rss.log`).
- `rates/`: lists of rates at other sizes of the matrix, made while the program was written.
- `forecast.md`: the forecasts written before the runs, with their scores.
- `dbg3_residual_by_harmonic.log`: the residual of the stored state by harmonic, the reason for reading it on |mu| up to 25.

Program: solver/inner_conv/mode_shift_review2.py. States: `law_states.tar.xz` of I1326-law-mm5. The rates compared with: solver/inner_conv/data/mode_field.csv.
