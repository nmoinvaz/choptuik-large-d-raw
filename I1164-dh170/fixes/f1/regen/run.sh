cd /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f1/casc/solver/proof
export DETLA_LA=flint OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONHASHSEED=0
run() { echo "start $* $(date -u +%H:%M:%S)"; nice -n 10 /home/nathan/Source/choptuik-large-d/.venv/bin/python "$@" > /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f1/casc/out_$(echo "$*" | tr ' /=' '___' | cut -c1-60).txt 2>&1; echo "rc=$?"; }
run b5_bounds.py --kappa=0.3 --Z=0.0085 --json=b5_bounds_k0.3_Z0.0085.json
run b5_jump.py --json=b5_jump.json
run b5_jump.py --h8log=b8m_h8_K4_L73.89_d0_1e7.log --json=b5_jump_d0_1e7.json
run b5_jump.py --h8log=b8m_h8_K4_L73.89_d0_1e6.log --json=b5_jump_d0_1e6.json
run b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e7.json --json=b7_ift.json
run b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e6.json
run b7_ift.py --adj=b7_adjoint.json --jump=b5_jump.json
run b5_threshold.py
echo ALLDONE
