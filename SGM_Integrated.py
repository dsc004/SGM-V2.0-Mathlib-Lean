#!/usr/bin/env python3
"""Additive SGM V2.0 coordinator; private export assets are supplied locally.
No changes to the original mathematical modules. Finite checks are not proof certification.
"""
import argparse, hashlib, json, subprocess, sys
from pathlib import Path


def main():
    # New calculation inputs enter the additive full-throttle coordinator.
    if any(a == '--problem' or a.startswith('--problem=') for a in sys.argv[1:]):
        command = [sys.executable, '-I', str(Path(__file__).resolve().with_name('SGM_FullThrottle.py')), *sys.argv[1:]]
        raise SystemExit(subprocess.run(command).returncode)
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--manuscripts',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--exporter',type=Path,required=True)
    p.add_argument('--templates',type=Path,required=True)
    p.add_argument('--proof',type=Path,required=True)
    p.add_argument('--atlas',type=Path)
    p.add_argument('--atlas-sha256')
    p.add_argument('--lean',action='store_true')
    a=p.parse_args()
    if bool(a.atlas)!=bool(a.atlas_sha256): p.error('atlas and independently retained SHA-256 are both required')
    root=Path(__file__).resolve().parent
    out=a.out.resolve(); out.mkdir(parents=True,exist_ok=False)
    evidence=out/'evidence'; evidence.mkdir()
    checks={}
    def run(name,*args):
        cmd=[sys.executable,'-I',*map(str,args)]
        result=subprocess.run(cmd,cwd=root,capture_output=True)
        (evidence/(name+'.log')).write_bytes(result.stdout+b'\n--- STDERR ---\n'+result.stderr)
        checks[name]={'exit_code':result.returncode,'scope':'software execution only'}
        if result.returncode: raise RuntimeError(name+' failed; see evidence log')
        return result.stdout
    try:
        cmd=[root/'SGM_Seven.py','--manuscripts',a.manuscripts.resolve(),'--out',evidence,'--rh-audit']
        if a.lean: cmd.append('--lean')
        run('seven',*cmd)
        run('route',root/'SGM_Route.py','self-test')
        run('universal',root/'SGM_Universal.py','self-test')
        graph=run('graph',root/'examples/verify_graph.py',root/'examples/graph_input.json')
        (evidence/'graph.json').write_bytes(graph)
        if json.loads(graph)['report']['verification']!='PASS': raise RuntimeError('graph control mismatch')
        if a.atlas:
            run('atlas',root/'SGM_Universal.py','route','--atlas',a.atlas.resolve(),'--sha256',a.atlas_sha256,'--problem','Riemann zeta functions','--context','11M06','--out',evidence/'atlas_report.json')
        else: checks['atlas']={'status':'NOT_RUN','reason':'authenticated local atlas not supplied'}
        checks['lean']={'status':'REQUESTED_AND_COMPLETED' if a.lean else 'NOT_RUN'}
        if (root/'bridge_v1_0_1.py').is_file(): run('bridge',root/'bridge_v1_0_1.py')
        else: checks['bridge']={'status':'NOT_RUN','reason':'private bridge not supplied'}
        sources=[root/x for x in ('SGM_Integrated.py','SGM_Seven.py','SGM_RH_Audit.py','SGM_Route.py','SGM_Universal.py','examples/verify_graph.py','examples/graph_input.json','bridge_v1_0_1.py')]
        source_hashes={str(s.relative_to(root)):hashlib.sha256(s.read_bytes()).hexdigest() for s in sources if s.is_file()}
        checks['source_sha256']=source_hashes
        checks['status']='REVIEW_PENDING'
        (evidence/'integration.json').write_text(json.dumps(checks,indent=2,sort_keys=True)+'\n',encoding='utf-8')
        run('export',a.exporter.resolve(),'--templates',a.templates.resolve(),'--proof',a.proof.resolve(),'--evidence',evidence,'--out',out/'outputs')
        print('Integrated finite checks and three-output export completed; REVIEW_PENDING.')
    except Exception:
        (out/'INCOMPLETE.txt').write_text('Integration stopped; inspect logs. Do not treat partial artifacts as a release.\n')
        raise

if __name__=='__main__': main()
