import re, json, itertools
import numpy as np
from scipy.linalg import eigh

def parse(path):
    out=[]
    for block in open(path).read().split('\n### Lattice ')[1:]:
        L={'id':block.split()[0]}
        m=re.search(r'a = ([\d.]+) \w+, r = ([\d.]+)',block); L['a'],L['r']=float(m[1]),float(m[2])
        pts={k:np.array([float(x),float(y),float(z)]) for k,x,y,z in re.findall(r'(P\d+) \(([-\d.]+), ([-\d.]+), ([-\d.]+)\)',block)}
        L['pts']=pts
        L['struts']={k:(p,q) for k,p,q in re.findall(r'(S\d+) (P\d+)-(P\d+)',block)}
        for key,pat in [('node',r'Marked node: (P\d+)'),('axis',r'Load axis: (\w)'),('strut',r'Marked strut: (S\d+)')]:
            m=re.search(pat,block); L[key]=m[1] if m else None
        L['dirs']={k:np.array([int(t) for t in v.split()],float) for k,v in re.findall(r'\b([A-D]) \[([-\d ]+)\]',block)}
        out.append(L)
    return out

Q=10**6   # fractional coordinates as integers
def wrap(f):
    g=[int(round(v*Q)) for v in f]
    return tuple(v%Q for v in g), tuple(v//Q for v in g)

def canon(i,j,s):
    return min((i,j,tuple(s)),(j,i,tuple(-v for v in s)))

def build(L):
    a=L['a']; nodes=[]; idx={}; where={}
    for k,p in L['pts'].items():
        key,sh=wrap(p/a)
        if key not in idx: idx[key]=len(nodes); nodes.append(key)
        where[k]=(idx[key],np.array(sh))
    struts=[]; seen={}; smap={}
    for k,(p,q) in L['struts'].items():
        (i,si),(j,sj)=where[p],where[q]
        c=canon(i,j,sj-si)
        if c not in seen: seen[c]=len(struts); struts.append(c)
        smap[k]=seen[c]
    X=np.array(nodes,float)/Q
    return X,struts,where,smap,idx

def vec(X,e): return X[e[1]]+np.array(e[2])-X[e[0]]

def geometry_warnings(X,struts):
    w=[]
    segs=[(X[e[0]],X[e[0]]+vec(X,e)) for e in struts]
    shifts=[np.array(s) for s in itertools.product((-2,-1,0,1,2),repeat=3)]
    for n,(p,q) in enumerate(segs):
        d=q-p
        for x in X:
            for s in shifts:
                t=np.dot(x+s-p,d)/np.dot(d,d)
                if 1e-6<t<1-1e-6 and np.linalg.norm(p+t*d-x-s)<1e-5: w.append(('node on strut',n))
    P=np.array([s[0] for s in segs]); D=np.array([s[1]-s[0] for s in segs])
    for s in shifts:
        for n in range(len(segs)):
            d1=D[n]; d2=D; r=P[n]-(P+s)
            A=d1@d1; E=(d2*d2).sum(1); B=d2@d1; C=r@d1; F=(d2*r).sum(1); den=A*E-B*B
            ok=den>1e-9
            t=np.where(ok,(B*F-C*E)/np.where(ok,den,1),-1); u=np.where(ok,(A*F-B*C)/np.where(ok,den,1),-1)
            dist=np.linalg.norm(r+t[:,None]*d1-u[:,None]*d2,axis=1)
            for m in np.where(ok&(t>1e-6)&(t<1-1e-6)&(u>1e-6)&(u<1-1e-6)&(dist<1e-5))[0]: w.append(('crossing',n,int(m)))
    return w

# ---------- topology ----------
def networks(n,struts):
    adj=[[] for _ in range(n)]
    for i,j,s in struts:
        adj[i].append((j,np.array(s))); adj[j].append((i,-np.array(s)))
    pot={}; total=0
    for st in range(n):
        if st in pot or not adj[st]: continue
        pot[st]=np.zeros(3,int); stack=[st]; cyc=[]
        while stack:
            i=stack.pop()
            for j,s in adj[i]:
                t=pot[i]+s
                if j not in pot: pot[j]=t; stack.append(j)
                elif any(t-pot[j]): cyc.append(tuple(int(v) for v in t-pot[j]))
        cyc=list(set(cyc))
        # index of the translation lattice = gcd of all 3x3 minors
        M=np.array(cyc) if cyc else np.zeros((0,3),int)
        basis=hnf(M)
        if len(basis)<3: return float('inf')
        total+=abs(int(round(np.linalg.det(np.array(basis,float)))))
    return total

def hnf(M):
    rows=[[int(v) for v in r] for r in M]; basis=[]
    for c in range(3):
        while True:
            nz=[r for r in rows if r[c]]
            if len(nz)<=1: break
            p=min(nz,key=lambda r:abs(r[c]))
            for r in nz:
                if r is not p:
                    f=r[c]//p[c]
                    for k in range(3): r[k]-=f*p[k]
        nz=[r for r in rows if r[c]]
        if nz:
            basis.append(nz[0]); rows.remove(nz[0])
    return basis

def symmetry(X,struts):
    keys=[tuple(int(round(v*Q))%Q for v in x) for x in X]; idx={k:i for i,k in enumerate(keys)}
    S={canon(*e) for e in struts}; ops=[]
    for perm in itertools.permutations(range(3)):
        for sg in itertools.product((1,-1),repeat=3):
            R=np.zeros((3,3),int)
            for r in range(3): R[r,perm[r]]=sg[r]
            for k in range(len(X)):
                t=X[k]-R@X[0]
                im=[]
                for x in X:
                    key,sh=wrap(R@x+t)
                    if key not in idx: break
                    im.append((idx[key],np.array(sh)))
                else:
                    if all(canon(im[i][0],im[j][0],im[j][1]+R@np.array(s)-im[i][1]) in S for i,j,s in struts):
                        ops.append(R); break
    return ops

# ---------- pin-jointed rigidity ----------
def rank(M):
    if M.size==0: return 0
    s=np.linalg.svd(M,compute_uv=False)
    return int((s>1e-8*max(s[0],1)).sum())

def strainvecs():
    B=[]
    for i,j in [(0,0),(1,1),(2,2),(1,2),(0,2),(0,1)]:
        E=np.zeros((3,3)); E[i,j]+=1 if i==j else 2**-.5; E[j,i]+=0 if i==j else 2**-.5
        B.append(E)
    return B
BASIS=strainvecs()   # orthonormal (Mandel) basis

def pinjoint(X,struts):
    n=len(X); C=np.zeros((len(struts),3*n)); B=np.zeros((len(struts),6))
    for k,e in enumerate(struts):
        d=vec(X,e); u=d/np.linalg.norm(d)
        C[k,3*e[1]:3*e[1]+3]+=u; C[k,3*e[0]:3*e[0]+3]-=u
        B[k]=[u@E@d for E in BASIS]
    rc=rank(C)
    return 3*n-rc-3, 'yes' if rank(np.hstack([C,B]))-rc==6 else 'no'

# ---------- welded beam homogenisation ----------
def beam(d,r,nu,shear):
    l=np.linalg.norm(d); E=1.0; G=E/(2*(1+nu))
    A=np.pi*r*r; I=np.pi*r**4/4; J=2*I
    kap=6*(1+nu)/(7+6*nu)
    phi=12*E*I/(kap*G*A*l*l) if shear else 0.0
    k=np.zeros((12,12))
    def add(ix,m):
        for a_,i in enumerate(ix):
            for b_,j in enumerate(ix): k[i,j]+=m[a_][b_]
    add([0,6],E*A/l*np.array([[1,-1],[-1,1]]))
    add([3,9],G*J/l*np.array([[1,-1],[-1,1]]))
    c=E*I/(l**3*(1+phi))
    m=c*np.array([[12,6*l,-12,6*l],[6*l,(4+phi)*l*l,-6*l,(2-phi)*l*l],[-12,-6*l,12,-6*l],[6*l,(2-phi)*l*l,-6*l,(4+phi)*l*l]])
    add([1,5,7,11],m)
    S=np.diag([1,-1,1,-1]); add([2,4,8,10],S@m@S)
    ex=d/l; h=np.array([0,0,1.]) if abs(ex[2])<0.9 else np.array([1.,0,0])
    ey=np.cross(h,ex); ey/=np.linalg.norm(ey); R=np.array([ex,ey,np.cross(ex,ey)])
    T=np.zeros((12,12))
    for q in range(4): T[3*q:3*q+3,3*q:3*q+3]=R
    return T.T@k@T

def stiffness(X,struts,rho,a=1.0,nu=0.3,shear=True,r=None):
    """6x6 effective stiffness (Mandel), solid E=1, cell edge 1"""
    n=len(X)
    if r is None: r=radius(X,struts,rho)
    N=6*n+6; K=np.zeros((N,N))
    for e in struts:
        d=vec(X,e); k=beam(d,r,nu,shear)
        T=np.zeros((12,N))
        i,j=e[0],e[1]
        for q in range(6): T[q,6*i+q]+=1; T[6+q,6*j+q]+=1
        for m,E in enumerate(BASIS): T[6:9,6*n+m]=E@d
        nz=np.nonzero(T.any(0))[0]; Tn=T[:,nz]
        K[np.ix_(nz,nz)]+=Tn.T@k@Tn
    Kuu=K[:6*n,:6*n]; Kue=K[:6*n,6*n:]; Kee=K[6*n:,6*n:]
    # Jacobi scaling, then pseudo-inverse (rigid translations, isolated nodes)
    dg=np.sqrt(np.where(np.diag(Kuu)>0,np.diag(Kuu),1))
    w,V=eigh(Kuu/np.outer(dg,dg))
    keep=w>1e-11
    Y=V[:,keep].T@(Kue/dg[:,None])
    C=Kee-Y.T@(Y/w[keep,None])
    return (C+C.T)/2

def radius(X,struts,rho):
    return np.sqrt(rho/(np.pi*sum(np.linalg.norm(vec(X,e)) for e in struts)))

def mandel(n):
    n=n/np.linalg.norm(n); N=np.outer(n,n)
    return np.array([(N*E).sum() for E in BASIS])

def young(C,n,scale):
    """returns E along n and the strain for unit uniaxial stress (scale = reference stiffness)"""
    w,V=np.linalg.eigh(C); s=mandel(n); c=V.T@s
    zero=w<1e-9*scale
    if np.linalg.norm(c[zero])>1e-6: return 0.0,None
    eps=V[:,~zero]@(c[~zero]/w[~zero])
    return 1/(s@eps), eps

def props(X,struts,axis,rho=0.01,**kw):
    C=stiffness(X,struts,rho,**kw); sc=np.linalg.eigvalsh(C)[-1]
    ax='xyz'.index(axis); n=np.eye(3)[ax]; m=np.eye(3)[(ax+1)%3]
    E,eps=young(C,n,sc)
    nu=-(mandel(m)@eps)/(mandel(n)@eps) if eps is not None else 0.0
    return C,sc,E,nu

def removal(X,struts,smap,L,rho=0.01,**kw):
    r=radius(X,struts,rho)
    rest=[e for k,e in enumerate(struts) if k!=smap[L['strut']]]
    C0,sc,E0,_=props(X,struts,L['axis'],rho,**kw)
    C1=stiffness(X,rest,rho,r=r,**kw)
    E1,_=young(C1,np.eye(3)['xyz'.index(L['axis'])],sc)
    return 100*E1/E0

def exponent(X,struts,axis):
    E=[props(X,struts,axis,rho)[2] for rho in (1e-4,1e-5)]
    return np.log10(E[0]/E[1])

# ---------- answers ----------
def lattice_answers(L,log):
    X,struts,where,smap,_=build(L)
    n,b=len(X),len(struts)
    i=where[L['node']][0]
    coord=sum((e[0]==i)+(e[1]==i) for e in struts)
    dens=100*np.pi*(L['r']/L['a'])**2*sum(np.linalg.norm(vec(X,e)) for e in struts)
    ops=symmetry(X,struts)
    mech,rigid=pinjoint(X,struts)
    ex=exponent(X,struts,L['axis']); nexp=1 if ex<1.5 else 2
    C,sc,E0,nu=props(X,struts,L['axis'])
    Ed={k:young(C,v,sc)[0] for k,v in L['dirs'].items()}
    spread=max(Ed.values())/min(Ed.values())
    best=max(Ed,key=Ed.get)
    srt=sorted(Ed.values())
    stiff='E' if spread<=1.1 else best
    share=removal(X,struts,smap,L)
    rem='A' if share>95 else 'B' if share>=50 else 'C' if share>=10 else 'D'
    # confidence
    conf=[99,99,99,99,99,99,99,98,98,97,97,97]
    if abs(ex-nexp)>0.1: conf[9]=75
    if stiff=='E':
        if spread>1.06: conf[10]=80
    else:
        if spread<1.16: conf[10]=80
        if srt[-1]/srt[-2]<1.03: conf[10]=min(conf[10],70)
    gap=min(abs(share-t) for t in (10,50,95))
    if gap<3: conf[11]=93 if gap>1 else 75
    log.append(dict(id=L['id'],w=len(geometry_warnings(X,struts)),ex=round(float(ex),3),E=E0,dirs={k:float(f'{v:.4g}') for k,v in Ed.items()},spread=round(float(spread),3),share=round(float(share),2),mech=mech))
    return [n,b,coord,round(float(dens),4),networks(n,struts),len(ops),b-3*n+3,mech,rigid,nexp,stiff,rem],conf

def number_answers(L,log):
    X,struts,where,smap,_=build(L)
    C,sc,E,nu=props(X,struts,L['axis'])
    share=removal(X,struts,smap,L)
    # sensitivity to the beam model (Euler-Bernoulli instead of Timoshenko)
    E2=props(X,struts,L['axis'],shear=False)[2]; nu2=props(X,struts,L['axis'],shear=False)[3]
    share2=removal(X,struts,smap,L,shear=False)
    conf=[95 if abs(E2/E-1)<0.03 else 80, 95 if abs(nu2-nu)<0.015 else 75, 95 if abs(share2-share)<1.5 else 75]
    log.append(dict(id=L['id'],w=len(geometry_warnings(X,struts)),E=E*1e6,EB=E2*1e6,nu=nu,nuEB=nu2,share=share,shareEB=share2))
    return [float(f'{E*1e6:.5g}'),round(float(nu),4),round(float(share),2)],conf

def main():
    for src,fn,out in [('lattices.md',lattice_answers,'answers_lattices.jsonl'),('numbers.md',number_answers,'answers_numbers.jsonl')]:
        log=[]
        with open(out,'w') as f:
            for L in parse(src):
                ans,conf=fn(L,log)
                f.write(json.dumps({'id':L['id'],'ans':ans,'conf':conf})+'\n')
        for d in log: print(d)

if __name__=='__main__': main()
