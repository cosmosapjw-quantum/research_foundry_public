"""Open analytic checks for synthetic scientific cases.

These are newly authored expressions, not private evaluation questions.
The one-sided PSD convention assumes real, uniformly sampled data and no
mean subtraction/windowing. DFT costs O(N^2), bounded teaching examples.
"""
import cmath
import math

def _real(v):
    if type(v) not in (int,float) or not math.isfinite(v):
        raise ValueError("finite real samples required")
    return float(v)

def polynomial_integral(coefficients,a,b):
    """Integral of sum c_k x^k over oriented [a,b]."""
    a,b=_real(a),_real(b)
    return math.fsum(_real(c)*(b**(k+1)-a**(k+1))/(k+1) for k,c in enumerate(coefficients))

def periodogram(x, fs):
    x=list(map(_real,x));fs=_real(fs);n=len(x)
    if not 1<=n<=512 or fs<=0:
        raise ValueError("bounded nonempty signal and positive sampling rate required")
    out=[]
    for k in range(n//2+1):
        z=sum(v*cmath.exp(-2j*math.pi*k*j/n) for j,v in enumerate(x))
        weight=1 if k==0 or (n%2==0 and k==n//2) else 2
        out.append(weight*abs(z)**2/(n*fs))
    return out

def parseval_check(x,fs,psd,rtol=1e-10,atol=1e-12):
    x=list(map(_real,x));fs=_real(fs);psd=list(map(_real,psd))
    if not x or fs<=0 or len(psd)!=len(x)//2+1 or any(v<0 for v in psd):
        raise ValueError("invalid spectrum shape or sample rate")
    if _real(rtol)<0 or _real(atol)<0:
        raise ValueError("negative tolerance")
    time=math.fsum(v*v for v in x)/len(x)
    spectral=math.fsum(psd)*fs/len(x)
    return {"passed":math.isclose(time,spectral,rel_tol=rtol,abs_tol=atol),
            "time_mean_square":time,"integrated_psd":spectral}
