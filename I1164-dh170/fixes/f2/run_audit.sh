cd /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f2/tree/solver/proof
export DETLA_LA=flint OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONHASHSEED=0
N=gamma,lgamma,asin,sinh,hypgeom_u,rgamma,digamma,zeta
i=0
while read -r cmd; do
  i=$((i+1)); echo "start $i $cmd $(date -u +%H:%M)"
  nice -n 10 /home/nathan/Source/choptuik-large-d/.venv/bin/python /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f2/call_audit.py /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f2/audit_$i.json $N $cmd > /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f2/out_$i.txt 2>&1
  echo "done $i rc=$? $(date -u +%H:%M)"
done <<'CMDS'
entire_cert_rig.py planted
entire_cert_omega.py planted
b8m_bounds.py 4 73.89
b8m_lc.py 4 73.89 --rA=2e-6 --rW=2e-6 --lip
route3_head.py --lemmas
route3_bound.py --constants
route3_head.py --scope
entire_cert_omega.py real
CMDS
