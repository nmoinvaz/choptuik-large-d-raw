# Eleventh batch: two stored logs whose first forms left lines out: b5_label's third mutation (sum) and hier.py's M = 3
# zero (the stored log's header and start residuals are reproduced by this form).
UNITS = [
    {"id": "k_b5_label_mutations", "fam": "b5", "exp": 0, "limit": 1800,
     "cmd": "( for m in Ct2 scale; do $PY b5_label.py check --mutate=$m 2>&1 | grep -E 'FAIL|MUTATION'; echo \"exit $?\"; done; "
            "$PY b5_jump.py --mutate=sum 2>&1 | tail -n 1 ) > b5_label_mutations.log 2>&1; exit 0",
     "outs": ["b5_label_mutations.log"]},
    {"id": "k_hier_M3_zero", "fam": "lemmas_M", "exp": 0, "limit": 1800,
     "cmd": "$PY -u ../inner_stokes/hier.py 3 2.7265 1.0156 --x=0.1445,0.01118 --xi1=0.2 --procs 1 "
            "> lemmas_M_runs/hier_M3_zero.log 2>&1; exit 0",
     "outs": ["lemmas_M_runs/hier_M3_zero.log"]},
]
