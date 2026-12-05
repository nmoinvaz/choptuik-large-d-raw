# exec'd by generate_report.py: the table of branches #1071 names, in the issue's own vocabulary.
import re as _re


def _row(x):
    c = x['class']
    if c == 'IN':
        if x['by']:
            return "already in main (" + ", ".join(x['by'][:3]) + ")"
        fl = A['origin/' + x['branch']]['files']
        ident = [p for p, v in fl.items() if v['kind'] == 'identical']
        first = ''
        if ident:
            out = git('log', '--reverse', '--diff-filter=A', '--format=%h', 'origin/main', '--', ident[0]).splitlines()
            first = f"; `{ident[0]}` first added to main by {out[0]}" if out else ''
        if len(ident) == len(fl):
            return "already in main (files identical" + first + ")"
        return f"already in main with edits ({len(ident)} of {len(fl)} files identical{first})"
    if c == 'STALE':
        return "superseded by " + ", ".join(x['by'][:2])
    if c == 'SCRATCH':
        return "scratch (" + (", ".join(x['by'][:1]) + "; " if x['by'] else "") + "no result)"
    return "left: " + esc(x['note'])[:170]


_named = ['wip/od-broyden', 'wip/inexact-newton', 'wip/plan-auto', 'wip/i668', 'wip/exact-recip-1043-4204c9f9', 'wip/lowd-sonic',
          'wip/ell1-highD', 'wip/excited-zeros-m3', 'wip/excited-zeros', 'wip/argcount-m3-bounds', 'wip/ks-chain-keep-plan', 'wip/sa-926',
          'wip/sa-922', 'wip/sa-927', 'wip/dup-eval', 'wip/anm-reseed-step', 'wip/m752-854', 'feat/i523-hp-on-multishoot']
_pat = [r'^wip/xf-', r'^wip/i[78]\d\d', r'^wip/series-', r'^wip/i[56]\d\d']
_rows = [x for x in F if x['branch'] in _named or any(_re.match(p, x['branch']) for p in _pat)]
w("### Acceptance table for #1071 (the branches the issue names, one row each; a draft for the issue)\n")
w("The issue's body names these branches or patterns (`wip/xf-*`, `wip/i7xx`/`i8xx`, `wip/series-*`, `wip/i5xx`/`i6xx-subagent`). "
  "The last column uses the issue's words: already in main (commit), superseded (by what), left (why); nothing is merged by me. "
  "Branches the issue names whose patches are all in main already (no `+`) do not appear.\n")
w("| branch | class | #1071's vocabulary |")
w("|---|---|---|")
for _x in sorted(_rows, key=lambda x: x['branch']):
    w(f"| `{_x['branch']}` | {_x['class']} | {_row(_x)} |")
w("")
