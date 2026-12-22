import re
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application

TRANSFORMS = standard_transformations + (implicit_multiplication_application,)
ALLOWED_NAMES = {
    "sqrt": sp.sqrt, "sin": sp.sin, "cos": sp.cos, "tan": sp.tan,
    "log": sp.log, "ln": sp.log, "exp": sp.exp, "pi": sp.pi,
    "E": sp.E, "abs": sp.Abs
}

class MathProblemError(ValueError):
    pass

def solve_math(problem: str) -> tuple[str, list[str], bool]:
    raw = problem.strip().lower().replace("×", "*").replace("÷", "/").replace("^", "**")
    raw = re.sub(r"^(calculate|solve|evaluate|what is)\s+", "", raw)
    raw = raw.rstrip("?.! ")
    if not raw or len(raw) > 300:
        raise MathProblemError("Please provide a mathematical expression (maximum 300 characters).")
    if not re.fullmatch(r"[0-9a-zA-Z_+*/().,%\-\s=**]+", raw):
        raise MathProblemError("Unsupported characters in expression.")
    if "=" in raw:
        left, right = raw.split("=", 1)
        lhs = parse_expr(left, local_dict=ALLOWED_NAMES, transformations=TRANSFORMS, evaluate=True)
        rhs = parse_expr(right, local_dict=ALLOWED_NAMES, transformations=TRANSFORMS, evaluate=True)
        symbols = sorted(lhs.free_symbols | rhs.free_symbols, key=lambda x: x.name)
        if not symbols:
            ok = sp.simplify(lhs-rhs) == 0
            return (f"{lhs} = {rhs}\nEquality is {'true' if ok else 'false'}.", ["Parsed both sides of the equality.", "Simplified the difference between the two sides."], bool(ok))
        result = sp.solve(sp.Eq(lhs, rhs), symbols[0])
        return (f"Solution: {', '.join(map(str, result)) if result else 'No solution found.'}", ["Converted the input into a symbolic equation.", f"Solved for {symbols[0]} using SymPy."], True)
    expr = parse_expr(raw, local_dict=ALLOWED_NAMES, transformations=TRANSFORMS, evaluate=True)
    result = sp.simplify(expr)
    numeric = sp.N(result)
    return (f"{result}\nApproximate value: {numeric}", ["Parsed the expression.", "Simplified it symbolically.", "Evaluated its numerical value."], True)
