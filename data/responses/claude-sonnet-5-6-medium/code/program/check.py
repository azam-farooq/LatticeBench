# independent consistency checks of solve.py (not needed to produce the answers)
import itertools, numpy as np
from solve import *

def supercell(X,struts,smap,m=2):
    cells=list(itertools.product(range(m),repeat=3)); ci={c:k for k,c in enumerate(cells)}; n=len(X)
    Y=np.array([(X[i]+np.array(c))/m for c in cells for i in range(n)])
    S=[];origin=[]
    for c in cells:
        for k,(i,j,s) in enumerate(struts):
            t=np.array(c)+s
            S.append((ci[c]*n+i, ci[tuple(int(v)%m for v in t)]*n+j, tuple(int(v)//m for v in t))); origin.append(k)
    return Y,S,origin

def split(X,struts):
    """put an extra welded node in the middle of every strut (beam theory: no change)"""
    Y=list(X);S=[]
    for i,j,s in struts:
        d=vec(X,(i,j,s)); p=X[i]+d/2; sh=np.floor(p); k=len(Y); Y.append(p-sh); sh=sh.astype(int)
        S.append((i,k,tuple(sh))); S.append((k,j,tuple(np.array(s)-sh)))
    return np.array(Y),S

worst={}
def note(name,v): worst[name]=max(worst.get(name,0),float(v))

# analytic case: simple cubic, E = rho/3 along [001]
sc=[(0,0,(1,0,0)),(0,0,(0,1,0)),(0,0,(0,0,1))]
note('simple cubic E vs rho/3',abs(props(np.zeros((1,3)),sc,'z')[2]/(0.01/3)-1))

for src in ('lattices.md','numbers.md'):
    for L in parse(src):
        X,struts,where,smap,_=build(L)
        C,scale,E,nu=props(X,struts,L['axis']); share=removal(X,struts,smap,L)
        # same results after splitting every strut
        Y,S=split(X,struts); E2,nu2=props(Y,S,L['axis'])[2:]
        note('split struts: E rel',abs(E2/E-1)); note('split struts: nu',abs(nu2-nu))
        # elastic tensor invariant under the symmetry operations found
        for R in symmetry(X,struts):
            T=np.array([[np.sum((R@A@R.T)*B) for A in BASIS] for B in BASIS])
            note('symmetry invariance of C',np.abs(T@C@T.T-C).max()/scale)
        # 2x2x2 supercell (small lattices only)
        if len(X)<=12:
            Y,S,origin=supercell(X,struts,smap)
            E3,nu3=props(Y,S,L['axis'])[2:]
            note('supercell: E rel',abs(E3/E-1)); note('supercell: nu',abs(nu3-nu))
            r=radius(X,struts,0.01)
            rest=[e for e,k in zip(S,origin) if k!=smap[L['strut']]]
            E4=young(stiffness(Y,rest,0.01,r=r/2),np.eye(3)['xyz'.index(L['axis'])],scale)[0]
            note('supercell: share (points)',abs(100*E4/E3-share))
        if src=='lattices.md':
            # exponent at much lower densities
            e=[props(X,struts,L['axis'],rho)[2] for rho in (1e-5,1e-6)]
            ex=np.log10(e[0]/e[1]); note('exponent distance from 1 or 2',min(abs(ex-1),abs(ex-2)))
            sh=removal(X,struts,smap,L)
            print(L['id'],'removal %.2f'%sh,'networks',networks(len(X),struts),'exp %.3f'%ex)
for k,v in worst.items(): print(f'{k}: {v:.2e}')
