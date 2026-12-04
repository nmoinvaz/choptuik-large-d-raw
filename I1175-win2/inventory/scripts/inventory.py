# inventory.py: the automatic part of #1175 step 1. For each check of check_numbers.py: the data files it reads, the scripts that its
# docstring names, the scripts that mention a data file's name, and a census of the float64 routines each script uses.
import ast, csv, json, os, re, sys

ROOT = 'D:/choptuik-i1175'
S = 'C:/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/'
files = [l.strip() for l in open(S + 'repo_files.txt', encoding='utf-8') if l.strip()]
fset = set(files)
by_base = {}
for f in files:
    by_base.setdefault(os.path.basename(f), []).append(f)
pys = [f for f in files if f.endswith('.py')]
_text = {}


def text(f):
    if f not in _text:
        try:
            _text[f] = open(os.path.join(ROOT, f), encoding='utf-8', errors='replace').read()
        except OSError:
            _text[f] = ''
    return _text[f]


src = open(ROOT + '/check_numbers.py', encoding='utf-8').read()
lines = src.splitlines()
tree = ast.parse(src)
checks = [n for n in tree.body if isinstance(n, ast.FunctionDef) and any(isinstance(d, ast.Name) and d.id == 'check' for d in n.decorator_list)]

EXT = r'(?:json|jsonl|csv|log|npz|txt|py|out)'
tok_re = re.compile(r'[A-Za-z0-9_./%{}*\-\\]+\.' + EXT + r'\b')


def resolve(tok):
    tok = tok.strip('`"\'.,;:()[]').replace('\\_', '_')
    if tok in fset:
        return [tok]
    if any(c in tok for c in '{}%*'):
        rx = re.compile('^' + re.sub(r'\\\{\\\}|\\%s|\\\*', '.*', re.escape(tok)).replace(r'\{', '{') + '$')
        base = os.path.basename(tok)
        brx = re.compile('^' + re.sub(r'\\\{[^}]*\\\}|\\%s|\\\*|\{[^}]*\}|%s|\*', '.*', re.escape(base).replace(r'\{', '{').replace(r'\}', '}')) + '$')
        return [f for f in files if brx.match(os.path.basename(f))][:6]
    b = os.path.basename(tok)
    hits = by_base.get(b, [])
    tail = [h for h in hits if h.endswith(tok)]
    return tail or hits[:4]


# float64 routine census (static): counts of each family in a script's text
FAM = [
    ('fft', r'\b(?:np|numpy|scipy)\.fft\.|\bfft\.(?:fft|ifft|rfft|irfft|fft2|fftn)\b|scipy\.fftpack'),
    ('eig', r'linalg\.eigh?\b|linalg\.eigvalsh?\b|\beigh?\('),
    ('svd', r'linalg\.svd\b|svdvals|pinv\b|matrix_rank'),
    ('inv_det', r'linalg\.(?:inv|det|slogdet)\b|la\.inv\b|\bsolve_triangular'),
    ('qr_chol', r'linalg\.(?:qr|cholesky)\b|cho_factor|cho_solve|scipy\.linalg\.qr'),
    ('solve_lu', r'linalg\.solve\b|lu_factor|lu_solve|scipy\.linalg\.solve|linalg\.lstsq|lstsq\('),
    ('polyfit', r'\bpolyfit\b|Polynomial\.fit|chebfit|polynomial\.(?:chebyshev|legendre)\.\w*fit'),
    ('poly_eval', r'chebval|polyval|polynomial\.\w+val|legval|\bpoly1d\b|chebvander|vander\('),
    ('ufunc_np', r'\bnp\.(?:exp|expm1|log|log1p|log10|log2|sin|cos|tan|arctan2?|arcsin|arccos|sinh|cosh|tanh|hypot|power|sqrt|cbrt|float_power)\b'),
    ('math', r'\bmath\.(?:exp|expm1|log|log1p|log10|log2|sin|cos|tan|atan2?|asin|acos|sinh|cosh|tanh|hypot|pow|sqrt|gamma|lgamma|erf|erfc|fsum|prod)\b'),
    ('special', r'scipy\.special|from scipy import special|\bspecial\.\w+\(|\bgammaln\b|\bairy\b|\bjv\(|\bkv\('),
    ('optimize', r'scipy\.optimize|curve_fit|least_squares|\bminimize\(|\bbrentq\b|\bfsolve\b|\broot_scalar\b|\bnewton\('),
    ('integrate', r'scipy\.integrate|solve_ivp|odeint|\bquad\(|\bsimps\b|\btrapz\b|\btrapezoid\b'),
    ('interp', r'scipy\.interpolate|\bnp\.interp\b|CubicSpline|interp1d|splrep|splev|BarycentricInterpolator'),
    ('blas', r'\bnp\.(?:dot|matmul|einsum|tensordot|vdot|inner|outer)\b|\s@\s'),
    ('reduce', r'\bnp\.(?:sum|cumsum|mean|std|var|prod|cumprod|trapz|average|median|percentile)\b'),
    ('flint_mp', r'import mpmath|from mpmath|flint|import sympy|multidouble|\bla\.\w+'),
]
FAMRX = [(n, re.compile(r)) for n, r in FAM]


def census(f):
    t = text(f)
    out = {}
    for n, rx in FAMRX:
        c = len(rx.findall(t))
        if c:
            out[n] = c
    return out


rows = []
for node in checks:
    body = '\n'.join(lines[node.lineno - 1:node.end_lineno])
    doc = re.sub(r'\s+', ' ', ast.get_docstring(node) or '')
    toks = []
    for t in tok_re.findall(body):
        toks.append(t)
    data, scripts = [], []
    for t in dict.fromkeys(toks):
        for r in resolve(t):
            if r.endswith('.py'):
                scripts.append(r)
            elif r not in data and not r.startswith(('notes/', 'paper/')):
                data.append(r)
    doc_scripts = [r for t in dict.fromkeys(tok_re.findall(doc)) for r in resolve(t) if r.endswith('.py')]
    # writers: scripts whose text mentions a data file's basename (not this file, not tests)
    writers = []
    for d in data[:8]:
        b = os.path.basename(d)
        stem = re.split(r'[{%*]', b)[0] if re.search(r'[{%*]', b) else b
        for p in pys:
            if p in ('check_numbers.py',) or p.startswith('tests/'):
                continue
            if stem and stem in text(p) and p not in writers:
                writers.append(p)
    rows.append(dict(name=node.name, line=node.lineno, items=0, doc=doc, data=data, doc_scripts=list(dict.fromkeys(doc_scripts)), writers=writers[:8]))
json.dump(rows, open(S + 'inv_auto.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
# census for every script that appears
allsc = sorted({s for r in rows for s in r['doc_scripts'] + r['writers']})
cen = {s: census(s) for s in allsc}
cen['check_numbers.py'] = census('check_numbers.py')
json.dump(cen, open(S + 'inv_census.json', 'w', encoding='utf-8'), indent=1)
print(len(rows), 'checks;', len(allsc), 'scripts in the census')
for r in rows:
    print(f"{r['name']:24s} data {len(r['data']):2d}  doc_scripts {r['doc_scripts'][:3]}  writers {r['writers'][:4]}")
