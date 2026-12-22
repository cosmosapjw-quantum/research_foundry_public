import math
import unittest
from fractions import Fraction
from decimal import Decimal
from foundry.numerics import estimate_order, max_error, convergence_report, decay
from foundry.dimensions import *
from foundry.accounting import Usage,summarize,compare_budget
from foundry.records import *
from foundry.scoring import confusion
from foundry.oracles import polynomial_integral,periodogram,parseval_check
from foundry.demo import run

class NumericChecks(unittest.TestCase):
    def test_order(self):
        self.assertAlmostEqual(estimate_order([.2,.1,.05],[.008,.001,.000125]),3)
    def test_convergence(self):
        hs=[.2,.1,.05,.025]; exact=math.exp(-1)
        self.assertTrue(convergence_report(decay,exact,hs,4)["passed"])
        self.assertTrue(convergence_report(lambda h:decay(h,"euler"),exact,hs,1)["passed"])
        self.assertFalse(convergence_report(lambda h:decay(h,"euler"),exact,hs,4)["passed"])
    def test_invalid_samples(self):
        invalid=[([.2,.1,.05],[1,2]),([.2,.2,.1],[1,2,3]),([.2,.1,0],[1,2,3]),([.2,.1,.05],[1,0,3]),([.2,.1,.05],[1,float("nan"),3])]
        for x,y in invalid:
            with self.subTest(x=x,y=y),self.assertRaises(ValueError):estimate_order(x,y)
    def test_shape(self):
        self.assertEqual(max_error([0,2],[0,1]),1)
        for a,b in (([1],[1,2]),([],[]),([1],1),([True],[1])):
            with self.subTest(a=a,b=b),self.assertRaises(ValueError):max_error(a,b)
    def test_nondividing_step(self):
        with self.assertRaises(ValueError):decay(.3)
    def test_local_order_gate(self):
        hs=[1,.5,.25,.125];errors={1:1.,.5:.25,.25:.25,.125:.015625}
        self.assertFalse(convergence_report(errors.__getitem__,0,hs,2,1)["passed"])

class DimensionChecks(unittest.TestCase):
    def test_rate(self):
        self.assertEqual(divide(RATE,RATE),DIMENSIONLESS)
        self.assertNotEqual(divide(RATE,TIME),DIMENSIONLESS)
        self.assertEqual(power(multiply(TIME,TIME),"1/2"),TIME)
    def test_add(self):
        self.assertEqual(add(TIME,TIME),TIME)
        with self.assertRaises(ValueError):add(TIME,RATE)
    def test_exact_only(self):
        for v in ([1], [0.5]*7,[True]*7):
            with self.assertRaises(ValueError):dimension(v)

class AccountingChecks(unittest.TestCase):
    def test_decimal(self):
        s=summarize([Usage("a","api_usd","0.1","measured"),Usage("b","api_usd","0.2","measured")])
        self.assertEqual(s["measured"]["api_usd"],Decimal("0.3"))
        self.assertEqual(compare_budget(s,"api_usd","0.3"),"WITHIN_RECORDED_LIMIT")
        self.assertEqual(compare_budget(s,"api_usd","0.29"),"EXCEEDED")
    def test_unknown_and_estimated(self):
        for e in [Usage("b","api_usd",None,"unknown"),Usage("b","api_usd",0,"estimated")]:
            s=summarize([Usage("a","api_usd",1,"measured"),e])
            self.assertEqual(compare_budget(s,"api_usd",2),"UNCERTAIN")
        self.assertEqual(compare_budget(summarize([]),"api_usd",2),"UNCERTAIN")
    def test_invalid(self):
        for e in [Usage("a","api_usd","-1","measured"),Usage("a","tool_calls","1.5","measured"),Usage("a","api_usd","NaN","measured"),Usage("a","api_usd",0,"unknown"),Usage("a","api_usd",True,"measured")]:
            with self.subTest(e=e),self.assertRaises(ValueError):summarize([e])
        with self.assertRaises(ValueError):summarize([Usage("a","tool_calls",1,"measured")]*2)

class EvidenceChecks(unittest.TestCase):
    def test_bytes(self):
        q=receipt(task_id="q",checker="test",input_bytes=b"x",result_bytes=b"y",outcome="PASS",limitation="example")
        self.assertTrue(matches_bytes(q,b"x",b"y"))
        self.assertFalse(matches_bytes(q,b"x",b"z"))
        with self.assertRaises(ValueError):receipt(task_id="q",checker="test",input_bytes=b"x",result_bytes=b"y",outcome="PASS",limitation="")
    def test_confusion(self):
        y={str(i):i%2==0 for i in range(8)}
        p={"0":True,"1":True,"2":False,"3":False,"4":None,"5":None}
        self.assertEqual(confusion(y,p),dict(TP=1,FP=1,TN=1,FN=1,abstain_positive=1,abstain_negative=1,missing_positive=1,missing_negative=1))
        with self.assertRaises(ValueError):confusion(y,{"extra":True})
        with self.assertRaises(ValueError):confusion(y,{"0":1})
    def test_canonical(self):
        self.assertEqual(canonical_json({"a":1,"b":2}),canonical_json({"b":2,"a":1}))
        with self.assertRaises(ValueError):canonical_json(float("nan"))

class OracleChecks(unittest.TestCase):
    def test_integral(self):
        self.assertAlmostEqual(polynomial_integral([1,0,3],0,2),10)
        self.assertAlmostEqual(polynomial_integral([1,0,3],2,0),-10)
        self.assertEqual(polynomial_integral([1,0,3],1,1),0)
        self.assertAlmostEqual(polynomial_integral([1,0,3],0,2),polynomial_integral([1,0,3],0,1)+polynomial_integral([1,0,3],1,2))
    def test_dc(self):
        n=8;fs=8
        s=periodogram([3]*n,fs)
        self.assertAlmostEqual(s[0],9)
        self.assertAlmostEqual(sum(s[1:]),0)
        self.assertTrue(parseval_check([3]*n,fs,s)["passed"])
    def test_odd_last_bin(self):
        n=9;x=[math.cos(2*math.pi*4*j/n) for j in range(n)]
        s=periodogram(x,n)
        self.assertAlmostEqual(s[-1],.5)
        self.assertTrue(parseval_check(x,n,s)["passed"])
        s[-1]/=2
        self.assertFalse(parseval_check(x,n,s)["passed"])
    def test_even_nyquist(self):
        n=8;x=[(-1)**j for j in range(n)]
        s=periodogram(x,n);self.assertAlmostEqual(s[-1],1)
        self.assertTrue(parseval_check(x,n,s)["passed"])
        s[-1]*=2
        self.assertFalse(parseval_check(x,n,s)["passed"])
    def test_invalid_oracle(self):
        for x,fs in (([],1),([0],0),([float("inf")],1)):
            with self.assertRaises(ValueError):periodogram(x,fs)
        with self.assertRaises(ValueError):parseval_check([0,0],1,[0,-1])
        with self.assertRaises(ValueError):parseval_check([0,0],1,[0])
    def test_public_demo(self):
        result=run()
        self.assertEqual(result["confusion"]["TP"],3)
        self.assertEqual(result["confusion"]["TN"],3)
        self.assertEqual(result["confusion"]["FP"],0)
        self.assertEqual(result["confusion"]["FN"],0)

if __name__=="__main__":unittest.main()
