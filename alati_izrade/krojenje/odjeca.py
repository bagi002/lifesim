"""Alat za odjecu: sijecenje, rebrasti porubi, dugmad."""
from glb import *;from scipy.spatial import cKDTree
def rezi(m,f):                               # odsijeci sve gdje je f<0, tacno po liniji; vraca i rub
    P=m['POSITION'].astype(float);v=f(P);I=m['I'];A={k:[m[k].astype(float)] for k in('POSITION','TEXCOORD_0')};n=len(P);W=np.zeros((n,0));J,w=m['JOINTS_0'].astype(int),m['WEIGHTS_0'].astype(float)
    D=np.zeros((n,80));[np.add.at(D,(np.arange(n),J[:,k]),w[:,k]) for k in range(4)];nP,nU,nD=list(P),list(m['TEXCOORD_0'].astype(float)),list(D);nov={};T=[];rub=[]
    def sr(a,b):
        k=(min(a,b),max(a,b))
        if k not in nov: a_,b_=k;t=v[a_]/(v[a_]-v[b_]);nov[k]=len(nP);nP.append(P[a_]+(P[b_]-P[a_])*t);nU.append(nU[a_]+(nU[b_]-nU[a_])*t);nD.append(D[a_]*(1-t)+D[b_]*t)
        return nov[k]
    for t in I:
        s=v[t]>=0;c=s.sum()
        if c==3: T.append(t)
        elif c==1: k=int(np.argmax(s));a,b,d=t[k],t[(k+1)%3],t[(k+2)%3];x,y=sr(a,b),sr(a,d);T.append([a,x,y]);rub.append((x,y))
        elif c==2: k=int(np.argmin(s));a,b,d=t[k],t[(k+1)%3],t[(k+2)%3];x,y=sr(a,b),sr(a,d);T+=[[x,b,d],[x,d,y]];rub.append((y,x))
    r=dict(m);return spakuj(r,np.array(nP),np.array(nU),np.array(nD),np.array(T)),(np.array(nP),np.array(nD),rub)
def gust_D(m): n=len(m['POSITION']);D=np.zeros((n,80));J,w=m['JOINTS_0'].astype(int),m['WEIGHTS_0'].astype(float);[np.add.at(D,(np.arange(n),J[:,k]),w[:,k]) for k in range(4)];return D      # tezine kostiju kao puna tabela
def tez(D): J=np.argsort(-D,1)[:,:4];w=np.take_along_axis(D,J,1);return J,w/(w.sum(1,keepdims=True)+1e-12)
def spakuj(m,P,U,D,T):
    k=np.unique(T);q=np.full(len(P),-1);q[k]=np.arange(len(k));J,w=tez(D[k]);r=dict(POSITION=P[k],TEXCOORD_0=U[k],JOINTS_0=J,WEIGHTS_0=w,I=q[T],T={},mat=m['mat']);r['NORMAL']=glatke(r['POSITION'],r['I']);return r
def lanci(P,rub):                            # rubne ivice u neprekidne linije, preko savova
    _,inv=np.unique(np.round(P*5e3).astype(int),axis=0,return_inverse=True);inv=inv.ravel();S={};rep={}
    for a,b in rub:
        if inv[a]==inv[b]: continue
        S.setdefault(inv[a],set()).add(inv[b]);S.setdefault(inv[b],set()).add(inv[a]);rep[inv[a]]=a;rep[inv[b]]=b
    O=[];vid=set()
    for s in sorted(S,key=lambda q:len(S[q])):
        if s in vid: continue
        L=[s];vid.add(s)
        while True:
            n=[q for q in S[L[-1]] if q not in vid]
            if not n: break
            L.append(n[0]);vid.add(n[0])
        O.append([rep[q] for q in L]+([rep[L[0]]] if L[0] in S[L[-1]] and len(L)>3 else []))
    return sorted(O,key=len,reverse=True)
def traka(m,E,D,L,f,sir,uz,deb,uvf,korak=.006,glat=6):
    """Porub: traka po rubu L. sir: koliko ide preko tkanine, uz: koliko viri u otvor."""
    p=E[L];w=D[L];s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];n=max(4,int(s[-1]/korak));q=np.linspace(0,s[-1],n);p=np.stack([np.interp(q,s,p[:,i]) for i in range(3)],1);w=np.stack([np.interp(q,s,w[:,i]) for i in range(w.shape[1])],1)
    zat=np.linalg.norm(E[L[0]]-E[L[-1]])<.004
    for _ in range(glat):
        c=p.copy();p[1:-1]=.5*c[1:-1]+.25*(c[:-2]+c[2:])
        if zat: p[0]=p[-1]=.5*c[0]+.25*(c[1]+c[-2])
    t=np.gradient(p,axis=0)
    if zat: t[0]=t[-1]=p[1]-p[-2]
    t/=np.linalg.norm(t,axis=1,keepdims=True);kd=cKDTree(m['POSITION']);d,i=kd.query(p,k=6);N=m['NORMAL'][i].mean(1);N/=np.linalg.norm(N,axis=1,keepdims=True)
    for _ in range(4): N[1:-1]=.5*N[1:-1]+.25*(N[:-2]+N[2:])
    N/=np.linalg.norm(N,axis=1,keepdims=True);a=np.cross(t,N);e=1e-3;zn=np.sign((f(p+a*.006)-f(p-a*.006)).mean());a*=zn
    R=[(-uz,-deb*.4,0),(-uz-deb*.35,deb*.3,.03),(-uz,deb,.08),(sir*.5-uz*.5,deb*1.25,.5),(sir,deb*.9,.93),(sir+.0008,-.001,1)];nR=len(R);P=[];U=[];W=[]
    for u,h,v in R:
        q_=p+a*u
        if u>.004:                           # prati povrsinu tkanine
            d,i=kd.query(q_,k=4);b=m['POSITION'][i].mean(1);nn=m['NORMAL'][i].mean(1);nn/=np.linalg.norm(nn,axis=1,keepdims=True);q_=q_+nn*(((b-q_)*nn).sum(1,keepdims=True));
            for _ in range(3): q_[1:-1]=.5*q_[1:-1]+.25*(q_[:-2]+q_[2:])
            q_=q_+nn*h
        else: q_=q_+N*h
        P.append(q_);U.append(uvf(q,np.full(n,v)));W.append(w)
    P=np.concatenate(P);T=[]
    for r in range(nR-1):
        for k in range(n-1): x=r*n+k;T+=[[x,x+1,x+n],[x+1,x+n+1,x+n]]
    T=np.array(T);G=normale(P,T);
    if (G[2*n:3*n]*N).sum()<0: T=T[:,::-1]
    r=spakuj(m,P,np.concatenate(U),np.concatenate(W),T);return r,(p,a,N,w)
def spoji(*L):
    o=0;R={k:[] for k in('POSITION','NORMAL','TEXCOORD_0','JOINTS_0','WEIGHTS_0','I')}
    for m in L:
        for k in R: R[k].append(m[k]+(o if k=='I' else 0))
        o+=len(m['POSITION'])
    r={k:np.concatenate(v) for k,v in R.items()};r['T']={};r['mat']=L[0]['mat'];return r
def dugme(m,p,N,t,w,r,uv,n=12):
    b=np.cross(N,t);a=np.linspace(0,2*np.pi,n,endpoint=False);k=np.c_[np.cos(a),np.sin(a)];kr=lambda R,h:p+(k[:,:1]*t+k[:,1:]*b)*R+N*h;P=np.r_[kr(r,0),kr(r,.0024),kr(r*.8,.0032),kr(r*.62,.0022),[p+N*.0022]];T=[]
    for q in range(3):
        for i in range(n): j=(i+1)%n;T+=[[q*n+i,q*n+j,q*n+n+i],[q*n+j,q*n+n+j,q*n+n+i]]
    T+=[[3*n+i,3*n+(i+1)%n,4*n] for i in range(n)];return spakuj(m,P,np.tile(uv,(len(P),1)),np.tile(w,(len(P),1)),np.array(T))
