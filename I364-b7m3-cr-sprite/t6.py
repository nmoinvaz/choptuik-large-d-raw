import sys, os, json
H='/home/sprite/w364cr/solver/proof'
W=os.path.expanduser('~/out364cr/cx/work_2e-9')
patch = sys.argv[1]=='patch'
sys.argv=['b7_M3_complex.py','b7cx',f'--work={W}','--box=2e-9','--tubefac=16080','--chain=0.0033,0.0048,0.00855','--chain_lnn=100','--chain_anchor=0.0026','--paths_real=b7_M3_path_far.json','--lnn=102.5',f'--out={os.path.expanduser("~/out364cr/t6_"+sys.argv[1]+".json")}']
sys.path.insert(0,H)
os.chdir(H)
import b7_M3_complex as X
if patch:
    X.patch_complex()
sys.exit(X.cmd_b7cx())
