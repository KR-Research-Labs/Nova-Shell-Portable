"""Finite expression-tree regression with a locked evaluation split."""
from itertools import combinations
from statistics import NormalDist
import numpy as np


def apply(op, left, right):
    match op:
        case '+':
            return left + right
        case '-':
            return left - right
        case '*':
            return left * right
        case '/':
            return left / right
        case _:
            raise ValueError('Unbekannter Baumoperator')


def evaluate(tree, inputs):
    """Only numeric operators and column indices are accepted."""
    if isinstance(tree, int):
        return inputs[:, tree]
    op, a, b = tree
    return apply(op, evaluate(a, inputs), evaluate(b, inputs))


def pretty(tree, labels):
    if isinstance(tree, int):
        return labels[tree]
    op, a, b = tree
    return f'({pretty(a, labels)} {op} {pretty(b, labels)})'


def enumerate_trees(inputs, y, depth=3, *, dimensions=None, audit=None):
    """Build expressions bottom up, retaining diverse intermediate subtrees."""
    from .dimensions import Conflict, tree_unit
    scale = np.linalg.norm(y - np.mean(y))
    if scale == 0:
        return
    direction = (y - np.mean(y)) / scale
    levels = [[(j,x) for j,x in enumerate(inputs.T)]]
    seen = set()
    for size in range(1,depth+1):
        pool = []
        for left_size in range(size):
            right_size = size-1-left_size
            for a,x in levels[left_size]:
                for b,w in levels[right_size]:
                    for op in ('+', '-', '*', '/'):
                        if op in ('+', '*') and repr(a)>repr(b):
                            continue
                        try:
                            dim=None
                            if dimensions is not None:
                                try:
                                    dim=tree_unit([op,a,b],dimensions)
                                except Conflict:
                                    if audit is not None:
                                        audit['rejected_operations']+=1
                                    continue
                            values = apply(op,x,w)
                            centered = values - values.mean()
                            length = np.linalg.norm(centered)
                            if length <= 1e-12 * np.linalg.norm(values):
                                continue
                            unit = centered / length
                            signature = (dim,np.round(unit,11).tobytes())
                            if signature in seen:
                                continue
                            seen.add(signature)
                            strength = abs(float(unit @ direction))
                            tree = [op,a,b]
                            pool.append((strength,tree,values))
                            yield size,tree,values,strength
                        except FloatingPointError:
                            continue
        pool.sort(key=lambda t:-t[0])
        levels.append([(tree,v) for _,tree,v in pool[:60]])


def mixtures(x, y, names, audit_size):
    """Deterministic line consensus initialization and alternating least squares."""
    n = len(y)
    if n < 16 or len(set(x)) < 6 or not np.std(y):
        return
    limit = .04 * np.std(y)
    sample = np.random.default_rng(108).permutation(n)[:48]
    pool = []
    for i,j in combinations(sample,2):
        if x[i] == x[j]:
            continue
        slope = (y[j]-y[i])/(x[j]-x[i])
        offset = y[i]-slope*x[i]
        distances = abs(y-(offset+slope*x))
        inliers = distances <= limit
        pool.append((inliers,distances,[offset,slope]))
    chosen = []
    active = np.ones(n,dtype=bool)
    matrix = np.column_stack((np.ones(n),x))
    for _ in range(3):
        if not pool:
            return
        hit,_,line = max(pool,key=lambda p:(int(sum((p[0]&active).tolist())),
                                           -float(np.median(p[1][active]))))
        if (hit & active).sum() < max(4,.15*n):
            return
        chosen.append(line)
        active &= ~hit
        if not active.any() and len(chosen)==1:
            return
        if len(chosen)<2:
            continue
        beta=np.array(chosen)
        for iteration in range(15):
            distances = abs(y[:,None]-matrix@beta.T)
            group = distances.argmin(axis=1)
            blocks=[np.where(group==k)[0] for k in range(len(beta))]
            if any(len(g)<4 or len(set(x[g]))<3 for g in blocks):
                return
            updated=np.array([np.linalg.lstsq(matrix[g],y[g],rcond=None)[0] for g in blocks])
            if np.allclose(beta,updated,rtol=1e-10,atol=1e-12):
                break
            beta=updated
        errors=np.min(abs(y[:,None]-matrix@beta.T),axis=1)
        if (np.sqrt(np.mean(errors**2)) <= limit/2 and np.max(errors)<=2*limit
                and all(len(g)>=max(4,.15*n) for g in blocks)):
            # A common global width would reject noisy lines at random and
            # tolerate large deviations on tight lines. Estimate each separately.
            bands=[]
            q=NormalDist().inv_cdf(1-.01/(2*audit_size))
            for g,line in zip(blocks,beta):
                df=len(g)-2
                t=q+(q**3+q)/(4*df)+(5*q**5+16*q**3+3*q)/(96*df**2)
                residual=y[g]-matrix[g]@line
                sigma=float(np.linalg.norm(residual)/np.sqrt(df))
                bands.append(dict(sigma=sigma,critical=t,mean=float(np.mean(x[g])),
                                  count=len(g),ss=float(np.sum((x[g]-np.mean(x[g]))**2))))
            fitted = dict(lines=beta.tolist(), bands=bands, max_width=float(limit*2),
                        members=[[names[i] for i in g] for g in blocks],
                        status='exploratory')
            if all(assign(fitted,xi,yi) for xi,yi in zip(x,y)):
                return fitted
        if not active.any():
            return


def assign(group, x, y):
    distances=[abs(y-(offset+slope*x)) for offset,slope in group['lines']]
    matches=[]
    for i,(d,b) in enumerate(zip(distances,group['bands'])):
        leverage=1/b['count']+(x-b['mean'])**2/b['ss']
        width=b['critical']*b['sigma']*(1+leverage)**.5
        rounding=1e-10*max(1.,abs(y))
        if d<=min(group['max_width'],max(rounding,width)):
            matches.append(i)
    return matches


def study(inputs, y, names, labels, target, units):
    """Select on development rows. The last gate can reject but never refit."""
    from .research import FAIL, fit, forecast, expression
    n = len(names)
    if not 24 <= n <= 1000 or not 1 <= len(labels) <= 5:
        raise ValueError('Zielsuche benötigt 24 bis 1000 Zeilen und 1 bis 5 Eingaben')
    if max(np.max(abs(inputs)),np.max(abs(y)))>1e30:
        raise ValueError('Konstantes Ziel oder zu große Messwerte')
    permutation = np.random.default_rng(1729).permutation(n)
    audit, dev = np.split(permutation,[max(6,n//5)])
    x, response = inputs[dev], y[dev]
    local_names = [names[i] for i in dev]
    folds = np.random.default_rng(103).permutation(len(dev))%4
    report = dict(status='no_model',target=target,folds=4,models=[],regimes=[],
                  selection='locked_split',attempts=0,trees=0,independent_validation=False,
                  development=local_names,holdout=[names[i] for i in audit])
    if not np.std(response):
        return report
    candidates=[]
    def attempt(kind, indices, tree=None, complexity=0):
        report['attempts']+=1
        try:
            values=x[:,indices]
            chosen=[labels[j] for j in indices]
            if tree is None:
                model=fit(kind,values,response,folds,local_names)
            else:
                feature=evaluate(tree,values)
                model=fit('linear',feature[:,None],response,folds,local_names)
            if not model:
                return
            if tree is not None:
                model.update(family='symbolic',tree=tree)
                text=expression('linear',[pretty(tree,chosen)],model['coefficients'])
            else:
                text=expression(kind,chosen,model['coefficients'])
            model.update(inputs=chosen,target=target,expression=target+' = '+text,
                         units=[units[j] for j in indices]+[units[-1]],
                         n=len(dev),ranges=[values.min(0).tolist(),values.max(0).tolist()])
            cost=model['parameters']+complexity
            candidates.append((cost,model,indices))
        except FAIL:
            return
    with np.errstate(all='raise',under='ignore'):
        for j in range(len(labels)):
            for kind in ('proportional','linear','quadratic','cubic','quartic','quintic','power','logarithmic','exponential'):
                attempt(kind,[j])
            if len(dev)<=256:
                attempt('robust',[j])
        for length in range(2,len(labels)+1):
            for subset in combinations(range(len(labels)),length):
                attempt('multiple',list(subset))
        from .dimensions import parse
        dims=[parse(u) for u in units[:-1]]
        report['rejected_operations']=0
        for size,tree,_,strength in enumerate_trees(x,response,dimensions=dims,audit=report):
            report['trees']+=1
            if strength>=.988:
                attempt('symbolic',list(range(len(labels))),tree,size)
        if candidates:
            best=min(m['selection_error'] for _,m,_ in candidates)
            shortlist=[item for item in candidates if item[1]['selection_error']<=max(1e-9,1.4*best)]
            _, winner, indices = min(shortlist,key=lambda item:(item[0],round(item[1]['selection_error'],10)))
            report['shortlist']=[dict(formula=m['expression'],selection_error=m['selection_error'])
                                 for _,m,_ in sorted(candidates,key=lambda item:item[1]['selection_error'])[:5]]
            try:
                predictions=[forecast(winner,inputs[i,indices])[1] for i in audit]
                error=abs(y[audit]-predictions)
                score=float(np.sqrt(np.mean(error**2))/np.std(response))
                if winner['family']=='robust':
                    score=float(np.median(error)/np.median(abs(response-np.median(response))))
                report['holdout_error']=score
                if score<=.2:
                    report['models']=[winner]
                    report['status']='holdout_passed'
                else:
                    report['status']='holdout_failed'
            except FAIL:
                report['status']='holdout_domain_error'
        if len(labels)==1 and not candidates:
            group=mixtures(x[:,0],response,local_names,len(audit))
            if group:
                group.update(x=labels[0],y=target)
                matches=[assign(group,inputs[i,0],y[i]) for i in audit]
                report['holdout_assignments']=dict(zip(report['holdout'],matches))
                report['regime_candidate']=group
                report['unassigned']=[name for name,ids in report['holdout_assignments'].items() if not ids]
                if all(matches):
                    report['regimes']=[group]
                    report['status']='regime_holdout_passed'
                else:
                    report['status']='regime_holdout_failed'
    return report
