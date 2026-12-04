#!/bin/bash
# regenerate the three structure logs with the commands of the audit (audit.tsv), into $1; run from solver/proof
D=$1; PY=${PY:-python3}; mkdir -p $D
$PY certify_M2_fd.py structure 1 --centre=data/A_M_point_M1.json --fd=data/A_M2_fd_M1.json > $D/A_M2_structure_M1.log 2>&1
( $PY certify_M2_fd.py structure 3 --centre=data/A_M_refine_M3_c.json --use_out --fd=data/A_M2_fd_M3.json; $PY certify_M2_fd.py structure 3 --centre=data/A_M_refine_M3_c.json --use_out --fd=data/A_M2_fd_M3.json --chart=data/A_M2_chart_M3.json ) > $D/A_M2_structure_M3.log 2>&1
( $PY certify_M2_fd.py structure 5 --centre=data/A_M_refine_M5_d.json --use_out --fd=data/A_M2_fd_M5.json; $PY certify_M2_fd.py structure 5 --centre=data/A_M_refine_M5_d.json --use_out --fd=data/A_M2_fd_M5.json --chart=data/A_M2_chart_M5.json ) > $D/A_M2_structure_M5.log 2>&1
