"""Reproduce the 200 synthetic stress trials. No local profile is used."""
from collections import Counter
import numpy as np
from nova.symbolic import study


def run():
    counts = Counter()
    for seed in range(1300,1340):
        rng = np.random.default_rng(seed)
        n = 60
        x,y,z = rng.uniform(1,12,(3,n))
        examples = [
            ('nested',2+6*x*(y-z),[x,y,z]),
            ('two',np.where(np.arange(n)%2,20+2*x,50-3*x)+rng.normal(0,.1,n),[x]),
            ('robust',2*x+5+rng.normal(0,.2,n)+np.where(np.arange(n)%11,0,50),[x]),
            ('null',rng.normal(0,1,n),[x,y]),
            ('noise',4*x*rng.uniform(.95,1.05,n),[x])
        ]
        for task,target,features in examples:
            report=study(np.column_stack(features),target,list(map(str,range(n))),
                         list('ABC')[:len(features)],'Y',['']*(len(features)+1))
            status=report['status']
            if task=='two':
                lines=sorted(report['regime_candidate']['lines'])
                np.testing.assert_allclose(lines,[[20,2],[50,-3]],atol=.4)
                if report['unassigned']:
                    print(seed, status, 'not assigned', report['unassigned'])
            if task=='null':
                assert not report['models'] and not report['regimes']
            if task in ('nested','robust','noise'):
                assert status=='holdout_passed'
                model=report['models'][0]
                if task=='nested':
                    from nova.research import forecast
                    assert abs(forecast(model,[6,11,3])[1]-290)<1e-6
                elif task=='noise':
                    assert abs(model['coefficients'][-1]-4)<.2
                else:
                    assert abs(model['coefficients'][-1]-2)<.15 and model['outliers']
            counts[task,status]+=1
    print(counts)


if __name__=='__main__':
    run()
