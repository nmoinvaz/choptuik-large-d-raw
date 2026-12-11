import re, glob, os, sys
sys.argv=['x']; sys.path.insert(0,'CHECKOUT/solver/proof')
import implosion_r_enclose as m
L='SPRITE_OUT/mut/logs_author/'
def last(t,pat):
    r=re.findall(pat,t,re.M); return r[-1] if r else ''
print("| mutation | selftest --quick | enclose --mutate (baseline centre, --rounds 2) | what fired in enclose | interval = baseline? |")
print("|---|---|---|---|---|")
base_lo='1.079404393314556919795892437350991368812732928625477463267261'
for n in m.MUTATIONS:
    st=open(L+n+'_selftest.log').read(); en=open(L+n+'_enclose.log').read()
    sx=last(st,r'^exit (\d+)'); ex=last(en,r'^exit (\d+)')
    fails=re.findall(r"^\s+(S\d+\w*)[^:]*: FAIL", st, re.M)
    why=last(en,r'^(?:\[\s*\d+ s\] )?FAIL: (.*)$')
    if not why and 'Traceback' in en: why='CRASH '+last(en,r'^(\w*Error.*)$')
    iv=re.search(r"RESULT: r in \[(\S+), (\S+)\]\s+width (\S+)",en)
    same = ('same lo' if iv and iv.group(1)==base_lo else ('other interval w '+iv.group(3))) if iv else '-'
    print(f"| {n} | exit {sx}{' ('+','.join(fails)+')' if fails else ''} | exit {ex} | {why[:100]} | {same} |")
