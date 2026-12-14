"""Bounded model search on complete columns. No executable expressions on disk."""
from fractions import Fraction
from itertools import combinations
import math

import numpy as np

from .derived import Missing, column
from .facts import key

# Conservative rounded-up two-sided Student quantiles at 97.5%.
CRITICAL = {1:12.707, 2:4.304, 3:3.183, 4:2.777, 5:2.571, 6:2.447,
            7:2.365, 8:2.307, 9:2.263, 10:2.229, 12:2.179, 15:2.132,
            20:2.087, 25:2.060, 30:2.043, 40:2.022, 60:2.001, 120:1.981}
FAIL = (ArithmeticError, ValueError, np.linalg.LinAlgError)
LOG_Y = {'power', 'exponential'}


def design(kind, inputs):
    x = inputs[:, 0]
    match kind:
        case 'proportional':
            return inputs
        case 'quadratic':
            terms = [x, x*x]
        case 'cubic' | 'quartic' | 'quintic':
            degree={'cubic':3,'quartic':4,'quintic':5}[kind]
            terms = [x**j for j in range(1,degree+1)]
        case 'logarithmic' | 'power':
            terms = [np.log(x)]
        case 'multiple':
            terms = list(inputs.T)
        case 'multiply':
            terms = [x * inputs[:, 1]]
        case 'divide':
            terms = [x / inputs[:, 1]]
        case 'linear' | 'robust' | 'exponential':
            terms = [x]
        case _:
            raise ValueError('Unbekannte Modellfamilie')
    return np.column_stack([np.ones(len(x)), *terms])


def estimate(kind, matrix, y):
    if kind == 'robust':
        # Theil-Sen, bounded memory even on large data sets.
        x = matrix[:, 1]
        i, j = np.triu_indices(len(y), 1)
        keep = x[i] != x[j]
        i, j = i[keep], j[keep]
        if len(i) == 0:
            raise ValueError('Konstanter Prädiktor')
        slope = np.median((y[i]-y[j]) / (x[i]-x[j]))
        return np.array([np.median(y - slope*x), slope])
    # Normalize each column to avoid ranking models by unit scale.
    scale = np.linalg.norm(matrix, axis=0)
    beta, _, rank, _ = np.linalg.lstsq(matrix / scale, y, rcond=1e-10)
    if rank != matrix.shape[1]:
        raise ValueError('Rangdefizit')
    return beta / scale


def inverse(kind, z):
    return np.exp(z) if kind in LOG_Y else z


def expression(kind, labels, beta):
    x = labels[0]
    if kind == 'proportional':
        return f'{beta[0]:.10g}*{x}'
    if kind == 'power':
        return f'{math.exp(beta[0]):.10g}*{x}^{beta[1]:.10g}'
    terms = [x]
    match kind:
        case 'power' | 'logarithmic':
            terms = [f'ln({x})']
        case 'quadratic' | 'cubic' | 'quartic' | 'quintic':
            terms = [x] + [f'{x}^{i}' for i in range(2,len(beta))]
        case 'multiple':
            terms = labels
        case 'multiply' | 'divide':
            op = '*' if kind == 'multiply' else '/'
            terms = [f'({x} {op} {labels[1]})']
    s = f'{beta[0]:.10g}' + ''.join(f' {v:+.10g}*{t}' for v,t in zip(beta[1:], terms))
    return f'exp({s})' if kind in LOG_Y else s


def fit(kind, inputs, y, folds, names):
    matrix = design(kind, inputs)
    z = np.log(y) if kind in LOG_Y else y
    n, p = matrix.shape
    if n < max(8, 3*p):
        return
    beta = estimate(kind, matrix, z)
    pred = np.empty(n)
    for k in range(4):
        test = folds == k
        b = estimate(kind, matrix[~test], z[~test])
        pred[test] = inverse(kind, matrix[test] @ b)
    errors = abs(y-pred)
    scale = np.std(y)
    if not scale:
        return
    rmse = np.sqrt(np.mean(errors**2))
    comparison = float(rmse/scale)
    robust = kind == 'robust'
    if robust:
        # A gross outlier must not determine either the scale or the score.
        scale = np.median(abs(y-np.median(y)))
        if not scale:
            return
        score = np.median(errors)/scale
    else:
        score = rmse/scale
    if not math.isfinite(comparison) or not math.isfinite(score) or score > .15:
        return
    residual = z - matrix @ beta
    tol = max(float(np.max(abs(z)))*1e-10, 1e-14)
    flags = []
    if robust:
        mad = np.median(abs(residual-np.median(residual)))
        flags = [name for name,e in zip(names,residual) if abs(e)>max(tol,5*1.4826*mad)]
        if len(flags) > n//4 or not flags:
            return
        width = max(tol, 3*1.4826*mad)
        unc = dict(method='MAD_band', width=float(width))
    else:
        df = n-p
        critical = CRITICAL[max(i for i in CRITICAL if i<=df)]
        sigma = float(np.linalg.norm(residual)/np.sqrt(df))
        pseudo = np.linalg.pinv(matrix / np.linalg.norm(matrix,axis=0))
        pseudo /= np.linalg.norm(matrix,axis=0)[:,None]
        cov = pseudo @ pseudo.T
        half = critical*sigma*np.sqrt(np.diag(cov))
        unc = dict(method='conditional_t95',df=df,critical=critical,sigma=sigma,
                   gram_inverse=cov.tolist(),coefficient_ci95=np.column_stack((beta-half,beta+half)).tolist())
    if not np.isfinite(beta).all() or not math.isfinite(rmse):
        return
    return dict(family=kind, selection_error=comparison, coefficients=beta.tolist(), cv_rmse=float(rmse),
                loss='median_scaled' if robust else 'rmse_scaled',cv_error=float(score),
                uncertainty=unc, outliers=flags, parameters=p)


def populations(x, y, names):
    """Two separated, supported proportional regimes, without inferring membership."""
    if len(x)<8 or not np.all(x):
        return
    ratios = y/x
    order = np.argsort(ratios)
    gaps = np.diff(ratios[order])
    cut = int(np.argmax(gaps))+1
    groups = [order[:cut],order[cut:]]
    if any(len(g)<max(3,len(x)//5) or len(set(x[g]))<3 for g in groups):
        return
    centers = [float(np.median(ratios[g])) for g in groups]
    spread = max(float(np.max(abs(ratios[g]-c))) for g,c in zip(groups,centers))
    if centers[1]-centers[0] <= max(8*spread,1e-9*max(map(abs,centers))):
        return
    return dict(ratios=centers, members=[[names[i] for i in g] for g in groups],
                max_deviation=spread,status='exploratory')


def search(base):
    names = base['entities']
    data = base['measurements']
    n = len(names)
    report = dict(models=[], regimes=[], folds=4, status='ok', attempts=0,
                  excluded=[], selection='exploratory', independent_validation=False)
    if n<8 or n>5000 or len(data)>32:
        report['status']='sample_or_column_limit'
        return report
    values = {}
    for label, series in data.items():
        try:
            a = np.array([float(Fraction(series['values'][name])) for name in names])
            if not np.all(np.isfinite(a)) or np.max(abs(a))>1e30 or np.ptp(a)==0:
                raise ValueError
            values[label]=a
        except FAIL:
            report['excluded'].append(label)
    from .power_groups import discover
    report['power_search'] = ('active' if 10<=n<=1500 and len(values)<=8 else 'limit')
    if report['power_search']=='active':
        for first,second in combinations(sorted(values),2):
            try:
                mixture=discover(values[first],values[second],names)
                if mixture:
                    report['regimes'].append(dict(x=first,y=second,**mixture))
            except FAIL:
                report.setdefault('power_errors',[]).append([first,second])
    folds = np.random.default_rng(103).permutation(n)%4
    exact = {frozenset((m['x'],m['y'])) for m in base['models'] if m['status']=='candidate'}
    with np.errstate(all='raise',under='ignore'):
        for target,y in values.items():
            peers = [x for x in values if x!=target and frozenset((x,target)) not in exact]
            def attempt(kind, labels):
                report['attempts']+=1
                try:
                    inputs = np.column_stack([values[k] for k in labels])
                    model = fit(kind,inputs,y,folds,names)
                    if model:
                        if not np.isfinite(np.array(model['uncertainty'].get('gram_inverse',[]))).all():
                            return None
                        model.update(target=target, inputs=labels, n=n,
                            expression=target+' = '+expression(kind,labels,model['coefficients']),
                            ranges=np.stack([inputs.min(axis=0),inputs.max(axis=0)]).tolist(),
                            units=[data[k]['unit'] for k in [*labels,target]])
                        return model
                except FAIL:
                    return None
            def choose(options):
                good = [m for m in options if m]
                if not good:
                    return
                # Require a substantial relative gain before adding complexity.
                # Prefer exact fits over all approximations at machine precision.
                best = min(m['selection_error'] for m in good)
                limit = 1e-9 if best <= 1e-9 else best * 1.4
                return min((m for m in good if m['selection_error'] <= limit),
                           key=lambda m:(m['parameters'], m['family'] not in
                                         ('linear','proportional'),round(m['selection_error'],10)))
            for x in peers:
                if x < target:
                    try:
                        group = populations(values[x],y,names)
                        if group:
                            report['regimes']=[r for r in report['regimes'] if (r['x'],r['y'])!=(x,target) or r.get('count',2)>2]
                            report['regimes'].append(dict(x=x,y=target,**group))
                    except FAIL:
                        pass
                families=['proportional','linear','quadratic','cubic','exponential','logarithmic','power']
                if n<=256:
                    families.append('robust')
                winner=choose(attempt(k,[x]) for k in families)
                if winner:
                    report['models'].append(winner)
            # Search a bounded expression grammar. Suppress redundant predictors.
            if len(values)<=18 and n<=1000:
                for x,w in combinations(peers,2):
                    if frozenset((x,w)) in exact:
                        continue
                    candidates=[attempt(k,[x,w]) for k in ('multiple','multiply','divide')]
                    candidates.append(attempt('divide',[w,x]))
                    best=choose(candidates)
                    if not best or best['cv_error'] > .05:
                        continue
                    if best['family']=='multiple' and any(
                        abs(c)*np.std(values[l])<.01*np.std(y)
                        for c,l in zip(best['coefficients'][1:],best['inputs'])):
                        continue
                    simpler=[m for m in report['models'] if m['target']==target
                             and len(m['inputs'])==1 and m['inputs'][0] in (x,w)]
                    if any(m['selection_error']<=max(1e-9,2*best['selection_error']) for m in simpler):
                        continue
                    report['models'].append(best)
            else:
                report['two_inputs_skipped']=True
    report['models'].sort(key=lambda m:(round(m['selection_error'],10),m['parameters'],m['target']))
    return report


def forecast(model, features, *, mean=False):
    kind=model['family']
    with np.errstate(all='raise'):
        if kind=='symbolic':
            from .symbolic import evaluate
            row=design('linear',evaluate(model['tree'],np.asarray([features],dtype=float))[:,None])[0]
        else:
            row=design(kind,np.asarray([features],dtype=float))[0]
        center=float(row @ np.array(model['coefficients']))
        unc=model['uncertainty']
        if kind=='robust':
            half=unc['width']
        else:
            leverage=float(row @ np.array(unc['gram_inverse']) @ row)
            half=unc['critical']*unc['sigma']*math.sqrt((0 if mean else 1)+max(0.,leverage))
        lo,mid,hi=map(float,inverse(kind,np.array([center-half,center,center+half])))
        if not all(map(math.isfinite,(lo,mid,hi))):
            raise ValueError('Vorhersage außerhalb des Zahlenbereichs')
        return lo,mid,hi


def validate(graph, base, names):
    previous={key(n):n for n in base['entities']}
    checks=[]
    for model in base.get('research',{}).get('models',[]):
        labels=[*model['inputs'],model['target']]
        changed=sorted(previous[n] for n in previous.keys()-names.keys())
        missing, outside, passed, predictions=[],[],[],{}
        for ident,name in sorted(names.items()):
            try:
                obs=[column(graph,{ident:name},key(label),unit).data[ident]
                     for label,unit in zip(labels,model['units'])]
                if ident in previous:
                    if any(Fraction(base['measurements'][l]['values'][previous[ident]])!=v
                           for l,v in zip(labels,obs)):
                        changed.append(name)
                    continue
                *features, actual=map(float,obs)
                lo,mid,hi=forecast(model,features)
                extrapolated=any(not a<=v<=b for a,b,v in zip(*model['ranges'],features))
                tol=1e-9*max(abs(mid),abs(actual),1e-12)
                inside=lo-tol<=actual<=hi+tol
                predictions[name]=dict(predicted=mid,actual=actual,interval=[lo,hi],
                                       extrapolated=extrapolated,inside=inside)
                if model['family']!='robust':
                    low,_,high=forecast(model,features,mean=True)
                    predictions[name]['fitted_ci95']=[low,high]
                (passed if inside else outside).append(name)
            except (Missing,*FAIL):
                missing.append(name)
        status=('inconclusive' if missing or changed else 'no_new_data' if not predictions
                else 'outside_band' if outside else 'within_band')
        checks.append(dict(expression=model['expression'], family=model['family'],
                           status=status,passed=passed,outside=outside,unavailable=missing,
                           changed=changed,predictions=predictions,
                           interval_method=model['uncertainty']['method']))
    return checks


def review_regimes(graph, base, names):
    """Check membership of new pairs without pretending to predict their class."""
    checks=[]
    for group in base.get('research',{}).get('regimes',[]):
        labels=[group['x'],group['y']]
        measurements=base['measurements']
        passed, outside, missing, changed={},{},[],[]
        ambiguous, extrapolated={},[]
        prior={key(v):v for v in base['entities']}
        changed.extend(prior[i] for i in prior.keys()-names.keys())
        for ident,name in sorted(names.items()):
            try:
                pair=[column(graph,{ident:name},key(l),measurements[l]['unit']).data[ident]
                      for l in labels]
                if ident in prior:
                    if any(Fraction(measurements[l]['values'][prior[ident]])!=v
                           for l,v in zip(labels,pair)):
                        changed.append(name)
                    continue
                if group.get('family')=='power_mixture':
                    from .power_groups import classify
                    a,b=map(float,pair)
                    hits=classify(group,a,b)
                    if len(hits)==1:
                        passed[name]=hits[0]
                        lo,hi=group['components'][hits[0]-1]['x_range']
                        if not lo<=a<=hi:
                            extrapolated.append(name)
                    elif hits:
                        ambiguous[name]=hits
                    else:
                        outside[name]=[a,b]
                    continue
                if 'lines' in group:
                    from .symbolic import assign
                    matching=assign(group,*map(float,pair))
                    if matching:
                        passed[name]=matching
                    else:
                        outside[name]=list(map(float,pair))
                    continue
                ratio=float(pair[1]/pair[0])
                center=min(group['ratios'],key=lambda c:abs(c-ratio))
                if abs(center-ratio)<=group['max_deviation']+1e-9*max(abs(center),1e-12):
                    passed[name]=center
                else:
                    outside[name]=ratio
            except (Missing,*FAIL):
                missing.append(name)
        checks.append(dict(x=group['x'],y=group['y'],matched=passed,outside=outside,
                           unavailable=missing,changed=changed,ambiguous=ambiguous,extrapolated=extrapolated))
    return checks


def summary(run):
    """Small console view of an immutable run, including older R9 results."""
    view={k:run[k] for k in ('id','group','action','baseline','observations','skipped',
                              'independent_validation') if k in run}
    if run['action']=='discover':
        research=run.get('research',{})
        view['exact']=[m['expression']+' -> '+m['value'] if m['operation']!='linear'
                       else m['expression'] for m in run['models'] if m['status']=='candidate']
        view['search']=research.get('status','legacy')
        if 'dimensions' in run:
            view['dimensions']=run['dimensions']
            view['model_dimensions']=[m.get('dimensions') for m in research['models']]
            view['exact_dimensions']=[{k:m[k] for k in ('expression','value_dimension','slope_dimension') if k in m} for m in run['models'] if m['status']=='candidate']
        if 'rejected_operations' in research:
            view['rejected_operations']=research['rejected_operations']
        if 'holdout' in research:
            view['audit']={k:research[k] for k in ('holdout','holdout_error','trees','attempts','holdout_assignments','unassigned') if k in research}
        view['fits']=[dict(formula=m['expression'],cv_rmse=round(m['cv_rmse'],8),
                           outliers=m['outliers']) for m in research.get('models',[])]
        view['regimes']=research.get('regimes',[])
        if research.get('status')=='regime_holdout_failed':
            view['unconfirmed_lines']=research['regime_candidate']['lines']
    else:
        for field in ('checks','research_checks'):
            view[field]=[dict(formula=c['expression'],status=c['status']) for c in run.get(field,[])]
        view['regime_checks']=run.get('regime_checks',[])
    return view


def targeted(base, fields, *, power=False):
    from .symbolic import study
    names = base['entities']
    data = base['measurements']
    lookup = {key(label):label for label in data}
    try:
        labels = [lookup[key(f)] for f in fields]
    except KeyError as exc:
        raise ValueError(f'Keine vollständige numerische Messreihe für {exc}') from exc
    if len(set(labels))!=len(labels):
        raise ValueError('Ziel und Eingaben müssen verschieden sein')
    target, *predictors = labels
    cols = [*predictors,target]
    values = np.array([[float(Fraction(data[label]['values'][name])) for label in cols]
                       for name in names])
    try:
        if power:
            from .power_groups import discover
            if len(cols)!=2 or not 10<=len(names)<=1500 or np.min(values)<=0:
                raise ValueError("Potenzgruppen benötigen 10 bis 1500 positive Messpaare.")
            model = discover(values[:,0],values[:,1],names)
            return dict(status='exploratory' if model else 'no_supported_mixture',
                        models=[], regimes=[dict(x=cols[0],y=target,**model)] if model else [],
                        independent_validation=False)
        return study(values[:,:-1],values[:,-1],names,predictors,target,
                     [data[label]['unit'] for label in cols])
    except ArithmeticError as exc:
        raise ValueError('Numerischer Grenzfall bei der Zielsuche') from exc
