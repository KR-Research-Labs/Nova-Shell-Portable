"""Offline R10 regression and negative controls in isolated profiles."""
import json
import random
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from nova.discovery import run
from nova.facts import FactGraph
from nova.research import forecast
import portable_r7_test as old


def graph(rows):
    return FactGraph([dict(question=f"@fact Probe{i} :: {k}",answer=str(v),category="fact")
                      for i,row in enumerate(rows)
                      for k,v in dict(Typ="Versuch",**row).items()])


class PortableR10(unittest.TestCase):
    def setUp(self):
        self.root=Path(self.enterContext(TemporaryDirectory()))

    def discover(self, rows):
        result=run(self.root,graph(rows),'discover','Versuch')
        json.dumps(result,allow_nan=False)
        return result

    def model(self, base, target, inputs):
        models=base['research']['models']
        return next(m for m in models if m['target']==target and set(m['inputs'])==set(inputs))

    def test_solar_and_acoustics(self):
        for f,kind in [(lambda x:x**2+3*x+4,'quadratic'),
                       (lambda x:2*x**3-3*x**2+4,'cubic'),
                       (lambda x:5*2**x,'exponential'),
                       (lambda x:x**4,'power')]:
            rows=[dict(Tag=x,Ertrag=f(x)) for x in range(1,19)]
            base=self.discover(rows)
            m=self.model(base,'Ertrag',['Tag'])
            self.assertEqual(m['family'],kind)
            self.assertAlmostEqual(forecast(m,[19.])[1],f(19),delta=f(19)*1e-7)
            self.assertIn('coefficient_ci95',m['uncertainty'])
        m=self.model(base,'Tag',['Ertrag'])
        self.assertEqual(m['family'],'power')

    def test_acoustic_log(self):
        import math
        rows=[dict(Frequenz=x,Pegel=f'{3*math.log(x)+5:.10f}') for x in range(1,25)]
        self.assertEqual(self.model(self.discover(rows),'Pegel',['Frequenz'])['family'],'logarithmic')

    def test_freight(self):
        rng=random.Random(72)
        pairs=[(rng.randrange(1,50),rng.randrange(1,40)) for _ in range(30)]
        for kind,rule in [('multiple',lambda x,y:13+5*x+8*y),
                          ('multiply',lambda x,y:3*x*y+8),
                          ('divide',lambda x,y:f'{x/y:.10f}')]:
            rows=[dict(Kisten=x,Strecke=y,Kosten=rule(x,y)) for x,y in pairs]
            base=self.discover(rows)
            self.assertEqual(self.model(base,'Kosten',['Kisten','Strecke'])['family'],kind)

    def test_outlier(self):
        rows=[dict(Stunden=i,Seiten=6*i+32 if i!=10 else 1300) for i in range(1,31)]
        m=self.model(self.discover(rows),'Seiten',['Stunden'])
        self.assertEqual(m['family'],'robust')
        self.assertEqual(m['outliers'],['Probe9'])

    def test_frozen_curves(self):
        rows=[dict(Radius=i,Flaeche=i*i) for i in range(1,16)]
        base=self.discover(rows)
        rows.extend([dict(Radius=16,Flaeche=256),dict(Radius=17,Flaeche=301)])
        run(self.root,graph(rows),'discover','Versuch')
        result=run(self.root,graph(rows),'validate','Versuch',base['id'])
        c=next(c for c in result['research_checks'] if c['expression'].startswith('Flaeche ='))
        self.assertEqual(c['outside'],['Probe16'])
        self.assertEqual(c['passed'],['Probe15'])
        self.assertTrue(c['predictions']['Probe15']['extrapolated'])
        rows[0]['Radius']=9
        del rows[-1]['Flaeche']
        c=run(self.root,graph(rows),'validate','Versuch',base['id'])['research_checks'][0]
        self.assertEqual(c['status'],'inconclusive')
        self.assertEqual(c['changed'],['Probe0'])
        self.assertEqual(c['unavailable'],['Probe16'])

    def test_two_regimes(self):
        rows=[dict(A=i,B=i*(5 if i%2 else 9)) for i in range(1,19)]
        base=self.discover(rows)
        self.assertEqual(base['research']['regimes'][0]['ratios'],[5,9])
        rows.extend([dict(A=20,B=100),dict(A=12,B=120)])
        c=run(self.root,graph(rows),'validate','Versuch')['regime_checks'][0]
        self.assertEqual(c['matched'],{'Probe18':5})
        self.assertEqual(c['outside'],{'Probe19':10})

    def test_random_controls(self):
        rng=random.Random(180)
        rows=[dict(A=rng.randint(1,900),B=rng.randint(1,900),C=rng.randint(1,900),
                   Fest=0) for _ in range(48)]
        base=self.discover(rows)
        self.assertEqual(base['research']['models'],[])
        self.assertEqual(base['research']['regimes'],[])

    def test_negative_and_zero(self):
        rows=[dict(Tage=i,Abstand=i*i) for i in range(-10,11)]
        self.assertEqual(self.model(self.discover(rows),'Abstand',['Tage'])['family'],'quadratic')

    def test_small(self):
        base=self.discover([dict(X=i,Y=i*i) for i in range(7)])
        self.assertFalse(base['research']['models'])


class Console(unittest.TestCase):
    command=old.PortableR7.command
    setUp=old.PortableR7.setUp
    fact=old.PortableR7.fact

    def test_summary(self):
        for i in range(1,13):
            for k,v in dict(Typ='Garten',Breite=i,Feld=i*i).items():
                self.fact('Beet'+str(i),k,str(v))
        base=self.command('atheria discover Garten')
        report=self.command('mycelia summary Garten')
        self.assertTrue(report['fits'])
        self.command('mycelia validate Garten')
        self.assertEqual(self.command(f"atheria summary Garten {base['id']}"),report)
        self.assertEqual(len(self.command('atheria history Garten')),2)


def check():
    import sys
    suite=unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
    if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():
        raise RuntimeError("R10-Regressionstest fehlgeschlagen")


if __name__=='__main__':
    check()
