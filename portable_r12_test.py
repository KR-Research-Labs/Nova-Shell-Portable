"""R12 regression tests with synthetic data. No user profile required."""
from pathlib import Path
from fractions import Fraction
import unittest
import numpy as np
from nova.dimensions import formula, parse, dimension, display, model_info
from nova.symbolic import enumerate_trees
from nova.quantities import convert
from nova.paste import commands
from nova.facts import number
import portable_r7_test as fixture


class DimensionTests(unittest.TestCase):
    def test_scales(self):
        for a,b,ratio in [('kWh','J',3600000),('g/cm³','kg/m^3',1000),
                         ('m³','L',1000),('m/s','km/h',Fraction(18,5)),
                         ('mA','A',Fraction(1,1000)),('barley','m',None),
                         ('kN','kg*m/s²',1000),('mV/mA','Ω',1),
                         ('mg/ml','kg/m³',1),('Pa','N/m²',1)]:
            self.assertEqual(convert(1,a,b),ratio,(a,b))
        self.assertEqual(number('8 m/s^2')[1],'m/s^2')
        self.assertEqual(number('8 m/s²')[1],'m/s²')

    def test_formula(self):
        fields=dict(M='kg',V='m/s',E='J',T='s',F='N',P='W',L='m',A='m²',
                    Z='ratio',H='Hz',K='K',Q='J/K',D='kg/m³',B='m³')
        for expression in ['E = 0.5*M*V^2','L = sqrt(A)','V = L/T',
                           'H = T^-1','P = F*V','E = Q*K','Z = log(H*T)',
                           'E = E + P*T','M = D*B','L = A^0.5']:
            self.assertEqual(formula(fields,expression)['status'],'compatible',expression)
        for expression in ['P = F + V','H = T','T = log(L)','E = M*V','Z = exp(K)']:
            self.assertEqual(formula(fields,expression)['status'],'incompatible',expression)
        self.assertEqual(formula(fields,'E=P')['required_factor'],'s')

    def test_unknown(self):
        for symbol in ('','unknown','°C','kg//m','m**s','m^0'):
            self.assertIsNone(parse(symbol))
            self.assertEqual(formula(dict(Y='W',X=symbol),'Y=X')['status'],'unknown')

    def test_syntax(self):
        for expr in ['X=other','X=X[0]','X=eval(X)','X=X**X','X=X^1000','X=X=X','X=']:
            with self.assertRaises(ValueError):
                formula({'X':'m'},expr)

    def test_constrained_search(self):
        x=np.array([[2.,4.],[3.,5.],[6.,3.],[9.,1.],[2.,8.]])
        for a,b in [('m','s'),('km/h','m/s')]:
            audit={'rejected_operations':0}
            choices=list(enumerate_trees(x,x.sum(axis=1),1,dimensions=[parse(a),parse(b)],audit=audit))
            self.assertTrue(audit['rejected_operations'])
            self.assertFalse(any(tree[0] in ('+','-') and tree[1]!=tree[2] for _,tree,_,_ in choices))

    def test_factors(self):
        fields={'X':'s','Y':'m'}
        for family in ['linear','power','quadratic','robust']:
            m=dict(family=family,inputs=['X'],target='Y',coefficients=[1,2,3])
            self.assertEqual(model_info(m,fields)['status'],'requires_units')
        self.assertEqual(display(dimension('W')),'kg m^2 s^-3')

    def test_portable(self):
        p=Path(__file__).resolve().parent/'R12-Test'
        t=fixture.PortableR7()
        self.addCleanup(t.doCleanups)
        t.setUp()
        results=[]
        files=sorted(p.glob('*.txt'))
        self.assertEqual(len(files),2)
        for file in files:
            for cmd in commands(file.read_text()):
                r=t.app.route(cmd)
                self.assertFalse(r.error,(cmd,r.error))
                if ' dimension ' in cmd:
                    results.append(r.data['status'])
                if ' summary ' in cmd:
                    self.assertEqual(r.data['search'],'holdout_passed')
                    self.assertGreater(r.data['rejected_operations'],0)
                    self.assertEqual(r.data['model_dimensions'][0]['status'],'compatible')
        self.assertEqual(results,['compatible','compatible','incompatible','incompatible',
                                  'compatible','compatible','incompatible'])


def check():
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(DimensionTests)
    if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():
        raise RuntimeError("R12-Dimensionsprüfung fehlgeschlagen")


if __name__=='__main__':
    check()
