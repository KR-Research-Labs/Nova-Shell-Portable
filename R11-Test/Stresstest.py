import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from nova.power_groups import discover
import numpy as np
from collections import Counter
for k in range(1,6):
 count=Counter()
 for seed in range(50):
  rng=np.random.default_rng(seed)
  x=np.tile(np.geomspace(.5,50,12),k)
  y=np.repeat(3.**np.arange(k),12)*x**.62*np.exp(rng.normal(0,.006,len(x)))
  g=discover(x,y,list(range(len(x))))
  count[('none' if not g else 'correct' if g['count']==k and all(set(c['members'])==set(range(i*12,(i+1)*12)) for i,c in enumerate(g['components'])) else 'other')]+=1
 print(k,count)
for n in [10,100,1500]:
 x=np.tile(np.geomspace(.01,100,n//2),2)
 y=np.repeat([.9,1.9],len(x)//2)*x**-1.42
 print(n, (discover(x,y,list(range(len(x)))) or {}).get('count'))
