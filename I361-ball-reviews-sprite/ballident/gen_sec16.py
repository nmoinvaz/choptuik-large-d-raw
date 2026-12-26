import re,sys
rows=[]
for l in open(sys.argv[1]):
    m=re.match(r"exit (\d+) \| ball_ident_check.py (.*?) \| (.*?) \| (\d+) s",l.strip())
    if not m: continue
    rc,cmd,last,t=m.groups()
    cmd=cmd.replace("/home/sprite/in361b/centre_36_m131.json","CENTRE").replace("/home/sprite/outballrev2/flat/flat.npz","FLAT.npz")
    rows.append((cmd,rc,last,t))
print("| command (from `solver/inner_conv`, `OMP_NUM_THREADS=1`) | exit | last line | seconds |\n|---|---|---|---|")
for cmd,rc,last,t in rows: print(f"| `ball_ident_check.py {cmd}` | {rc} | {last} | {t} |")
