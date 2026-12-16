#!/usr/bin/env python3
"""SGM V2.0 additive calculation entry: bounded exact routes and HP-01 export."""
import argparse, ast, hashlib, itertools, json, re, subprocess, sys, uuid
from pathlib import Path
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))  # local verified deployment, including Python -I
import SGM_Universal as rr
BANNER = 'PREPRINT, NOT PEER-REVIEWED, FOR INDEPENDENT VERIFICATION ONLY'
NAMED = {'rh':'RH','riemann hypothesis':'RH','riemann hypothesis theorem':'RH',
         'bsd':'BSD','birch and swinnerton-dyer conjecture':'BSD','yang-mills':'YM','yang-mills mass gap':'YM',
         'navier-stokes':'NS','navier-stokes equations':'NS','p vs np':'P_NP','p versus np':'P_NP',
         'hodge':'Hodge','hodge conjecture':'Hodge','poincare':'Poincare','poincare conjecture':'Poincare',
         'poincaré conjecture':'Poincare'}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p, obj): p.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True)+'\n', encoding='utf-8')
def memory(manifest, problem):
    if not manifest.is_file(): return {'status':'NOT_SUPPLIED','records':[],'matches':[]}
    entries=json.loads(manifest.read_text(encoding='utf-8')); records=[]; matches=[]
    terms=rr.tokens(problem)
    for e in entries:
        p=(manifest.parent/e['path']).resolve()
        if p.stat().st_size>32*1024*1024 or sha(p)!=e['sha256']: raise ValueError('memory integrity mismatch: '+p.name)
        text=p.read_text(encoding='utf-8'); records.append({'name':p.name,'sha256':e['sha256']})
        if p.suffix=='.json':
            obj=json.loads(text); items=obj.get('records',[obj]) if isinstance(obj,dict) else obj
            if not isinstance(items,list): items=[items]
        else: items=text.splitlines()
        for i,item in enumerate(items):
            s=json.dumps(item,ensure_ascii=False) if not isinstance(item,str) else item
            hits=terms & rr.tokens(s)
            if hits: matches.append((len(hits),p.name,i,sorted(hits)))
    matches.sort(key=lambda x:(-x[0],x[1],x[2]))
    return {'status':'HASH_CHECKED','records':records,'matches':matches[:12],'scope':'local retrieval, not mathematical validation'}

def rational_route(problem):
    import sympy as s
    parts=problem.split('=')
    if len(parts)>2: raise ValueError('one equation or arithmetic expression required')
    trees=[rr.parse(p) for p in parts]
    names=sorted({n.id for t in trees for n in ast.walk(t) if isinstance(n,ast.Name)})
    if len(names)>4: raise ValueError('variable limit 4')
    symbols={n:s.Symbol(n) for n in names}; gens=list(symbols.values()) or [s.Symbol('_constant')]
    guards=[]
    def poly(v): return s.Poly(v,*gens,domain=s.QQ)
    def bound(p):
        if p.total_degree()>16 or len(p.terms())>5000 or any(max(int(c.p).bit_length(),int(c.q).bit_length())>4096 for c in p.coeffs()): raise ValueError('polynomial resource limit')
        return p
    one=poly(1)
    def build(n):
        if isinstance(n,ast.Constant) and type(n.value)==int and n.value.bit_length()<=512: return poly(n.value),one
        if isinstance(n,ast.Name) and n.id in symbols: return poly(symbols[n.id]),one
        if isinstance(n,ast.UnaryOp) and isinstance(n.op,(ast.UAdd,ast.USub)):
            a,b=build(n.operand); return (-a if isinstance(n.op,ast.USub) else a),b
        if not isinstance(n,ast.BinOp): raise ValueError('unsupported syntax for rational route')
        a,b=build(n.left)
        if isinstance(n.op,ast.Pow):
            k=rr.power_node(n.right)
            if k>16 or max(a.total_degree(),b.total_degree())*k>16: raise ValueError('power resource limit')
            return bound(a**k),bound(b**k)
        c,d=build(n.right)
        if isinstance(n.op,ast.Add): u,v=a*d+c*b,b*d
        elif isinstance(n.op,ast.Sub): u,v=a*d-c*b,b*d
        elif isinstance(n.op,ast.Mult): u,v=a*c,b*d
        elif isinstance(n.op,ast.Div):
            if c.is_zero: raise ZeroDivisionError('division by identically zero expression')
            if c.total_degree()>0: guards.append(c)
            u,v=a*d,b*c
        else: raise ValueError('unsupported operation')
        return bound(u),bound(v)
    a,b=build(trees[0]); domain=lambda: sorted(set(str(g.as_expr())+' != 0' for g in guards))
    if len(trees)==1:
        if names: return {'result':'EXACT_REPRESENTATION','numerator':str(a.as_expr()),'denominator':str(b.as_expr()),'domain':domain()}
        return {'result':'EXACT_VALUE','value':str(a.as_expr()/b.as_expr()),'domain':domain()}
    c,d=build(trees[1]); left=bound(a*d); right=bound(c*b); delta=bound(left-right)
    result={'result':'EXACT_IDENTITY' if delta.is_zero else 'NOT_AN_IDENTITY','left_cross_product':str(left.as_expr()),'right_cross_product':str(right.as_expr()),'difference':str(delta.as_expr()),'domain':domain(),'LHS_numerator':str(a.as_expr()),'LHS_denominator':str(b.as_expr()),'RHS_numerator':str(c.as_expr()),'RHS_denominator':str(d.as_expr()),'method':'exact polynomial cross multiplication on original nonzero-denominator domain'}
    if not delta.is_zero:
        for values in itertools.product(range(-2,3),repeat=len(gens)):
            sub=dict(zip(gens,values))
            if all(g.as_expr().subs(sub)!=0 for g in guards) and b.as_expr().subs(sub)!=0 and d.as_expr().subs(sub)!=0 and delta.as_expr().subs(sub)!=0:
                result['counterexample']={str(k):v for k,v in sub.items() if str(k) in names}; break
    return result

def execute(problem,out,manifest,atlas=None,atlas_hash=None,variable='x'):
    if not problem.strip() or len(problem)>4096: raise ValueError('nonempty input up to 4096 characters required')
    out.mkdir(parents=True,exist_ok=False); steps=[]
    def step(name,status,reason,evidence=None): steps.append(dict(step=len(steps)+1,name=name,status=status,reason=reason,evidence=evidence))
    mem=memory(manifest,problem); step('Memory trigger', 'PASS' if mem['status']=='HASH_CHECKED' else 'NOT_SUPPLIED', 'Check available local research sources before routing.',mem)
    if atlas:
        rows,meta=rr.load_atlas(atlas,atlas_hash); step('MSC navigation','PASS','Scan supplied atlas; matching is lexical, not proof.',{'atlas':meta,'navigation':rr.navigate(rows,problem,'')})
    else: step('MSC navigation','NOT_SUPPLIED','Full atlas not supplied; continue local verification.')
    named=NAMED.get(problem.strip().casefold()); primary={'result':'ROUTE_ONLY','reason':'named research target; use dedicated diagnostics'} if named else rr.verify(problem,variable); state=primary['result']
    step('RR-02 primary', 'PASS' if state=='EXACT_IDENTITY' else 'COUNTEREXAMPLE' if state=='NOT_AN_IDENTITY' else 'ALTERNATE_ROUTE', 'Coefficient expansion and independent exact point checks when applicable.',primary)
    result=primary
    if state in ('EXACT_IDENTITY','NOT_AN_IDENTITY'):
        l,r=map(rr.parse,problem.split('=')); a=rr.polynomial(l,variable); b=rr.polynomial(r,variable)
        step('Bilateral expansion','PASS','Exact coefficients, ascending powers; both original sides retained.',{'LHS':list(map(str,a)),'RHS':list(map(str,b))})
        step('Independent exact point check','PASS','Degree bound d: d+1 distinct exact points confirm the identity verdict.',{'degree_bound':primary['degree_bound'],'residuals':primary['point_residuals_at_0_through_d']})
    if state=='ROUTE_ONLY':
        try:
            if named: raise ValueError('named research target requires its dedicated module')
            result=rational_route(problem); state=result['result']; step('Exact rational alternate',('COUNTEREXAMPLE' if 'counterexample' in result else 'NONIDENTITY') if state=='NOT_AN_IDENTITY' else 'PASS','Preserve both sides and original denominator restrictions.',result)
        except ZeroDivisionError as e:
            result={'result':'DOMAIN_ERROR','reason':str(e)}; step('Original domain','DOMAIN_ERROR',str(e),result)
        except (ValueError,SyntaxError,ImportError,RecursionError) as e:
            step('Exact rational alternate','ALTERNATE_ROUTE',str(e)); result={'result':'OPEN','reason':'No applicable exact algebra verifier'}
            if named:
                cmd=[sys.executable,'-I',str(ROOT/'SGM_Seven.py'),'--out',str(out/'diagnostics')]
                if named=='RH': cmd.append('--rh-audit')
                r=subprocess.run(cmd,capture_output=True,text=True,timeout=180); (out/'diagnostics.log').write_text(r.stdout+'\n'+r.stderr,encoding='utf-8')
                if r.returncode==0:
                    raw=json.loads((out/'diagnostics/routes.json').read_text())[named]; step(named+' finite diagnostics','PASS','Reproduce scoped finite controls. RH listed roots are synthetic off-line controls, not zeta zeros. No universal implication is inferred.',raw); result={'result':'OPEN','remaining':raw.get('obligation','problem-specific unrestricted implication')}
                else: step(named+' diagnostics','EXECUTION_ERROR','Inspect diagnostics.log; no mathematical result inferred.')
            step('Unresolved route','OPEN','Retain original target; no change of question to obtain a pass.',result)
    step('Human reproduction','REVIEW_PENDING','HP-01 requires independent paper reproduction; not a computational failure.')
    report={'mainframe':'SGM V2.0','bridge':'1.0.1','input':problem,'steps':steps,'result':result,'status':'REVIEW_PENDING','msc_reference_notice':rr.MSC_REFERENCE_NOTICE,'source_sha256':{p.name:sha(p) for p in [Path(__file__),ROOT/'SGM_Universal.py',ROOT/'SGM_Seven.py',ROOT/'SGM_RH_Audit.py']}}
    write(out/'integration.json',report)
    trace='\n\n'.join(f"{x['step']}. {x['name']} [{x['status']}]\n{x['reason']}\n"+(json.dumps(x['evidence'],ensure_ascii=False) if x['evidence'] is not None else '') for x in steps if x['name'] not in ('Memory trigger','MSC navigation'))
    # Keep local memory retrieval private; no source contents copied into public drafts.
    header=BANNER+'\n\n'+(rr.MSC_REFERENCE_NOTICE+'\n\n' if atlas else ''); question='Theorem / calculation target: '+problem+'\n\n'
    (out/'01_Research_Paper.md').write_text(header+question+'Proof / derivation record\n\n'+trace+'\n\nStatus: REVIEW_PENDING\n',encoding='utf-8')
    (out/'03_Pen_Paper_Protocol.md').write_text(header+question+'HP-01: reproduce each exact transformation and its stated domain.\n\n'+trace+'\n\nStatus: REVIEW_PENDING\n',encoding='utf-8')
    proof={'record_id':'SGM-'+sha(out/'integration.json')[:16],'revision':'1','title':'SGM calculation record','question':problem,'solution':trace,'verification':json.dumps(result,ensure_ascii=False),'ai_assistance':'Deterministic local calculation routes; generated record, not independent theorem certification.','owner_authorized_export':False}
    write(out/'proof_input.json',proof)
    (out/'02_AI_Non_Liability_and_Proof_Hashes.md').write_text(header+'AI/software assistance: finite calculations and recorded transformations. Human reproduction remains pending. Integrity does not establish proof. No blanket legal immunity is asserted.\n\n'+ '\n'.join(sha(p)+'  '+p.name for p in sorted(out.iterdir()) if p.is_file())+'\n\nStatus: REVIEW_PENDING\n',encoding='utf-8')
    print(json.dumps({'result':result,'steps':[{'step':x['name'],'status':x['status']} for x in steps],'status':'REVIEW_PENDING','out':str(out)},ensure_ascii=False,indent=2))
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--problem',required=True); p.add_argument('--out',type=Path); p.add_argument('--memory',type=Path,default=ROOT/'SGM_MEMORY_MANIFEST.json'); p.add_argument('--atlas',type=Path); p.add_argument('--atlas-sha256'); p.add_argument('--variable',default='x'); p.add_argument('--exporter',type=Path); p.add_argument('--templates',type=Path); p.add_argument('--authorize-export',action='store_true'); a=p.parse_args()
    if any((a.exporter,a.templates,a.authorize_export)) and not all((a.exporter,a.templates,a.authorize_export)): p.error('private signed-template export requires exporter, templates and explicit authorization')
    if bool(a.atlas)!=bool(a.atlas_sha256): p.error('atlas and independently retained digest required together')
    out=(a.out or Path.cwd()/'SGM_runs'/uuid.uuid4().hex).resolve()
    execute(a.problem,out,a.memory,a.atlas,a.atlas_sha256,a.variable)
    if a.authorize_export:
        evidence=out/'export_evidence'; evidence.mkdir()
        (evidence/'integration.json').write_bytes((out/'integration.json').read_bytes())
        for source in sorted((out/'diagnostics').glob('*.json')):
            (evidence/source.name).write_bytes(source.read_bytes())
        proof=json.loads((out/'proof_input.json').read_text(encoding='utf-8'))
        proof['owner_authorized_export']=True
        write(out/'authorized_proof_input.json',proof)
        cmd=[sys.executable,'-I',str(a.exporter.resolve()),'--templates',str(a.templates.resolve()),'--proof',str(out/'authorized_proof_input.json'),'--evidence',str(evidence),'--out',str(out/'documents')]
        r=subprocess.run(cmd,capture_output=True,text=True,timeout=360)
        (out/'export.log').write_text(r.stdout+'\n'+r.stderr,encoding='utf-8')
        if r.returncode: raise RuntimeError('Private export did not complete; see export.log. Calculation record preserved.')
        print(r.stdout,end='')

if __name__=='__main__': main()
