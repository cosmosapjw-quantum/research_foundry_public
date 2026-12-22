import unittest
import sympy as sp
from foundry.curvature import ricci_scalar,ricci_tensor,riemann

class CurvatureChecks(unittest.TestCase):
    def test_flat(self):
        x=sp.symbols("t x y z",real=True)
        self.assertEqual(ricci_scalar(sp.diag(-1,1,1,1),x),0)
    def test_desitter(self):
        t,x,y,z=sp.symbols("t x y z",real=True);H=sp.Symbol("H",positive=True)
        a=sp.exp(H*t)
        self.assertEqual(sp.simplify(ricci_scalar(sp.diag(-1,a*a,a*a,a*a),(t,x,y,z))-12*H**2),0)
    def test_power_law(self):
        t=sp.Symbol("t",positive=True);x,y,z=sp.symbols("x y z");p=sp.Symbol("p",real=True)
        a=t**p
        r=ricci_scalar(sp.diag(-1,a*a,a*a,a*a),(t,x,y,z))
        self.assertEqual(sp.simplify(r-6*(2*p*p-p)/t**2),0)
    def test_sphere_and_chart(self):
        th,phi=sp.symbols("theta phi",positive=True)
        g=sp.diag(1,sp.sin(th)**2)
        self.assertEqual(sp.simplify(ricci_scalar(g,(th,phi))-2),0)
        u,v=sp.symbols("u v",real=True)
        j=sp.Matrix([[2,0],[0,1]])
        gp=j.T*g.subs({th:2*u,phi:v})*j
        self.assertEqual(sp.simplify(ricci_scalar(gp,(u,v))-2),0)
        r=riemann(g,(th,phi));ric=ricci_tensor(g,(th,phi))
        for b in range(2):
            for d in range(2):
                self.assertEqual(sp.simplify(sum(r[a][b][a][d] for a in range(2))-ric[b,d]),0)
    def test_invalid_metric(self):
        x,y=sp.symbols("x y")
        with self.assertRaises(ValueError):ricci_scalar(sp.Matrix([[1,1],[0,1]]),(x,y))
        with self.assertRaises(ValueError):ricci_scalar(sp.eye(2),(x,x))

if __name__=="__main__":unittest.main()
