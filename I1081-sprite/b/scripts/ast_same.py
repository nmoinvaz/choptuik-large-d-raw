"""Compare two python sources by AST with docstrings blanked: prints SAME or DIFFERENT. usage: ast_same.py OLD NEW"""
import ast, sys
def norm(path):
    t = ast.parse(open(path, encoding="utf-8").read())
    for n in ast.walk(t):
        if isinstance(n, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and n.body \
           and isinstance(n.body[0], ast.Expr) and isinstance(getattr(n.body[0], "value", None), ast.Constant) \
           and isinstance(n.body[0].value.value, str):
            n.body[0].value.value = ""
    return ast.dump(t)
a, b = norm(sys.argv[1]), norm(sys.argv[2])
print("SAME" if a == b else "DIFFERENT")
sys.exit(0 if a == b else 1)
