"""storeframe.py N: copy frame seed N's Krawczyk logs into lemmas_M_runs/echo_zeros_M5 and count the leaves of its box that differ from the record box"""
import json, sys, shutil
N = sys.argv[1]
O = '/home/nathan/Source/out-360s5/frame/'
D = '/home/nathan/Source/choptuik-360s5/solver/proof/lemmas_M_runs/echo_zeros_M5/'
shutil.copy(O + f'krawczyk_sub_s{N}.log', D + f'frame_s2b_s{N}.log')
shutil.copy(O + f'krawczyk_s{N}.log', D + f'frame_s2b_s{N}_box.log')
a = json.load(open(O + f'box_s{N}.json')); b = json.load(open('/home/nathan/Source/choptuik-360s5/solver/proof/data/A_M2_box_M5_s2b_1e-16.json'))
n = 0
def walk(x, y, p=''):
    global n
    if isinstance(x, dict):
        for k in x:
            if k != 'sec': walk(x[k], y.get(k), p + '/' + k)
    elif isinstance(x, list):
        for u, v in zip(x, y): walk(u, v, p)
    elif x != y: n += 1
walk(a, b)
UL = sys.argv[2]; IDX = int(sys.argv[3])
tail = [l for l in open('/home/nathan/Source/out-360s5/logs/' + UL) if l.startswith('perturbed calls')][IDX:IDX + 1]
open(D + f'frame_s2b_s{N}_differs.txt', 'w').write(f"seed {N}: {n} leaves of the box file differ from the record box; {tail[-1].strip() if tail else 'no perturbed-calls line'}\n")
print(open(D + f'frame_s2b_s{N}_differs.txt').read())
