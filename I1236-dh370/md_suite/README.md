# I1236-dh370/md_suite: multidouble dd-staircase-lu (f8288b4) full test suite, four backends, unfiltered

Machine dh370. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1236. md_full2.sh = t27's md_full.sh without the grep/head filters and without taskset (all 12 cpus, nice 10). Logs: default.log avx2.log native.log portable.log (each ends with its exit code), md_suite.log (stamps), forecast.txt (forecast and score).
