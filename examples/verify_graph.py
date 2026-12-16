#!/usr/bin/env python3
"""SGM V2.0 / RR-03 demonstration: exact finite graph tree count."""
import hashlib, itertools, json, sys
from pathlib import Path

def canon(x):
    return json.dumps(x, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode('utf-8')

def sha(b):
    return hashlib.sha256(b).hexdigest()

def determinant(a):
    n=len(a)
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))*product(a[i][p[i]] for i in range(n)) for p in itertools.permutations(range(n)))

def product(xs):
    out=1
    for x in xs: out*=x
    return out

def main():
    raw=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    if set(raw)!={'n','edges'}: raise ValueError('expected n and edges')
    n=raw['n']
    if type(n) is not int or not 2<=n<=7: raise ValueError('finite demo supports 2..7 vertices')
    edges=[]
    for e in raw['edges']:
        if not isinstance(e,list) or len(e)!=2 or any(type(x) is not int or not 0<=x<n for x in e) or e[0]==e[1]: raise ValueError('invalid edge')
        edges.append(tuple(sorted(e)))
    if len(set(edges))!=len(edges): raise ValueError('duplicate edge')
    edges=sorted(edges)
    inp={'n':n,'edges':edges}
    L=[[0]*n for _ in range(n)]
    for a,b in edges:
        L[a][a]+=1; L[b][b]+=1; L[a][b]-=1; L[b][a]-=1
    cofactor=[r[:-1] for r in L[:-1]]
    count=determinant(cofactor)
    enumerated=0
    for subset in itertools.combinations(edges,n-1):
        seen={0}
        for _ in range(n):
            for a,b in subset:
                if a in seen or b in seen: seen.update((a,b))
        enumerated+=int(len(seen)==n)
    report={'problem_id':'GRAPH-TREE-01','input_sha256':sha(canon(inp)), 'script_sha256':sha(Path(__file__).read_bytes()),'laplacian_minor':cofactor,'determinant':count,'enumeration':enumerated,'absolute_residual':abs(count-enumerated),'upper_bound':len(list(itertools.combinations(edges,n-1))), 'verification':'PASS' if count==enumerated else 'FAIL','status':'REVIEW_PENDING'}
    print(canon({'report':report,'verification_sha256':sha(canon(report))}).decode())
if __name__=='__main__': main()
