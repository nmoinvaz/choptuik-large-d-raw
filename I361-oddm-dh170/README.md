# I361-oddm-dh170: runs of nk_point.py --cut=M at D = infinity for every odd M from 1 to 181, and 199, 259

Machine: dh170-fedora (i7, 4 cores, 31 GB), python-flint 0.9.0, FLINT 3.6.0, venv-1274.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

`runs.tar.xz` holds every log and error file of the runs (`allN`, `cutN_bM`, `cutN`, `lowN_bM`, `wideN`), the starts
`START_N.npz` and their logs, the drivers (`cutall2.sh` made the runs `all43` to `all181`) and the return codes (`*.rc`).
The files named `cutsec*` belong to the second solution. `cutcheck*` and `*--mutate=*` are controls that must fail.
The center `inf130.json` of the full solution is in `I361-modes/center/`.
`all171.log` and `all181.log` are two of the logs, unpacked, as examples.
`solver/inner_conv/data/trunc_cut.csv` in the main repository is made from these logs by `trunc_cut_table.py`.
