import sys, textwrap
p = sys.argv[1]; start = sys.argv[2]
lines = open(p, encoding='utf-8').read().split('\n')
i0 = next(i for i, l in enumerate(lines) if l.startswith(start))
out = lines[:i0]
para = []
def flush():
    global para
    if not para: return
    if any(len(l) > 120 for l in para) and not para[0].startswith('|') and not para[0].startswith('```'):
        first = para[0]
        ind = '  ' if first.startswith('- ') else ''
        txt = ' '.join(l.strip() for l in para)
        out.extend(textwrap.wrap(txt, width=118, subsequent_indent=ind, break_long_words=False, break_on_hyphens=False))
    else:
        out.extend(para)
    para = []
for l in lines[i0:]:
    if l.strip() == '' or l.startswith('|') or l.startswith('#') or l.startswith('```'):
        flush(); out.append(l)
    else:
        para.append(l)
flush()
open(p, 'w', encoding='utf-8').write('\n'.join(out))
