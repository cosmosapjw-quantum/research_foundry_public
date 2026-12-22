"""Reference convergence checks for known solutions (MIT adaptation).

This checks a finite refinement sequence; it does not prove asymptotic
convergence. The caller must choose a regime outside roundoff domination.
"""
import math
from collections.abc import Sequence

def _real(x):
    if isinstance(x, bool) or not isinstance(x, (float, int)) or not math.isfinite(x):
        raise ValueError("expected finite real scalar")
    return float(x)

def estimate_order(mesh, errors):
    """Log-error versus log-mesh slope; distinct positive meshes required."""
    if len(mesh) != len(errors) or len(mesh) < 3:
        raise ValueError("at least three paired samples required")
    hs, es = list(map(_real, mesh)), list(map(_real, errors))
    if any(h <= 0 for h in hs) or any(e <= 0 for e in es) or len(set(hs)) != len(hs):
        raise ValueError("positive errors and distinct positive meshes required")
    x, y = list(map(math.log, hs)), list(map(math.log, es))
    mx, my = math.fsum(x)/len(x), math.fsum(y)/len(y)
    den = math.fsum((v-mx)**2 for v in x)
    if not den:
        raise ValueError("indistinguishable log-mesh spacing")
    return math.fsum((a-mx)*(b-my) for a,b in zip(x,y))/den

def max_error(actual, exact):
    """Flat vector or scalar max norm; mismatched shapes are errors."""
    aseq = isinstance(actual, (list, tuple))
    bseq = isinstance(exact, (list, tuple))
    if aseq != bseq:
        raise ValueError("shape mismatch")
    if not aseq:
        return abs(_real(actual)-_real(exact))
    if len(actual) != len(exact) or not actual:
        raise ValueError("empty or mismatched vector")
    return max(abs(_real(a)-_real(b)) for a,b in zip(actual,exact))

def convergence_report(solver, exact, mesh, expected_order, tolerance=0.4):
    p, tol = _real(expected_order), _real(tolerance)
    if p <= 0 or tol < 0:
        raise ValueError("invalid expected order or tolerance")
    hs = list(map(_real, mesh))
    if len(hs) < 3 or len(set(hs)) != len(hs) or any(h <= 0 for h in hs):
        raise ValueError("invalid mesh")
    pairs = sorted(((h,max_error(solver(h),exact)) for h in hs), reverse=True)
    hs, errors = map(list, zip(*pairs))
    slope = estimate_order(hs,errors)
    local = [(math.log(errors[i])-math.log(errors[i+1]))/(math.log(hs[i])-math.log(hs[i+1])) for i in range(len(hs)-1)]
    return {"passed":abs(slope-p)<=tol and all(abs(v-p)<=tol for v in local),
            "slope":slope,"local_orders":local,"mesh":hs,"errors":errors,
            "expected_order":p,"tolerance":tol}

def decay(step, method="rk4"):
    """y'=-y, y(0)=1 at t=1; only meshes which reach t=1 exactly (up to rounding)."""
    h = _real(step)
    if h <= 0:
        raise ValueError("step must be positive")
    n = round(1/h)
    if n < 1 or n > 100_000 or not math.isclose(n*h,1.0,rel_tol=1e-13,abs_tol=1e-13):
        raise ValueError("step must divide the interval; bounded demo only")
    if method not in ("euler","rk4"):
        raise ValueError("unknown method")
    y=1.0
    for _ in range(n):
        k1=-y
        if method=="euler":
            y+=h*k1
        else:
            k2=-(y+h*k1/2)
            k3=-(y+h*k2/2)
            k4=-(y+h*k3)
            y+=h*(k1+2*k2+2*k3+k4)/6
    return y
