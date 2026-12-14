"""Step-by-step derivative tracer: names the rule used at each node."""
import sympy as sp


def trace(expr, x, level=0):
    pad = "  " * level
    d = f"d/d{x}[{expr}]"
    out = []
    if not expr.has(x):
        return [f"{pad}{d} = 0   (constant rule)"]
    if expr == x:
        return [f"{pad}{d} = 1"]
    if expr.is_Add:
        out.append(f"{pad}{d}  -> sum rule: differentiate term by term")
        for term in expr.args:
            out += trace(term, x, level + 1)
        return out
    if expr.is_Mul:
        const, rest = expr.as_independent(x)
        if const != 1:
            out.append(f"{pad}{d}  -> constant multiple rule: pull out {const}")
            return out + trace(rest, x, level + 1)
        a, b = expr.args[0], sp.Mul(*expr.args[1:])
        out.append(f"{pad}{d}  -> product rule: (a)'b + a(b')  with a={a}, b={b}")
        return out + trace(a, x, level + 1) + trace(b, x, level + 1)
    if expr.is_Pow:
        base, exp = expr.args
        if base == x and not exp.has(x):
            return [f"{pad}{d} = {sp.diff(expr, x)}   (power rule: n*x^(n-1))"]
        if not exp.has(x):
            out.append(f"{pad}{d}  -> chain + power rule: n*u^(n-1)*u'  with u={base}")
            return out + trace(base, x, level + 1)
        if not base.has(x):
            out.append(f"{pad}{d}  -> exponential rule: a^u*ln(a)*u'  with u={exp}")
            return out + trace(exp, x, level + 1)
        return [f"{pad}{d} = {sp.diff(expr, x)}   (logarithmic differentiation)"]
    if isinstance(expr, sp.Function) and len(expr.args) == 1:
        u = expr.args[0]
        t = sp.Dummy("u")
        outer = sp.diff(expr.func(t), t).subs(t, u)
        if u == x:
            return [f"{pad}{d} = {outer}   (known derivative)"]
        out.append(f"{pad}{d}  -> chain rule: f'(u)*u' = {outer} * u'  with u={u}")
        return out + trace(u, x, level + 1)
    return [f"{pad}{d} = {sp.diff(expr, x)}"]
