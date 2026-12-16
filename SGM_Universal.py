#!/usr/bin/env python3
"""SGM V2.0 / RR-02: local taxonomy navigation and reproducible verification.
Accepts every nonempty equation/problem as a routing request. Exact verifier supports
rational univariate polynomial identities; all other forms remain research targets.
No private atlas is bundled. No external AI calls, arbitrary eval or proof assertions.
"""
import argparse, ast, csv, hashlib, importlib.util, io, json, re, sys
from fractions import Fraction as Q
from pathlib import Path
from collections import Counter

MSC_REFERENCE_NOTICE = "MSC2020 (Mathematics Subject Classification 2020), jointly published by Mathematical Reviews and zbMATH, is used solely as an external scholarly reference for locating mathematical subjects and supporting problem solving. SGM and PHYSMATICS claim no authorship, ownership or endorsement of MSC2020. The original source, attribution and applicable CC BY-NC-SA licence are to be respected and maintained; this software does not alter the source dataset. Reference use does not waive licence conditions or grant commercial rights to the dataset. Original DAVS-MPS methods are separate. Source: https://msc2020.org/"

EXPECTED = {2:63,3:529,5:6022}
MAX_DEGREE=64
MAX_NODES=128
MAX_BITS=8192

def digest(raw): return hashlib.sha256(raw).hexdigest()
def canonical(x): return json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
def code_key(s):
    s=s.strip().upper()
    if re.fullmatch(r'\d\d(?:-XX)?',s): return s[:2]
    if re.fullmatch(r'\d\d[A-Z](?:XX)?',s): return s[:3]
    if re.fullmatch(r'\d\d[A-Z-]\d\d',s): return s
    return None

def load_atlas(path, expected_hash=None, partial=False):
    raw=Path(path).read_bytes()
    if len(raw)>32*1024*1024: raise ValueError('atlas exceeds size limit')
    h=digest(raw)
    if expected_hash and h!=expected_hash.lower(): raise ValueError('atlas digest mismatch')
    txt=raw.decode('utf-8-sig')
    try: dialect=csv.Sniffer().sniff(txt[:12000], delimiters=',;\t')
    except csv.Error: dialect=csv.excel
    rows={}
    for line in csv.reader(io.StringIO(txt),dialect):
        if not line: continue
        # Official CSV can be supplied directly if code and title are adjacent columns;
        # otherwise normalize to code,title while retaining the original separately.
        for i,v in enumerate(line[:-1]):
            key=code_key(v)
            if key and line[i+1].strip():
                label=line[i+1].strip()
                if key in rows and rows[key]!=label: raise ValueError('conflicting code '+key)
                rows[key]=label
                break
    counts=dict(Counter(map(len,rows)))
    if not rows: raise ValueError('no MSC records decoded')
    if not partial and counts!=EXPECTED: raise ValueError('MSC2020 coverage check: '+str(counts)+'; full expected '+str(EXPECTED))
    if not partial:
        for k in rows:
            if len(k)>2 and k[:2] not in rows: raise ValueError('missing parent '+k)
            if len(k)==5 and k[2]!='-' and k[:3] not in rows: raise ValueError('missing parent '+k)
    return rows, {'sha256':h,'counts':{str(k):v for k,v in counts.items()},'coverage_count_match':counts==EXPECTED,'expected_sha256_checked':bool(expected_hash),'source_authentication':'external source provenance must be retained separately','reference_notice':MSC_REFERENCE_NOTICE}

def tokens(s): return set(re.findall(r'[a-z0-9]+',s.lower().replace('ζ',' zeta ').replace('π',' pi ')))
def navigate(rows, problem, context, limit=8):
    query=tokens(problem+' '+context); requested={k for x in re.findall(r'\b\d\d(?:[A-Za-z-](?:\d\d|xx)?)?\b',context) if (k:=code_key(x)) in rows}
    ranked=[]
    for code,title in rows.items():
        hit=sorted(query & tokens(title))
        score=len(hit)+10*(code in requested)
        if score: ranked.append((-score,code,hit))
    ranked.sort()
    return {'records_scanned':len(rows),'candidate_count':len(ranked),'candidates':[{'code':k,'title':rows[k],'score':-s,'matched_terms':hit} for s,k,hit in ranked[:limit]],'method':'deterministic lexical retrieval over supplied atlas; relevance requires mathematical confirmation'}

def parse(expr):
    if len(expr)>4096: raise ValueError('expression too long')
    root=ast.parse(expr.strip(), mode='eval').body
    if sum(1 for _ in ast.walk(root))>MAX_NODES: raise ValueError('expression too complex')
    return root

def trim(p):
    while len(p)>1 and p[-1]==0: p.pop()
    if len(p)>MAX_DEGREE+1: raise ValueError('degree limit')
    if any(max(v.numerator.bit_length(),v.denominator.bit_length())>MAX_BITS for v in p): raise ValueError('coefficient size limit')
    return p

def add(a,b,sign=1): return trim([(a[i] if i<len(a) else Q(0))+sign*(b[i] if i<len(b) else Q(0)) for i in range(max(len(a),len(b)))])
def mul(a,b):
    if len(a)+len(b)-2>MAX_DEGREE: raise ValueError('degree limit')
    out=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return trim(out)
def power_node(node):
    if not isinstance(node,ast.Constant) or type(node.value) is not int or not 0<=node.value<=MAX_DEGREE: raise ValueError('requires nonnegative bounded integer exponent')
    return node.value

def polynomial(node,var):
    if isinstance(node,ast.Constant) and type(node.value) is int and node.value.bit_length()<=512: return [Q(node.value)]
    if isinstance(node,ast.Name) and node.id==var: return [Q(0),Q(1)]
    if isinstance(node,ast.UnaryOp) and isinstance(node.op,(ast.UAdd,ast.USub)):
        return [(-x if isinstance(node.op,ast.USub) else x) for x in polynomial(node.operand,var)]
    if isinstance(node,ast.BinOp):
        a=polynomial(node.left,var)
        if isinstance(node.op,ast.Pow):
            n=power_node(node.right); out=[Q(1)]
            for _ in range(n): out=mul(out,a)
            return out
        b=polynomial(node.right,var)
        if isinstance(node.op,ast.Add): return add(a,b)
        if isinstance(node.op,ast.Sub): return add(a,b,-1)
        if isinstance(node.op,ast.Mult): return mul(a,b)
        if isinstance(node.op,ast.Div) and len(b)==1 and b[0]: return trim([x/b[0] for x in a])
    raise ValueError('unsupported for exact polynomial verifier')

def bounded(q):
    if max(q.numerator.bit_length(),q.denominator.bit_length())>MAX_BITS: raise ValueError('evaluation size limit')
    return q

def point(node,var,x):
    if isinstance(node,ast.Constant) and type(node.value) is int: return Q(node.value)
    if isinstance(node,ast.Name) and node.id==var: return Q(x)
    if isinstance(node,ast.UnaryOp):
        a=point(node.operand,var,x); return -a if isinstance(node.op,ast.USub) else a
    a=point(node.left,var,x)
    if isinstance(node.op,ast.Pow): return bounded(a**power_node(node.right))
    b=point(node.right,var,x)
    if isinstance(node.op,ast.Add): return bounded(a+b)
    if isinstance(node.op,ast.Sub): return bounded(a-b)
    if isinstance(node.op,ast.Mult): return bounded(a*b)
    if isinstance(node.op,ast.Div): return bounded(a/b)
    raise ValueError('unsupported operation')

def syntactic_degree(n,var):
    if isinstance(n,ast.Constant): return 0
    if isinstance(n,ast.Name): return 1
    if isinstance(n,ast.UnaryOp): return syntactic_degree(n.operand,var)
    a=syntactic_degree(n.left,var)
    if isinstance(n.op,ast.Pow): return a*power_node(n.right)
    b=syntactic_degree(n.right,var)
    if isinstance(n.op,ast.Mult): return a+b
    if isinstance(n.op,ast.Div): return a # polynomial() separately establishes a nonzero constant divisor
    return max(a,b)

def verify(problem,var):
    if not var.isidentifier(): raise ValueError('invalid variable')
    try:
        if problem.count('=')!=1: raise ValueError('requires lhs=rhs')
        l,r=map(parse,problem.split('=')); p=add(polynomial(l,var),polynomial(r,var),-1)
        d=max(syntactic_degree(l,var),syntactic_degree(r,var))
        if d>MAX_DEGREE: raise ValueError('syntactic degree limit')
        # Independent point evaluator: d+1 distinct exact rational points suffice
        # to decide polynomial identity when degree is bounded by d.
        evaluations=[str(point(l,var,x)-point(r,var,x)) for x in range(d+1)]
        identical=all(v==0 for v in p); independent=all(v=='0' for v in evaluations)
        if identical!=independent: raise RuntimeError('verification methods disagree')
        return {'result':'EXACT_IDENTITY' if identical else 'NOT_AN_IDENTITY','domain':'rational polynomial ring in '+var,'difference_coefficients':list(map(str,p)),'degree_bound':d,'point_residuals_at_0_through_d':evaluations,'human_review':'REVIEW_PENDING','method':'coefficient expansion and degree-bounded exact point evaluation'}
    except (ValueError,SyntaxError,ZeroDivisionError,RecursionError) as e:
        return {'result':'ROUTE_ONLY','reason':str(e),'human_review':'REVIEW_PENDING','verification_target':'supply domain-specific verifier or formal proof'}

def report(args):
    if not args.problem.strip(): raise ValueError('empty problem')
    rows,meta=load_atlas(args.atlas,args.sha256,args.allow_partial)
    out={'mainframe':'SGM V2.0','append':'RR-02','bridge':'1.0.1','input':{'problem':args.problem,'context':args.context,'variable':args.variable},'engine_sha256':digest(Path(__file__).read_bytes()),'atlas':meta,'navigation':navigate(rows,args.problem,args.context),'verification':verify(args.problem,args.variable),'status':'REVIEW_PENDING'}
    # RR-01 remains the original structural catalog adapter, separate from the full atlas scan.
    catalog=getattr(args,'catalog',None)
    if catalog:
        corepath=Path(__file__).resolve().with_name('SGM_Route.py')
        spec=importlib.util.spec_from_file_location('sgm_route',corepath)
        mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        records,hash_=mod.load_catalog(catalog,getattr(args,'catalog_sha256',None))
        query={k:getattr(args,k,None) for k in mod.FIELDS}
        if not all(query.values()): raise ValueError('local catalog routing requires equation type, domain, obstruction')
        out['input']['structural_features']=query
        out['structural_navigation']=mod.route(records,query)
        out['structural_navigation']['catalog_sha256']=hash_
        out['structural_navigation']['rr01_sha256']=digest(corepath.read_bytes())
    out['replay_options']={'allow_partial':args.allow_partial,'expected_atlas_sha256':args.sha256,'expected_catalog_sha256':getattr(args,'catalog_sha256',None)}
    out['report_sha256']=digest(canonical(out)); return out

def replay(args):
    original=json.loads(Path(args.report).read_text(encoding='utf-8'))
    payload=dict(original); claimed=payload.pop('report_sha256',None)
    if digest(canonical(payload))!=claimed: raise ValueError('report fingerprint mismatch')
    opt=original['replay_options']; inp=original['input']; features=inp.get('structural_features',{})
    if bool(features)!=bool(args.catalog): raise ValueError('same local catalog required for replay')
    a=argparse.Namespace(atlas=args.atlas,sha256=opt['expected_atlas_sha256'],allow_partial=opt['allow_partial'],problem=inp['problem'],context=inp['context'],variable=inp['variable'],catalog=args.catalog,catalog_sha256=opt['expected_catalog_sha256'],**features)
    result=report(a)
    return {'exact_reproduction':result==original,'original_report_sha256':claimed,'recomputed_report_sha256':result['report_sha256'],'scope':'same inputs, source bytes and deterministic calculations; not third-party theorem certification'}

def self_test():
    import tempfile
    checks=[verify('(x+1)**2=x**2+2*x+1','x')['result']=='EXACT_IDENTITY',verify('(x+1)**2=x**2+1','x')['result']=='NOT_AN_IDENTITY',verify('zeta(5)=1','x')['result']=='ROUTE_ONLY',verify('x/x=1','x')['result']=='ROUTE_ONLY',verify('x/(x-x+2)=x/2','x')['result']=='EXACT_IDENTITY',verify('__import__("os")=1','x')['result']=='ROUTE_ONLY',verify('1/0=0','x')['result']=='ROUTE_ONLY',verify('x**100=x','x')['result']=='ROUTE_ONLY']
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)/'test.csv'; p.write_text('code,title\n11-XX,Number theory\n11Mxx,Zeta functions\n11M35,Hurwitz zeta functions\n15A75,Exterior algebra\n')
        rows,meta=load_atlas(p,partial=True); checks.extend([len(rows)==4,not meta['coverage_count_match'],navigate(rows,'Hurwitz zeta','11M35')['records_scanned']==4,navigate(rows,'Hurwitz zeta','11M35')['candidates'][0]['code']=='11M35'])
        for kw in ({},{'partial':True,'expected_hash':'0'*64}):
            try: load_atlas(p,**kw)
            except ValueError: checks.append(True)
            else: checks.append(False)
        a=argparse.Namespace(atlas=p,sha256=None,allow_partial=True,problem='x+1=1+x',context='algebra',variable='x'); checks.append(report(a)==report(a))
    if not all(checks): raise RuntimeError('self-test failure '+str(checks))
    return {'passed':sum(checks),'total':len(checks),'scope':'synthetic software controls only'}

def main():
    p=argparse.ArgumentParser(description=__doc__); sp=p.add_subparsers(dest='command',required=True); sp.add_parser('self-test'); r=sp.add_parser('route'); r.add_argument('--atlas',required=True); r.add_argument('--sha256'); r.add_argument('--allow-partial',action='store_true'); r.add_argument('--problem',required=True); r.add_argument('--context',default=''); r.add_argument('--variable',default='x'); r.add_argument('--out'); r.add_argument('--catalog'); r.add_argument('--catalog-sha256'); r.add_argument('--equation-type'); r.add_argument('--domain'); r.add_argument('--obstruction'); v=sp.add_parser('replay'); v.add_argument('--atlas',required=True); v.add_argument('--catalog'); v.add_argument('--report',required=True); a=p.parse_args()
    try:
        out=self_test() if a.command=='self-test' else replay(a) if a.command=='replay' else report(a)
        s=json.dumps(out,indent=2,sort_keys=True,ensure_ascii=False)+'\n'
        if getattr(a,'out',None): Path(a.out).write_text(s,encoding='utf-8')
        print(s,end='')
        if a.command=='replay' and not out['exact_reproduction']: sys.exit(2)
    except (ValueError,OSError,RuntimeError) as e: p.exit(1,str(e)+'\n')
if __name__=='__main__': main()
