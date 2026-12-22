# I1273-dh610: |F1| and beta on the walk of #1302 to D 3.00621875 (2026-12-22)

Machine: dh610-fedora (i7-12700).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1302 (section 21 of notes/LOW_D.md, #1273)

`stage5/`: `forecast.md` (before the new states were read), the logs of `mcheck`, `table`, `score`, `peak`, `planted` and their mutations, `note_numbers.log`, `sens.log`, `REPORT.md`. The states are in `I1302-dh610/stage5/`. `f1_fit.log` was made before the window fix in lowD_endgame.py: it drops the rows at D 3.1 and 3.2 from their windows and reads "undecided"; with them it reads the logarithm.
