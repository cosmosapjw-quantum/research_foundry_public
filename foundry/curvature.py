#!/usr/bin/env python3
"""Component curvature calculator for trusted, in-process SymPy matrices.

Convention: signature (-,+,+,+) where Lorentzian; R^a_bcd =
partial_c Gamma^a_db - partial_d Gamma^a_cb +
Gamma^a_ce Gamma^e_db - Gamma^a_de Gamma^e_cb.
Ricci R_bd = R^a_bad; scalar R = g^(bd) R_bd.
Coordinate charts must be nondegenerate on the stated domain. Units are
chosen consistently (c=1 for the included examples). Symbolic agreement
is limited to these assumptions; this is not a general proof system.

Adapted from the author's MIT-licensed scientific verification module.
"""
from __future__ import annotations

import sympy as sp


def inverse_metric(g: sp.Matrix) -> sp.Matrix:
    return g.inv()


def christoffel(g: sp.Matrix, coords: list[sp.Symbol]) -> list:
    """Γ[a][b][c] = Γ^a_{bc}."""
    n = len(coords)
    if not 1 <= n <= 4 or g.shape != (n, n) or len(set(coords)) != n:
        raise ValueError("bounded metric and distinct coordinates required")
    if any(not isinstance(c, sp.Symbol) for c in coords):
        raise ValueError("coordinates must be symbols")
    if any(sp.simplify(g[i,j]-g[j,i]) != 0 for i in range(n) for j in range(n)):
        raise ValueError("metric must be symmetric")
    ginv = inverse_metric(g)
    dg = [[[sp.diff(g[i, j], coords[k]) for k in range(n)] for j in range(n)] for i in range(n)]
    Gamma = [[[sp.S.Zero] * n for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            for c in range(b, n):  # symmetric in (b, c)
                expr = sp.S.Zero
                for d in range(n):
                    expr += ginv[a, d] * (dg[d][c][b] + dg[b][d][c] - dg[b][c][d])
                expr = sp.cancel(sp.together(expr / 2))
                Gamma[a][b][c] = expr
                Gamma[a][c][b] = expr
    return Gamma


def riemann(g: sp.Matrix, coords: list[sp.Symbol]) -> list:
    """R[a][b][c][d] = R^a_{bcd} (full tensor; use ricci_tensor for speed)."""
    n = len(coords)
    Gamma = christoffel(g, coords)
    R = [[[[sp.S.Zero] * n for _ in range(n)] for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            for c in range(n):
                for d in range(n):
                    expr = sp.diff(Gamma[a][d][b], coords[c]) - sp.diff(Gamma[a][c][b], coords[d])
                    for e in range(n):
                        expr += Gamma[a][c][e] * Gamma[e][d][b] - Gamma[a][d][e] * Gamma[e][c][b]
                    R[a][b][c][d] = sp.cancel(sp.together(expr))
    return R


def ricci_tensor(g: sp.Matrix, coords: list[sp.Symbol],
                 Gamma: list | None = None) -> sp.Matrix:
    """R_{bd} = R^a_{bad}, computed directly from Christoffels:
    R_{bd} = ∂_a Γ^a_{db} - ∂_d Γ^a_{ab} + Γ^a_{ae} Γ^e_{db} - Γ^a_{de} Γ^e_{ab}
    """
    n = len(coords)
    if Gamma is None:
        Gamma = christoffel(g, coords)
    Ric = sp.zeros(n, n)
    for b in range(n):
        for d in range(b, n):  # Ricci symmetric for Levi-Civita
            expr = sp.S.Zero
            for a in range(n):
                expr += sp.diff(Gamma[a][d][b], coords[a]) - sp.diff(Gamma[a][a][b], coords[d])
                for e in range(n):
                    expr += Gamma[a][a][e] * Gamma[e][d][b] - Gamma[a][d][e] * Gamma[e][a][b]
            expr = sp.simplify(sp.cancel(sp.together(expr)))
            Ric[b, d] = expr
            Ric[d, b] = expr
    return Ric


def ricci_scalar(g: sp.Matrix, coords: list[sp.Symbol],
                 Ric: sp.Matrix | None = None) -> sp.Expr:
    n = len(coords)
    if Ric is None:
        Ric = ricci_tensor(g, coords)
    ginv = inverse_metric(g)
    R = sp.S.Zero
    for b in range(n):
        for d in range(n):
            R += ginv[b, d] * Ric[b, d]
    return sp.simplify(sp.cancel(sp.together(R)))


def is_zero_matrix(M: sp.Matrix) -> bool:
    return all(sp.simplify(M[i, j]) == 0 for i in range(M.rows) for j in range(M.cols))

