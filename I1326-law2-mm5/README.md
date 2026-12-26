# I1326-law2-mm5: echoing solutions 18 to 100 at D = infinity with all digits, and the logs of every chain

Machine: macmini-m5-pro (Apple M5 Pro, macOS), at most 4 threads at nice 10.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

The runs behind notes/LADDER_LAW.md, from solution 18 on. Solutions 1 to 17 are in I1326-law-mm5.

| file | content |
|---|---|
| states/nA_B.tar.xz | the accepted states of the solutions A to B (18 to 50, then every fifth), up/nN_Mm.txt at each number of harmonics m, up/nN_Jup.txt with about 20 more powers, up/nN_a2.txt in another map |
| states/n75_M81.tar.xz, n85_90, n95, n100 | the later steps: 75 at 81 harmonics, and 85 to 100 at every number of harmonics |
| kk2/ | solves off the list, with the shape held near solution 30 and at omega 4, 5 and 6: the states (npz) and their readings |
| checks/m30_dir22.tar.xz | solution 30 at 25, 33 and 41 harmonics, and 22 with its neighbors at 57 |
| held/ | solves with omega of a solution and the shape held at l: held_wOMEGA_lL_JJ_MM.npz with the powers of Y, the map's a and omega, for `ladder_law_tail.py parts`; and the readings of the solves with a fixed shape. The solves at l 5.7 and above for solutions 28 and 36 use solver/inner_conv/ladder_newton.cpp built with -DFL=5 -DIL=9 -DGROW=124. near.csv has one row per power for `parts`. settle.csv and the two files with l6.8 belong to a test that was ended before its values were read (notes/LADDER_LAW.md) |
| solver_dd/ | the double-double build used for solves with the shape held: ladder_newton_n.cpp and ladder_dd.h of the branch wip/i1326-lowd-speed (ae7351cab), with a stop rule relative to the size of the fields |
| logs/logs.tar.gz | the logs of all chains to 80, the scripts that ran them, and the table of the counts |
| logs/logs3.tar.gz | the logs and scripts of the held solves |
| logs/logs2.tar.gz | the same for 80 to 100 and for the tests of the note |

A state is text: M, J and the map's scale a, then omega, then for each power 0 to J the odd harmonics 1 to M of Y and
of Z, each as real and imaginary part. `read` in solver/inner_conv/ladder_climb.py reads it, and
`ladder_climb.py leap OUT N 57 --near=... --exe=FILE` solves the next one from the states in a folder OUT.
The best state of a solution is the one with the most harmonics. 57 harmonics are too few for 85 and up: those
states are kept only as starts.
