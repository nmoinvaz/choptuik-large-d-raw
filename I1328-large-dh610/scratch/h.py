import sys
src=open('scratch/d4cmp.py').read().split('\n'); exec('\n'.join(src[1:src.index(next(l for l in src if l.startswith('    return')))+1]))
for p in sys.argv[1:]: print('%-34s'%p, ' '.join('%.0e'%abs(v) for v in rd(p)))
