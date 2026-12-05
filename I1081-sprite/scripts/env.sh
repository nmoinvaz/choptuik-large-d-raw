# sourced by the run scripts of #1081 item 2 (t5). Python: ~/venv (python-flint 0.9.0, numpy 2.5.4, Python 3.14.4)
export PY=$HOME/venv/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export NEW=$HOME/w1081/solver/proof
export OLD=$HOME/out1081/old_tree/solver/proof      # git archive d78d770e~1 (the fixed 1e-11 inflation)
export OUT=$HOME/out1081
jsonkey() { "$PY" -I -c "import json, sys; print(','.join(json.load(open(sys.argv[1]))[sys.argv[2]]))" "$1" "$2"; }
export P3=$(jsonkey $NEW/lemma6b1_runs_M3_cert/ray.json x)
