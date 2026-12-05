import json
W='/home/sprite/out1071/work/'
A=json.load(open(W+'analysis2_all.json')); C=json.load(open(W+'classes.json'))
Q=json.load(open(W+'quoted.json')); M=json.load(open(W+'mergetree.json')); ID=json.load(open(W+'idcheck.json'))
rows=[]
for b,c in C.items():
    if c['suggest']=='IN': continue
    r=A[b]; i=ID[b]; q=Q[b]; m=M[b]
    fr = i['n_in_main']/i['n_ids'] if i['n_ids'] else None
    rows.append((c['lacking_share'],b[7:],c['suggest'],r['n_plus'],r['ahead'],len(c['files']),i['n_in_main'],i['n_ids'],q['n_in_main'],q['n_tokens'],m['n_conflicts'],m['n_cites']))
print("lack   branch                         sug  plus ahead files | ids_in/ids | nums_in/nums | confl cites")
for x in sorted(rows):
    print(f"{x[0]:.2f} {x[1]:36s} {x[2][:4]} {x[3]:4d} {x[4]:4d} {x[5]:4d} | {x[6]:4d}/{x[7]:4d} | {x[8]:4d}/{x[9]:4d} | {x[10]:3d} {x[11]:2d}")
