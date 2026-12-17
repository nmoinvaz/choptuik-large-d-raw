#!/bin/bash
# review_p2b's runs that reach p2b_lc.py's mpf_to_frac_up and p2b_alg's _mpi_ reads (run_p2b.sh's runs after the
# series, which batch 1 ran), each on both backends
export OUT=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/i1298
export ROOT=/Users/nathan/Source/choptuik-large-d/.claude/worktrees/agent-a11e7bf021517b6e1
P=$OUT/scripts/pair.sh
D=solver/proof/review_p2b
date -u '+start %H:%M:%S'
$P p2b_lc_cells $D p2b_lc.py --mode=cells --log=p2b_lc_cells.log
$P p2b_lc_box $D p2b_lc.py --mode=box --crude_d --notesH --log=p2b_lc_box_crude_d_notesH.log
for m in tauD taub rho4 kernelH NL nod0 gamma3; do $P p2b_lc_box_mut_$m $D p2b_lc.py --mode=box --crude_d --notesH --mutate=$m; done
$P p2b_lcj_cells $D p2b_lcj.py --h=p2b_lc_cells.json --log=p2b_lcj_cells.log
$P p2b_lcj_cert $D p2b_lcj.py --h=cert --tag=cert --log=p2b_lcj_cert.log
for m in noend omega nodecay shape; do $P p2b_lcj_mut_$m $D p2b_lcj.py --h=p2b_lc_cells.json --mutate=$m; done
$P p2b_compare_lc_box $D p2b_compare_lc.py --mode=box --crude_d --notesH --certlog=b8m_lc_K4_preP2b.log --certlip=b8m_lc_lip_preP2b.json --log=p2b_compare_lc_box.log
$P p2b_compare_lc_cells $D p2b_compare_lc.py --mode=cells --certlog=b8m_lc_K4_preP2b.log --certlip=b8m_lc_lip_preP2b.json --log=p2b_compare_lc_cells.log
$P p2b_compare_lc_cells_F3 $D p2b_compare_lc.py --mode=cells --certlog=b8m_lc_K4.log --certlip=b8m_lc_lip.json --log=p2b_compare_lc_cells_F3.log
$P p2b_compare_lc_box_mut_Larc $D p2b_compare_lc.py --mode=box --crude_d --notesH --mutate=Larc --log=p2b_compare_lc_box_mut_Larc.log
$P p2b_atoms_cmp $D p2b_atoms_cmp.py
date -u '+end %H:%M:%S'
