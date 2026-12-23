p='/home/sprite/w364w/solver/proof/j1_h2_second.py'
s=open(p).read()
old='''        paths[t] = r
'''
new='''        paths[t] = {k: v for k, v in r.items() if not k.startswith("_")}
'''
assert old in s; s=s.replace(old,new)
open(p,'w').write(s)
