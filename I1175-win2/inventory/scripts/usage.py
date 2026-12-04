import ast, json, os, re, sys
ROOT = 'D:/choptuik-i1175'
S = 'C:/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/'
rows = json.load(open(S + 'inv_auto.json', encoding='utf-8'))
add = json.load(open(S + 'inv_addcommit.json', encoding='utf-8'))
sc = sorted({s for r in rows for s in r['doc_scripts']} | {m for v in add.values() for m in v['mentions'] if m != 'check_numbers.py'} |
            {'solver/proof/b8m_lcj.py', 'hp/export_dd.py', 'hp/gamma_dd.py', 'hp/gamma_batch.py', 'hp/plot_ladder_fit.py', 'solver/inner_amp/amp_flint_par.py'})
out = {}
for s in sc:
    p = os.path.join(ROOT, s)
    if not os.path.exists(p):
        continue
    try:
        doc = ast.get_docstring(ast.parse(open(p, encoding='utf-8', errors='replace').read())) or ''
    except SyntaxError:
        doc = ''
    lines = [l.strip() for l in doc.splitlines() if l.strip()]
    use = [l for l in lines if re.search(r'python3?\s+\S*' + re.escape(os.path.basename(s)), l) or re.match(r'(\./)?' + re.escape(os.path.basename(s)), l)]
    out[s] = dict(first=(lines[0][:170] if lines else ''), usage=use[:2])
    print(f"{s}\n    {out[s]['first']}\n    USAGE: {[u[:150] for u in use[:2]]}")
json.dump(out, open(S + 'inv_usage.json', 'w', encoding='utf-8'), indent=1)
