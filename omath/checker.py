"""Answer checking with SymPy: symbolic equivalence, numbers, matrices, sets."""
import sympy as sp
from sympy.parsing.sympy_parser import (
    convert_xor,
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)

_TRANSFORMS = standard_transformations + (implicit_multiplication_application, convert_xor)
_LOCALS = {"e": sp.E}


def parse(text):
    """Parse user input into a SymPy object. Lists become Matrix."""
    value = parse_expr(text.strip(), local_dict=_LOCALS, transformations=_TRANSFORMS)
    if isinstance(value, (list, tuple)):
        return sp.Matrix(value)
    return value


def _equal(a, b):
    if isinstance(a, sp.MatrixBase) or isinstance(b, sp.MatrixBase):
        if not (isinstance(a, sp.MatrixBase) and isinstance(b, sp.MatrixBase)):
            return False
        if a.shape != b.shape:
            return False
        return all(sp.simplify(x - y) == 0 for x, y in zip(a, b))
    return sp.simplify(a - b) == 0


def check(kind, user_text, expected_text, tol=1e-6):
    """Return (ok, message). kind: expr | number | set."""
    try:
        if kind == "set":
            got = {sp.nsimplify(parse(t)) for t in user_text.split(",") if t.strip()}
            want = {sp.nsimplify(parse(t)) for t in expected_text.split(",") if t.strip()}
            return got == want, "Give all solutions separated by commas."
        got, want = parse(user_text), parse(expected_text)
        if kind == "number":
            return abs(float(got) - float(want)) <= tol, "Numeric answer expected."
        return _equal(got, want), "Not equivalent to the expected expression."
    except Exception as exc:  # noqa: BLE001 - show friendly message for any parse error
        return False, f"Could not understand your input ({exc.__class__.__name__}). Example: 3*x^2 + 1, [1,2,3], [[1,2],[3,4]]"
