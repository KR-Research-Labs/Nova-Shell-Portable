"""Seventeen release gates. All examples use synthetic data in temporary profiles."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np

from nova.discovery import run
from nova.research import forecast
from portable_r10_test import graph


class Goals(unittest.TestCase):
    def setUp(self):
        self.root=Path(self.enterContext(TemporaryDirectory()))
        self.rng=np.random.default_rng(763)
        self.x=np.arange(1,49,dtype=float)

    def discover(self,y,*xs):
        xs=xs or (self.x,)
        labels=['X'+str(i) for i in range(len(xs))]
        rows=[dict(zip(['Ziel',*labels],[f'{v:.12f}' for v in obs]))
              for obs in zip(y,*xs)]
        self.rows=rows
        self.base=run(self.root,graph(rows),'discover','Versuch',fields=['Ziel',*labels])
        return self.base['research']

    def winner(self,y,*xs):
        report=self.discover(y,*xs)
        self.assertEqual(report['status'],'holdout_passed',report)
        return report['models'][0]

    def exact(self,y,kind):
        self.discover(y)
        self.assertEqual(self.base['models'][0]['operation'],kind)
        self.assertEqual(self.base['models'][0]['support'],len(y))

    def test_01_proportional(self):
        self.exact(6*self.x,'ratio')

    def test_02_linear(self):
        self.exact(7*self.x+31,'linear')

    def test_03_inverse(self):
        self.x=np.array([i for i in range(1,201) if 27720%i==0])
        self.exact(27720/self.x,'product')

    def test_04_quadratic(self):
        m=self.winner(self.x**2+3*self.x+9)
        self.assertEqual(m['family'],'quadratic')
        np.testing.assert_allclose(m['coefficients'],[9,3,1])

    def test_05_polynomial(self):
        m=self.winner(12-self.x+5*self.x**2-2*self.x**3)
        self.assertEqual(m['family'],'cubic')
        np.testing.assert_allclose(m['coefficients'],[12,-1,5,-2])
        for power,family in [(4,'quartic'),(5,'quintic')]:
            m=self.winner(123-3*self.x**2+self.x**power)
            self.assertEqual(m['family'],family)

    def test_06_exponential(self):
        m=self.winner(2.7*np.exp(.06*self.x))
        self.assertEqual(m['family'],'exponential')
        self.assertAlmostEqual(m['coefficients'][1],.06)

    def test_07_power(self):
        m=self.winner(2.3*self.x**1.73)
        self.assertEqual(m['family'],'power')
        self.assertAlmostEqual(m['coefficients'][1],1.73)

    def test_08_logarithm(self):
        m=self.winner(37+12*np.log(self.x))
        self.assertEqual(m['family'],'logarithmic')
        self.assertAlmostEqual(m['coefficients'][1],12)

    def test_09_multivariate(self):
        u,v=self.rng.uniform(-7,8,(2,48))
        m=self.winner(21+2*self.x+7*u-4*v,self.x,u,v)
        self.assertEqual(m['family'],'multiple')
        np.testing.assert_allclose(m['coefficients'],[21,2,7,-4])

    def disturbed(self):
        y=37+2.7*self.x+self.rng.normal(0,.35,48)
        y[[3,11,23,41]]+=200
        return y

    def test_10_robust_noise(self):
        m=self.winner(self.disturbed())
        self.assertEqual(m['family'],'robust')
        self.assertAlmostEqual(m['coefficients'][1],2.7,delta=.03)

    def test_11_outliers(self):
        report=self.discover(self.disturbed())
        flags=set(report['models'][0]['outliers'])
        self.assertEqual(flags,{'Probe'+str(i) for i in (3,11,23,41)} & set(report['development']))

    def test_12_populations(self):
        x=self.rng.uniform(1,20,90)
        y=np.choose(np.arange(90)%3,[7+2*x,120-2*x,150+3*x])+self.rng.normal(0,.1,90)
        report=self.discover(y,x)
        self.assertEqual(report['status'],'regime_holdout_passed',report)
        group=report['regimes'][0]
        self.assertEqual(len(group['lines']),3)
        for block in group['members']:
            self.assertEqual(len({int(name[5:])%3 for name in block}),1)
        result=run(self.root,graph(self.rows+[dict(X0=9,Ziel=25),dict(X0=9,Ziel=490)]),
                   'validate','Versuch')
        self.assertIn('Probe90',result['regime_checks'][0]['matched'])
        self.assertIn('Probe91',result['regime_checks'][0]['outside'])

    def test_13_intervals(self):
        m=self.winner(45+3*self.x+self.rng.normal(0,1,48))
        self.assertEqual(m['family'],'linear')
        unc=m['uncertainty']
        self.assertEqual(unc['method'],'conditional_t95')
        for val,(lo,hi) in zip(m['coefficients'],unc['coefficient_ci95']):
            self.assertLess(lo,val)
            self.assertGreater(hi,val)
        lo,mid,hi=forecast(m,[25])
        self.assertLess(lo,120)
        self.assertGreater(hi,120)
        self.assertGreater(hi-mid,unc['critical']*unc['sigma'])
        lower,center,upper=forecast(m,[25],mean=True)
        self.assertTrue(lo<lower<center<upper<hi)
        self.assertGreater(forecast(m,[250])[2]-forecast(m,[250])[1],hi-mid)

    def test_14_cross_validation(self):
        r=self.discover(25+self.x*3+self.rng.normal(0,1,48))
        self.assertFalse(set(r['development']) & set(r['holdout']))
        self.assertEqual(len(r['development'])+len(r['holdout']),48)
        self.assertEqual(r['folds'],4)
        xs=np.array([int(n[5:])+1 for n in r['development']])
        ys=np.array([float(self.rows[i-1]['Ziel']) for i in xs])
        folds=np.random.default_rng(103).permutation(len(xs))%4
        errors=[]
        for k in range(4):
            keep=folds!=k
            a,b=np.polyfit(xs[keep],ys[keep],1)
            errors.extend(ys[~keep]-a*xs[~keep]-b)
        self.assertAlmostEqual(r['models'][0]['cv_rmse'],np.sqrt(np.mean(np.square(errors))))

    def test_15_selection(self):
        m=self.winner(6*self.x+self.rng.normal(0,1,48))
        self.assertEqual(m['family'],'proportional')

    def test_16_overfit(self):
        y=7*self.x+33
        r=self.discover(y)
        for ident in r['holdout']:
            y[int(ident[5:])]+=300
        altered=self.discover(y)
        self.assertEqual(altered['status'],'holdout_failed')
        self.assertEqual(r['shortlist'],altered['shortlist'])
        self.assertFalse(altered['models'])
        for _ in range(4):
            null=self.discover(self.rng.normal(0,1,48),self.x,self.rng.normal(0,1,48))
            self.assertFalse(null['models'])
            self.assertFalse(null['regimes'])

    def test_17_symbolic(self):
        x,u,v=self.rng.uniform(2,15,(3,48))
        m=self.winner(13+4*(x+u)/v,x,u,v)
        self.assertEqual(m['family'],'symbolic')
        self.assertAlmostEqual(forecast(m,[6.,12.,3.])[1],37)
        result=run(self.root,graph(self.rows+[dict(X0=6,X1=12,X2=3,Ziel=37),
            dict(X0=3,X1=1,X2=0,Ziel=9)]),'validate','Versuch')
        self.assertEqual(result['research_checks'][0]['unavailable'],['Probe49'])
        self.assertEqual(result['research_checks'][0]['passed'],['Probe48'])


def check():
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(Goals)
    if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():
        raise RuntimeError('Abnahme R10 fehlgeschlagen')


if __name__=='__main__':
    check()
