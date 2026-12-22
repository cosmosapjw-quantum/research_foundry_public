"""Exact SI dimension arithmetic; no inference of units or physical validity."""
from fractions import Fraction

def dimension(values):
    """SI exponent order: kg, m, s, A, K, mol, cd."""
    if len(values) != 7:
        raise ValueError("dimension vector must have seven entries")
    if any(type(x) not in (int,str,Fraction) for x in values):
        raise ValueError("use exact rational exponents, not floats")
    return tuple(Fraction(x) for x in values)

DIMENSIONLESS = dimension([0]*7)
TIME = dimension([0,0,1,0,0,0,0])
RATE = dimension([0,0,-1,0,0,0,0])

def multiply(a,b):
    return tuple(x+y for x,y in zip(dimension(a),dimension(b)))

def divide(a,b):
    return tuple(x-y for x,y in zip(dimension(a),dimension(b)))

def power(a,p):
    if type(p) not in (str,int,Fraction):
        raise ValueError("power must be exact rational")
    return tuple(x*Fraction(p) for x in dimension(a))

def add(a,b):
    a,b=dimension(a),dimension(b)
    if a!=b:
        raise ValueError("incommensurate additive terms")
    return a

def matches(a,b):
    return dimension(a)==dimension(b)
