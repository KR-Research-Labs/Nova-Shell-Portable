"""Exploratory mixtures of positive power laws. All distances are log residuals."""
import math
import numpy as np

BAND = 0.035
MIN_POINTS = 5
MAX_GROUPS = 5


def _seed(x, y, minimum):
    """Bounded pair consensus. Sorting before sampling makes row order irrelevant."""
    sample = np.linspace(0, len(x)-1, min(48, len(x)), dtype=int)
    i, j = np.triu_indices(len(sample), 1)
    i, j = sample[i], sample[j]
    usable = x[j]-x[i] >= max(.08, .08*np.ptp(x))
    i, j = i[usable], j[usable]
    if not len(i):
        return None
    slopes = (y[j]-y[i])/(x[j]-x[i])
    intercepts = y[i]-slopes*x[i]
    best = None
    quality = (-1, -1.)
    for start in range(0, len(i), 96):
        sl = slice(start, start+96)
        errors = abs(slopes[sl,None]*x+intercepts[sl,None]-y)
        scores = np.maximum(0., 1.-(errors/BAND)**2).sum(axis=1)
        idx = int(scores.argmax())
        mask = errors[idx] <= BAND
        if mask.sum() >= minimum and (scores[idx], mask.sum()) > quality:
            quality = scores[idx], mask.sum()
            best = mask
    return best


def _fit(x, y, groups, shared):
    means = [(x[g].mean(), y[g].mean()) for g in groups]
    sums = []
    for g, (a,b) in zip(groups, means):
        dx = x[g]-a
        sums.append((dx @ (y[g]-b), dx @ dx))
    if shared:
        s,t = np.sum(sums, axis=0)
        sums = [(s,t)]*len(groups)
    return np.array([(b-a*s/t, s/t) for (a,b),(s,t) in zip(means,sums)])


def _valid(x, groups, minimum):
    return all(g.sum() >= minimum and len(np.unique(x[g])) >= 4
               and np.ptp(x[g]) >= .1 for g in groups)


def _errors(x, y, lines):
    return abs(lines[:,0,None]+lines[:,1,None]*x-y)


def discover(x_raw, y_raw, names):
    if not 10 <= len(names) <= 1500 or min(x_raw)<=0 or min(y_raw)<=0:
        return None
    order = np.lexsort((np.asarray(names,dtype=str),y_raw,x_raw))
    x, y = np.log(x_raw[order]), np.log(y_raw[order])
    minimum = max(MIN_POINTS, math.ceil(len(x)*.08))
    left = np.ones(len(x),dtype=bool)
    groups = []
    while len(groups)<MAX_GROUPS and left.sum()>=minimum:
        seed = _seed(x[left],y[left],minimum)
        if seed is None:
            break
        g = left.copy()
        g[left] = seed
        if not _valid(x,[g],minimum):
            break
        groups.append(g)
        left[g] = False
    if len(groups)<2 or left.mean()>.15:
        return None
    for _ in range(12):
        lines = _fit(x,y,groups,False)
        errors = _errors(x,y,lines)
        nearest = errors.argmin(axis=0)
        new = [(nearest==i) & (e<=BAND) for i,e in enumerate(errors)]
        if not _valid(x,new,minimum):
            return None
        if np.array_equal(new,groups):
            break
        groups = new
    else:
        return None
    # Prefer parallel lines unless distinct slopes materially improve fit.
    common = _fit(x,y,groups,True)
    def rms(model):
        e = _errors(x,y,model)
        return float(np.sqrt(np.mean(np.concatenate([v[g] for v,g in zip(e,groups)])**2)))
    shared = rms(common) <= max(.003,1.15*rms(lines))
    if shared:
        lines = common
    if rms(lines)>.018 or np.any(abs(lines[:,1])>32):
        return None
    # Require overlapping ranges, so disjoint pieces of one curve do not qualify.
    for i, g in enumerate(groups):
        for h in groups[:i]:
            overlap = min(x[g].max(),x[h].max())-max(x[g].min(),x[h].min())
            if overlap < .2*min(np.ptp(x[g]),np.ptp(x[h])):
                return None
    errors = _errors(x,y,lines)
    output = []
    for i,(g,(b,p)) in enumerate(zip(groups,lines)):
        if abs(b)>690 or max(errors[i,g])>BAND:
            return None
        other = np.delete(errors,i,axis=0)[:,g].min(axis=0)
        if np.median(other)<4*BAND or min(other)<=BAND:
            return None
        # Leave one observation out of its assigned line. Labels remain fixed.
        dx = x[g]-x[g].mean()
        denominator = sum(np.sum((x[h]-x[h].mean())**2) for h in groups) if shared else dx@dx
        leverage = 1/g.sum()+dx**2/denominator
        if max(leverage)>=.999999:
            return None
        loo = errors[i,g]/(1-leverage)
        if max(loo)>.085 or np.mean(loo**2)>.03**2:
            return None
        output.append(dict(coefficient=math.exp(b),exponent=float(p),
                           members=[names[j] for j in order[g]],
                           x_range=[float(min(x_raw[order[g]])),float(max(x_raw[order[g]]))],
                           loo_log_rmse=float(np.sqrt(np.mean(loo**2)))))
    output.sort(key=lambda m:m['coefficient'])
    missing = ~np.any(groups,axis=0)
    if missing.mean()>.15:
        return None
    return dict(family='power_mixture',status='exploratory',count=len(output),
                shared_exponent=shared,components=output,log_band=BAND,
                unassigned=[names[j] for j in order[missing]],log_rmse=rms(lines))


def classify(group, x, y):
    if x<=0 or y<=0:
        return []
    return [i for i,m in enumerate(group['components'],1)
            if abs(math.log(y)-math.log(m['coefficient'])-m['exponent']*math.log(x))
            <=group['log_band']]
