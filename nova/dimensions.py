"""Dimensional algebra. Unknown quantities stay unknown, even when units are omitted."""
from __future__ import annotations

import ast
from fractions import Fraction as F
from functools import lru_cache
import re

from .quantities import UNITS

AXES = ('kg','m','s','A','K','mol','cd','B')
ONE = (F(0),)*len(AXES)


def vector(*powers):
    return tuple(map(F,powers))+ONE[len(powers):]


BASES = {
    'length':vector(0,1), 'area':vector(0,2), 'volume':vector(0,3),
    'mass':vector(1), 'time':vector(0,0,1), 'frequency':vector(0,0,-1),
    'pressure':vector(1,-1,-2), 'power':vector(1,2,-3), 'energy':vector(1,2,-2),
    'voltage':vector(1,2,-3,-1), 'current':vector(0,0,0,1),
    'data':vector(0,0,0,0,0,0,0,1),
}
EXTRA = {
    'N':vector(1,1,-2), 'Ω':vector(1,2,-3,-2),'Ohm':vector(1,2,-3,-2),
    'C':vector(0,0,1,1), 'F':vector(-1,-2,4,2), 'K':vector(0,0,0,0,1),
    'mol':vector(0,0,0,0,0,1),'cd':vector(0,0,0,0,0,0,1),
    'rad':ONE, 'ratio':ONE, '%':ONE,
}


class Conflict(ValueError):
    pass


def display(d):
    if d is None:
        return None
    return ' '.join(a if p==1 else f'{a}^{p}' for a,p in zip(AXES,d) if p) or '1'


def power(d,n):
    return None if d is None else tuple(p*n for p in d)


def combine(a,b,op):
    if a is None or b is None:
        return None
    if op in ('+','-'):
        if a!=b:
            raise Conflict(f'{display(a)} {op} {display(b)}')
        return a
    return tuple(x+y if op=='*' else x-y for x,y in zip(a,b))


def atom(name):
    if name in UNITS:
        kind,scale=UNITS[name]
        if kind in ('mass','volume'):
            scale/=1000
        return BASES[kind],scale
    if name in EXTRA:
        return EXTRA[name],F(1,100) if name=='%' else F(1)
    if name[1:] in EXTRA and name[1:] not in ('ratio','%') and name[:1] in ('k','M','m','µ','n'):
        return EXTRA[name[1:]],F(10)**{'k':3,'M':6,'m':-3,'µ':-6,'n':-9}[name[0]]
    return None


@lru_cache(maxsize=1024)
def parse(unit):
    """Return dimension and exact SI scale. Products and divisions associate left."""
    if not unit or len(unit)>80:
        return None
    text=unit.replace('²','^2').replace('³','^3').replace('·','*')
    d,scale=ONE,F(1)
    op='*'
    for k,part in enumerate(re.split(r'([*/])',text)):
        if k%2:
            op=part
            continue
        m=re.fullmatch(r'([^\s^]+)(?:\^(-?[1-9]))?',part)
        value=atom(m[1]) if m else None
        if not value:
            return None
        n=int(m[2] or 1)
        d=combine(d,power(value[0],n),op)
        scale*=value[1]**(n if op=='*' else -n)
    return d,scale


def dimension(unit):
    result=parse(unit)
    return result[0] if result else None


def tree_dim(tree,dims):
    if isinstance(tree,int):
        return dims[tree]
    op,a,b=tree
    return combine(tree_dim(a,dims),tree_dim(b,dims),op)


def formula(fields,expression):
    """Check a bounded arithmetic syntax tree without executing any input."""
    if len(expression)>450 or expression.count('=')!=1:
        raise ValueError('Erwartet Ziel = Ausdruck')
    target,rhs=map(str.strip,expression.split('='))
    if target not in fields:
        raise ValueError('Unbekanntes Ziel: '+target)
    try:
        rhs=rhs.replace('^','**')
        tree=ast.parse(rhs,mode='eval').body
    except SyntaxError as exc:
        raise ValueError('Ungültiger Ausdruck') from exc
    if sum(1 for _ in ast.walk(tree))>100:
        raise ValueError('Ausdruck zu lang')
    def visit(node):
        match node:
            case ast.Name(id=name) if name in fields:
                return dimension(fields[name])
            case ast.Constant(value=n) if type(n) in (float,int):
                return ONE
            case ast.UnaryOp(op=ast.UAdd() | ast.USub(),operand=a):
                return visit(a)
            case ast.BinOp(left=a,op=ast.Pow(),right=b):
                exponent=ast.get_source_segment(rhs,b)
                if not re.fullmatch(r'[+-]?\d{1,2}(?:\.\d{1,8})?',exponent or ''):
                    raise ValueError('Exponent muss eine kleine Zahl sein')
                return power(visit(a),F(exponent))
            case ast.BinOp(left=a,op=op,right=b) if type(op) in (ast.Add,ast.Sub,ast.Mult,ast.Div):
                return combine(visit(a),visit(b),{ast.Add:'+',ast.Sub:'-',ast.Mult:'*',ast.Div:'/'}[type(op)])
            case ast.Call(func=ast.Name(id=fn),args=[arg],keywords=[]) if fn in ('sqrt','log','ln','exp','sin','cos'):
                d=visit(arg)
                if fn=='sqrt':
                    return power(d,F(1,2))
                if d is not None and d!=ONE:
                    raise Conflict(fn+' benötigt ein dimensionsloses Argument')
                return d
            case _:
                raise ValueError('Unbekanntes Feld oder unzulässiger Ausdruck')
    lhs=dimension(fields[target])
    result=dict(expression=expression,target_dimension=display(lhs),units=fields)
    try:
        right=visit(tree)
    except Conflict as exc:
        return dict(result,status='incompatible',reason=str(exc))
    factor=combine(lhs,right,'/')
    status='unknown' if factor is None else 'compatible' if factor==ONE else 'incompatible'
    return dict(result,status=status,rhs_dimension=display(right),required_factor=display(factor))


def model_info(model,fields):
    kind=model['family']
    dims=[dimension(fields[x]) for x in model['inputs']]
    y=dimension(fields[model['target']])
    x=dims[0]
    offset=kind!='proportional'
    match kind:
        case 'symbolic':
            terms=[tree_dim(model['tree'],dims)]
        case 'power':
            terms=[power(x,F(str(model['coefficients'][1])))]
            offset=False
        case 'multiply' | 'divide':
            terms=[combine(*dims,'*' if kind=='multiply' else '/')]
        case 'multiple':
            terms=dims
        case 'quadratic' | 'cubic' | 'quartic' | 'quintic':
            terms=[power(x,i) for i in range(1,len(model['coefficients']))]
        case 'exponential' | 'logarithmic':
            return dict(status='unknown' if None in (x,y) else 'reference_required'
                        if x!=ONE or (kind=='exponential' and y!=ONE) else 'compatible',
                        input_dimension=display(x),target_dimension=display(y))
        case _:
            terms=[x]
    factors=[combine(y,t,'/') for t in terms]
    return dict(status='unknown' if None in factors else 'requires_units'
                if any(f!=ONE for f in factors) else 'compatible',
                target_dimension=display(y),factor_dimensions=list(map(display,factors)),
                offset_dimension=display(y) if offset else None)


def annotate(report):
    fields={label:c['unit'] for label,c in report['measurements'].items()}
    report['dimensions']={label:display(dimension(u)) for label,u in fields.items()}
    for m in report['models']:
        a,b=dimension(fields[m['y']]),dimension(fields[m['x']])
        op=m['operation']
        if op=='linear':
            m['slope_dimension']=display(combine(a,b,'/'))
        m['value_dimension']=display(combine(a,b,'/' if op=='ratio' else '*')
                                     if op in ('product','ratio') else a)
    for m in report['research']['models']:
        m['dimensions']=model_info(m,fields)
    for group in report['research']['regimes']:
        a,b=dimension(fields[group['y']]),dimension(fields[group['x']])
        for comp in group.get('components',[]):
            comp['factor_dimension']=display(combine(a,power(b,F(str(comp['exponent']))),'/'))
        if 'ratios' in group or 'lines' in group:
            group['slope_dimension']=display(combine(a,b,'/'))


def tree_unit(tree,units):
    """Do not add raw columns of different scales without conversion."""
    if isinstance(tree,int):
        return units[tree]
    op,a,b=tree
    left,right=tree_unit(a,units),tree_unit(b,units)
    if left is None or right is None:
        return None
    d=combine(left[0],right[0],op)
    if op in ('+','-'):
        if left[1]!=right[1]:
            raise Conflict('Unterschiedliche Maßstäbe')
        return left
    return d,left[1]*right[1] if op=='*' else left[1]/right[1]


def inspect_group(graph,group,expression):
    from .derived import column, members, Missing
    from .facts import key
    names,_=members(graph,group)
    properties={key(f.relation) for n in names for f in graph.by_entity[n] if f.kind=='number'}
    fields={}
    skipped={}
    for prop in sorted(properties):
        try:
            values=column(graph,names,prop)
            fields[values.label]=values.unit
        except Missing as exc:
            skipped[prop]=str(exc)
    return dict(formula(fields,expression),skipped=skipped)
