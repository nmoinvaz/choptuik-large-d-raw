#!/usr/bin/env python3
"""Join every signal with the overrides into branches.csv and final.json."""
import json, csv, re, collections, subprocess
W = '/home/sprite/out1071/work/'
exec(open('/home/sprite/out1071/scripts/overrides.py').read())
A = json.load(open(W + 'analysis2_all.json')); C = json.load(open(W + 'classes.json')); S2 = json.load(open(W + 'signals2.json'))
SM = json.load(open(W + 'subjmatch.json')); M = json.load(open(W + 'mergetree.json')); BI = json.load(open(W + 'branch_issues.json'))
I = json.load(open(W + 'issues.json')); Q = json.load(open(W + 'quoted.json')); ID = json.load(open(W + 'idcheck.json'))
AUTO = json.load(open(W + 'auto_in.json'))
CH = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(W + 'cherry.tsv')}
PS = json.load(open(W + 'plus_sets.json'))

def short(b): return b.replace('origin/', '', 1)

rows = []
for b in sorted(A):
    r = A[b]; c = C[b]; s = S2[b]; sm = SM[b]
    nums = sorted(int(k) for k in BI[b]['nums'])
    bn = BI[b]['branchnum']
    iss = [f"#{n}" for n in nums]
    st = [f"#{n}:{I[str(n)]['state']}" if str(n) in I else f"#{n}:not-in-API-list" for n in nums]
    if bn and bn not in nums:
        iss.append(f"(name:#{bn})"); st.append(f"#{bn}:{I[str(bn)]['state']}" if str(bn) in I else f"#{bn}:not-in-API-list")
    o = O.get(b)
    if o:
        cls, note, by, cmd, grp = o['cls'], o['note'], o['by'], o['cmd'], o['group']
    else:
        cls = 'IN'; by = []; grp = None
        why = AUTO[b]
        if why.startswith('suggest-IN'):
            note = "every file the + commits touch is byte-identical to main's or has all its added lines in main"
        elif why.startswith('every'):
            pairs = [f"{x['hash'][:8]}->{x['main'][:8]}" for x in sm['rows'] if x['main']][:4]
            note = "rebased with edits (every + commit has a same-subject commit in main): " + ", ".join(pairs)
            by = sorted({x['main'][:8] for x in sm['rows'] if x['main']})[:4]
        else:
            note = f"content in main: code and docs {s['cd_cov']:.2f} covered, {s['ids']*100:.0f}% of new identifiers in main"
        fl = [p for p, v in r['files'].items() if v['kind'] in ('text', 'identical')][:3]
        cmd = f"git diff --stat origin/main {b} -- {' '.join(fl)}"
    # missing files: classifier MISSING (<0.35 of new shingles in main) or absent at main
    miss = []
    if cls in ('MISSING', 'PART'):
        for p, x in sorted(c['files'].items(), key=lambda kv: -(kv[1]['n_sh'] or 0)):
            v = r['files'][p]
            if x['cls'] == 'MISSING' or (x['cls'] in ('PART', 'BIN') and not v.get('main_has_path', True)):
                miss.append(p)
    if cls == 'MISSING' and grp:
        cand = [(x['n_sh'] or 0, p) for p, x in c['files'].items()
                if x['cls'] == 'MISSING' and not r['files'][p].get('main_has_path', True) and r['files'][p]['kind'] == 'text']
        if cand:
            cmd = f"git cat-file -e origin/main:{max(cand)[1]}"
    ver = ''
    mm = re.match(r'git cat-file -e origin/main:(\S+)', cmd or '')
    if mm and cls in ('MISSING', 'PART'):
        pth = mm.group(1)
        a_ = subprocess.run(['git', '-C', '/home/sprite/w1071', 'cat-file', '-e', 'origin/main:' + pth], capture_output=True).returncode == 0
        b_ = subprocess.run(['git', '-C', '/home/sprite/w1071', 'cat-file', '-e', b + ':' + pth], capture_output=True).returncode == 0
        ver = 'absent in main, present on branch' if (not a_ and b_) else f'FAILED main_has={a_} branch_has={b_}'
        assert not a_ and b_, (b, pth, ver)
    PARTFILES = {
        'origin/wip/bench-local': [('hp/data/bench_variants/bench_local_runner.log', 'absent')],
        'origin/wip/i1098-nk-floor': [('hp/form_s_nk.py', 'absent'), ('hp/form_s_nk_test.py', 'absent'), ('hp/form_s_nk_floor_test.py', 'absent')],
        'origin/wip/i1117-jvp-s': [('hp/jvp_s_check.py', 'absent')],
        'origin/wip/i1117-nk': [('hp/form_s_nk.py', 'absent'), ('hp/form_s_nk_test.py', 'absent'), ('notes/FORM_S_NK.md', 'absent')],
        'origin/wip/i1117-nk-fastmul7': [('hp/form_s_nk.py', 'absent'), ('hp/form_s_nk_test.py', 'absent')],
        'origin/wip/i1119-relax': [('notes/RELAXED_RANGE.md', 'absent')],
        'origin/wip/i1176-pilot': [('hp/qd_window.py', 'edited')],
        'origin/wip/large-d-form-s': [('hp/ks_gate.py', 'edited'), ('hp/horizon_mp_check.py', 'edited')],
        'origin/wip/tau-map': [('hp/tau_map_solve.py', 'absent'), ('hp/tau_map_leg_check.py', 'absent'), ('notes/LOW_D_SPEEDUP.md', 'edited')],
        'origin/wip/i1117-jvp-s ': [],
    }
    if b in PARTFILES:
        miss = []
        for pth, kind in PARTFILES[b]:
            ca = subprocess.run(['git', '-C', '/home/sprite/w1071', 'cat-file', '-e', 'origin/main:' + pth], capture_output=True).returncode == 0
            cb = subprocess.run(['git', '-C', '/home/sprite/w1071', 'cat-file', '-e', b + ':' + pth], capture_output=True).returncode == 0
            assert cb and (ca if kind == 'edited' else not ca), (b, pth, kind, ca, cb)
            miss.append(pth + (' (edited in main, branch adds more)' if kind == 'edited' else ''))
    miss = [p for p in miss if not p.endswith(('Cargo.lock', 'Cargo.toml'))]
    out = ''
    if cmd and cmd.startswith('git diff --stat'):
        args = cmd.split()[2:]
        args = ['5f6039a5' if t == 'origin/main' else t for t in args]
        rr = subprocess.run(['git', '-C', '/home/sprite/w1071', 'diff', '--stat'] + args, capture_output=True, text=True)
        out = (rr.stdout.strip().splitlines() or ['(no difference)'])[-1].strip()
    q = Q[b]; m = M[b]
    rows.append(dict(branch=short(b), last_date=CH[b][3][:10], issues=" ".join(iss), issue_state=" ".join(st), n_commits=r['n_plus'],
                     n_ahead=r['ahead'], **{'class': cls}, missing_files=miss, conflicts=m['n_conflicts'], note=note, by=by, cmd=cmd, group=grp,
                     numbers_in_main=f"{q['n_in_main']}/{q['n_tokens']}", cited_in_main=m['n_cites'], cites=m['cited_by'],
                     conflicted=m['conflicted'], merge_tree_rc=m['rc'], lacking_ex=q['lacking_ex'][:3], mb_behind=r['mb_behind'],
                     cd_cov=s['cd_cov'], ids=s['ids'], subj=f"{sm['n_match']}/{sm['n']}", suggest=c['suggest'], verified=ver, cmd_out=out))
json.dump(rows, open(W + 'final.json', 'w'), indent=1)
with open('/home/sprite/out1071/branches.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['branch', 'last_date', 'issues', 'issue_state', 'n_commits', 'class', 'missing_files', 'conflicts', 'note',
                'n_ahead', 'merge_base_behind', 'numbers_in_main', 'cited_in_main', 'decided_by_main_commits', 'decided_by_command', 'command_output_at_snapshot', 'command_check', 'stack', 'auto_suggestion'])
    for x in rows:
        mf = x['missing_files']
        mfs = ";".join(mf[:8]) + (f";+{len(mf)-8} more" if len(mf) > 8 else "")
        w.writerow([x['branch'], x['last_date'], x['issues'], x['issue_state'], x['n_commits'], x['class'], mfs,
                    x['conflicts'], x['note'], x['n_ahead'], x['mb_behind'],
                    x['numbers_in_main'], x['cited_in_main'], " ".join(x['by']), x['cmd'], x['cmd_out'], x['verified'], x['group'] or '', x['suggest']])
cnt = collections.Counter(x['class'] for x in rows)
print(cnt, sum(cnt.values()))
