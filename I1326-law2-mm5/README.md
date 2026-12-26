# I1326-law2-mm5: echoing solutions 18 to 80 at D = infinity with all digits, and the logs of every chain

Machine: macmini-m5-pro (Apple M5 Pro, macOS), at most 4 threads at nice 10.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

The runs behind notes/LADDER_LAW.md, from solution 18 on. Solutions 1 to 17 are in I1326-law-mm5.

| file | content |
|---|---|
| states/nA_B.tar.xz | the accepted states of the solutions A to B (18 to 50, then every fifth), up/nN_Mm.txt at each number of harmonics m, up/nN_Jup.txt with about 20 more powers, up/nN_a2.txt in another map |
| logs/logs.tar.gz | the logs of all chains, the scripts that ran them, and the table of the counts |

A state is text: M, J and the map's scale a, then omega, then for each power 0 to J the odd harmonics 1 to M of Y and
of Z, each as real and imaginary part. `read` in solver/inner_conv/ladder_climb.py reads it, and
`ladder_climb.py leap OUT N 57 --near=... --exe=FILE` solves the next one from the states in a folder OUT.
The best state of a solution is the one with the most harmonics. States of 85 and 90 with 57 harmonics are not here:
that is too few there.
