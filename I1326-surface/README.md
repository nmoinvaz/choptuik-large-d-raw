# I1326-surface: the second echoing solution at D = 2,000, on the Surface laptop

Machine: surface-laptop-4 (i7-1185G7, 4 cores / 8 threads, 32 GB, Windows 11), 6 threads, below-normal priority.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: choptuik-large-d at b56179ca; hpkernel built on this machine (hp/build.sh, fat LTO, CARGO_BUILD_JOBS=4, avx512).

The inputs (second.sh, seeds/, states/, inputs/, the scripts and win2's D = 1,291 logs) came from t5 as up.tgz.

- `second_D1291/`: the held solve at D = 1,291 from win2's seed, the known point (`HELD_ONLY=1`).
