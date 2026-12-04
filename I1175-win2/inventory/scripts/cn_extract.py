import ast, json, re, sys
src = open('D:/choptuik-i1175/check_numbers.py', encoding='utf-8').read()
tree = ast.parse(src)
checks = []
for node in tree.body:
    if isinstance(node, ast.FunctionDef) and any(isinstance(d, ast.Name) and d.id == 'check' for d in node.decorator_list):
        doc = ast.get_docstring(node) or ''
        strs = []
        for n in ast.walk(node):
            if isinstance(n, ast.Constant) and isinstance(n.value, str):
                v = n.value
                if re.search(r'\.(json|jsonl|log|csv|npz|txt|py|md|tex|tsv|out)\b', v) or ('/' in v and len(v) < 120 and not ' ' in v.strip()):
                    strs.append(v)
            if isinstance(n, ast.JoinedStr):
                s = ''.join(p.value if isinstance(p, ast.Constant) else '{}' for p in n.values)
                if re.search(r'\.(json|jsonl|log|csv|npz|txt|py|md|tex|tsv|out)\b', s):
                    strs.append(s)
        checks.append(dict(name=node.name, line=node.lineno, end=node.end_lineno, doc=doc, files=sorted(set(strs))))
json.dump(checks, open('C:/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/cn_checks.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(checks), 'checks')
