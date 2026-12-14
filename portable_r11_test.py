"""Portable R11 acceptance and falsification checks. No external network."""
import json
from pathlib import Path
import unittest
import numpy as np
from nova.power_groups import discover, classify
from nova.paste import commands
import portable_r7_test as fixture


def mixture(x,y):
    return discover(np.asarray(x),np.asarray(y),list(range(len(x))))


class PowerTests(unittest.TestCase):
    def test_scattering(self):
        for count in range(2,6):
            rng=np.random.default_rng(411)
            x=np.tile(np.geomspace(.5,50,12),count)
            y=np.repeat(3.**np.arange(count),12)*x**.62*np.exp(rng.normal(0,.006,len(x)))
            group=mixture(x,y)
            self.assertEqual(group['count'],count)
            self.assertTrue(group['shared_exponent'])
            for i,c in enumerate(group['components']):
                self.assertAlmostEqual(c['exponent'],.62,delta=.005)
                self.assertEqual(set(c['members']),set(range(12*i,12*(i+1))))

    def test_materials(self):
        x=np.tile(np.arange(1.,16.),2)
        y=np.r_[2*x[:15]**-.7,6*x[15:]**1.3]
        group=mixture(x,y)
        self.assertFalse(group['shared_exponent'])
        np.testing.assert_allclose([c['exponent'] for c in group['components']],[-.7,1.3])
        self.assertEqual(classify(group,1/np.sqrt(3),2*3**.35),[1,2])
        self.assertEqual(classify(group,1,0),[])

    def test_noise_and_single_curves(self):
        x=np.arange(1.,61.)
        for y in [x**.1,x**2+3*x+4,np.exp(x/17),np.log(x+1),np.ones_like(x)]:
            self.assertIsNone(mixture(x,y))
        for seed in range(30):
            rng=np.random.default_rng(seed)
            self.assertIsNone(mixture(x,rng.uniform(1,100,len(x))))
            self.assertIsNone(mixture(x,x**.9*rng.lognormal(0,.012,len(x))))

    def test_units_shuffle_outlier(self):
        x=np.tile(np.arange(1.,20.),2)
        y=np.r_[x[:19]**2,4*x[19:]**2]
        y[3]=5000
        for perm in (np.arange(len(x)),np.random.default_rng(1).permutation(len(x))):
            g=discover(1000*x[perm],.001*y[perm],perm.tolist())
            self.assertEqual(g['unassigned'],[3])
            self.assertEqual(set(g['components'][1]['members']),set(range(19,38)))

    def test_limits(self):
        for x in [np.ones(20),np.arange(10.),np.arange(1.,9.),np.arange(1.,1502.)]:
            self.assertIsNone(mixture(x,x))
        x=np.tile(np.arange(1.,11.),6)
        self.assertIsNone(mixture(x,x**2*np.repeat(3.**np.arange(6),10)))

    def test_precision(self):
        from nova.facts import number
        from decimal import Decimal
        value='0.012345678901234567'
        self.assertEqual(number(value)[0],Decimal(value))

    def test_console(self):
        t=fixture.PortableR7()
        self.addCleanup(t.doCleanups)
        t.setUp()
        def execute(cmd):
            r=t.app.route(cmd)
            self.assertFalse(r.error,r.error)
            return r.data
        for file in sorted((Path(__file__).parent/'R11-Test').glob('*.txt')):
            for cmd in commands(file.read_text()):
                data=execute(cmd)
            json.dumps(data,allow_nan=False)
            if data['action']=='discover':
                group=data['regimes'][0]
                self.assertEqual(group['count'],2)
                self.assertTrue(group['shared_exponent'])
                self.assertAlmostEqual(group['components'][0]['exponent'],1.5,delta=.005)
                first={1,3,4,9,10,13,15,16}
                for c,ids in zip(group['components'],[first,set(range(1,17))-first]):
                    self.assertEqual(set(c['members']),{f'MixFNr{i:02}' for i in ids})
                directed=execute('atheria discover MixF --power Y X')
                self.assertEqual(directed['research']['regimes'],[group])
            else:
                result=data['regime_checks'][0]
                self.assertEqual(result['matched'],{'MixFNr17':1,'MixFNr18':2,'MixFNr19':1,'MixFNr20':2})
                self.assertEqual(list(result['outside']),['MixFNr21'])
                self.assertEqual(len(result['extrapolated']),3)
                original=execute('mycelia validate MixF 1')
                self.assertEqual(original['regime_checks'][0],result)
        self.assertEqual(len(execute('atheria history MixF')),4)


def check():
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(PowerTests)
    if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():
        raise RuntimeError("R11-Test fehlgeschlagen")


if __name__=='__main__':
    check()
