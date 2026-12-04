"""Symbolic check of the algebraic identities in Section 4 (proof of Theorem 1.2). Needs SymPy.
Names here and in the paper: v is gamma, A0 is c_0, M is c_1; B, b, R, u, h, p, z, x are as in the paper."""
import sympy as sp
th, z, s = sp.symbols("theta z s", positive=True)
h = th / (1 + th); p = 1 - h; u = p + h * z
B = (1 - z) * u; v = (1 - z) * (p + 2 * h * z); b = B - v * s
R = b ** 2 + (2 * u - 1) * s * b - B * (1 - s) + v * h * (1 - s ** 2)
A0 = B ** 2 - B + v * h; M = A0 + th * B * (u - v); x = 1 / h - 3
checks = {
    "B = u(1-u)/h": sp.simplify(B - u * (1 - u) / h),
    "R(theta) = b(theta)(b(theta)+2u theta-1)": sp.simplify(R.subs(s, th) - b.subs(s, th) * (b.subs(s, th) + 2 * u * th - 1)),
    "1-2u theta-b(theta) = (1-2theta)zu": sp.simplify(1 - 2 * u * th - b.subs(s, th) - (1 - 2 * th) * z * u),
    "u-v = z(1-2h+2hz)": sp.simplify(u - v - z * (1 - 2 * h + 2 * h * z)),
    "-pM/(z(1-z)) = (x^3+...)/(3+x)^3": sp.simplify(-p * M / (z * (1 - z)) - (x ** 3 + (2 * z + 4) * x ** 2 + (z ** 2 + 4 * z + 4) * x + z) / (3 + x) ** 3),
    "Bernstein: R(0) = A0": sp.simplify(R.subs(s, 0) - A0),
    "Bernstein middle coefficient": sp.simplify((R.subs(s, 0) + th / 2 * sp.diff(R, s).subs(s, 0)) - M),
}
# int_0^1 r(w) dw = sum_{m>=1} theta^m (theta^{m-1} - theta^m) = theta/(1+theta), checked at exact rational theta
m = sp.Symbol("m", integer=True, positive=True)
for q in (sp.Rational(1, 3), sp.Rational(2, 5), sp.Rational(1, 2), sp.Rational(5, 8)):
    total = sp.summation(q ** m * (q ** (m - 1) - q ** m), (m, 1, sp.oo))
    checks[f"int_0^1 r = theta/(1+theta) at theta = {q}"] = sp.simplify(total - q / (1 + q))
for k, val in checks.items():
    print(("OK  " if val == 0 else "FAIL") , k)
