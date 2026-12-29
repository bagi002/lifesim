"""Citanje i pisanje .glb likova."""
import json,struct,numpy as np
CT={5126:'<f4',5123:'<u2',5125:'<u4',5122:'<i2',5121:'u1',5120:'i1'};NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
class Glb:
    def __init__(s,f):
        d=open(f,'rb').read();n=struct.unpack('<I',d[12:16])[0];s.j=json.loads(d[20:20+n]);s.b=d[28+n:]
        s.nod={x.get('name'):x for x in s.j['nodes']};s.slike={}
        for i in s.j['images']: v=s.j['bufferViews'][i['bufferView']];s.slike[i['name']]=s.b[v.get('byteOffset',0):][:v['byteLength']]
        s.M={}
        for m in s.j['meshes']:
            p=m['primitives'][0];q={k:s.acc(i) for k,i in p['attributes'].items()};q['I']=s.acc(p['indices']).reshape(-1,3).astype(int)
            T=(m.get('extras')or{}).get('targetNames') or [];q['T']={t:s.acc(x['POSITION']).astype(float) for t,x in zip(T,p.get('targets',[]))};q['mat']=s.j['materials'][p['material']];s.M[m['name']]=q
        k=s.j['skins'][0];s.zgl=[s.j['nodes'][i]['name'] for i in k['joints']];s.ibm=s.acc(k['inverseBindMatrices'])
    def acc(s,i):
        a=s.j['accessors'][i];c=NC[a['type']];t=CT[a['componentType']]
        if 'bufferView' in a:
            v=s.j['bufferViews'][a['bufferView']];w=np.dtype(t).itemsize*c;st=v.get('byteStride') or w;o=v.get('byteOffset',0)+a.get('byteOffset',0);r=np.frombuffer(s.b,'u1',st*(a['count']-1)+w,o)
            r=np.lib.stride_tricks.as_strided(r,(a['count'],w),(st,1)).copy().view(t).reshape(a['count'],c)
        else: r=np.zeros((a['count'],c),t)
        if 'sparse' in a:
            r=r.copy();q=a['sparse'];x=s.j['bufferViews'][q['indices']['bufferView']];ii=np.frombuffer(s.b,CT[q['indices']['componentType']],q['count'],x.get('byteOffset',0)+q['indices'].get('byteOffset',0));x=s.j['bufferViews'][q['values']['bufferView']];r[ii]=np.frombuffer(s.b,t,q['count']*c,x.get('byteOffset',0)+q['values'].get('byteOffset',0)).reshape(-1,c)
        if a.get('normalized'): r=r.astype('f4')/np.iinfo(t).max
        return r[:,0] if c==1 else r
    def svijet(s):
        par={};[par.__setitem__(c,i) for i,n in enumerate(s.j['nodes']) for c in n.get('children',[])];W={}
        for i,n in enumerate(s.j['nodes']):
            p=np.zeros(3);k=i
            while k is not None: p+=np.array(s.j['nodes'][k].get('translation',[0,0,0]));k=par.get(k)
            W[n.get('name')]=p
        return W
def normale(P,I):
    n=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);N=np.zeros_like(P);[np.add.at(N,I[:,k],n) for k in range(3)];return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
def glatke(P,I,Pr=None):                    # normale preko savova: isto mjesto, ista normala
    k=np.round((P if Pr is None else Pr)*1e5).astype(int);_,inv=np.unique(k,axis=0,return_inverse=True);inv=inv.ravel();n=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);N=np.zeros((inv.max()+1,3));[np.add.at(N,inv[I[:,k]],n) for k in range(3)];N=N[inv];return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
def pisi(f,g,M,slike,ibm,extra=None):
    """M: ime -> dict(POSITION,NORMAL,TEXCOORD_0,JOINTS_0,WEIGHTS_0,I,T,mat{baza boja, tekstura, alphaMode..})"""
    j=dict(asset=dict(version='2.0',generator='mama.py',extras=extra or {}),scene=0,scenes=[],nodes=[],meshes=[],materials=[],textures=[],images=[],samplers=[dict(magFilter=9729,minFilter=9987,wrapS=10497,wrapT=10497)],skins=[],accessors=[],bufferViews=[],buffers=[]);B=bytearray()
    def bv(x,t=None):
        while len(B)%4: B.append(0)
        o=len(B);B.extend(x);v=dict(buffer=0,byteOffset=o,byteLength=len(x));t and v.update(target=t);j['bufferViews'].append(v);return len(j['bufferViews'])-1
    def ac(a,t,ty,tgt=None,mm=False,norm=False):
        a=np.ascontiguousarray(a,t);q=dict(bufferView=bv(a.tobytes(),tgt),componentType={v:k for k,v in CT.items()}[t],count=len(a),type=ty);norm and q.update(normalized=True)
        if mm: q.update(min=a.min(0).tolist(),max=a.max(0).tolist())
        j['accessors'].append(q);return len(j['accessors'])-1
    kosti=[dict(n) for n in g.j['nodes'] if 'mesh' not in n];ime={n['name']:i for i,n in enumerate(kosti)};stari=[n.get('name') for n in g.j['nodes']]
    for n in kosti:
        if 'children' in n: n['children']=[ime[stari[c]] for c in n['children'] if stari[c] in ime]; 
        if not n.get('children'): n.pop('children',None)
    j['nodes']=kosti;dj={c for n in kosti for c in n.get('children',[])};kor=[i for i in range(len(kosti)) if i not in dj];j['skins'].append(dict(joints=[ime[z] for z in g.zgl],inverseBindMatrices=ac(ibm,'<f4','MAT4')));ti={}
    def tex(n):
        if n not in ti: x=slike[n];j['images'].append(dict(name=n,mimeType='image/png' if x[:4]==b'\x89PNG' else 'image/webp' if x[:4]==b'RIFF' else 'image/jpeg',bufferView=bv(x)));j['textures'].append(dict(sampler=0,source=len(j['images'])-1));ti[n]=len(j['textures'])-1
        return ti[n]
    for n,m in M.items():
        a=dict(POSITION=ac(m['POSITION'],'<f4','VEC3',34962,True),NORMAL=ac(m['NORMAL'],'<f4','VEC3',34962),JOINTS_0=ac(m['JOINTS_0'],'<u2','VEC4',34962),WEIGHTS_0=ac(m['WEIGHTS_0'],'<f4','VEC4',34962),TEXCOORD_0=ac(m['TEXCOORD_0'],'<f4','VEC2',34962))
        if m.get('USTA') is not None: a['_USTA']=ac(m['USTA'],'<f4','SCALAR',34962)
        p=dict(attributes=a,indices=ac(m['I'].reshape(-1),'<u2' if len(m['POSITION'])<65535 else '<u4','SCALAR',34963));q=dict(name=n,primitives=[p])
        if m.get('T'): p['targets']=[dict(POSITION=ac(t,'<f4','VEC3',34962,True)) for t in m['T'].values()];q['extras']=dict(targetNames=list(m['T']));q['weights']=[0]*len(m['T'])
        t=m['mat'];pb=dict(metallicFactor=0,roughnessFactor=t.get('r',.7));t.get('tex') and pb.update(baseColorTexture=dict(index=tex(t['tex'])));t.get('boja') and pb.update(baseColorFactor=t['boja'])
        mt=dict(name=n,doubleSided=t.get('ds',False),alphaMode=t.get('alpha','OPAQUE'),pbrMetallicRoughness=pb);t.get('ao') and mt.update(occlusionTexture=dict(index=tex(t['ao'])));t.get('em') and mt.update(emissiveTexture=dict(index=tex(t['em'])));t.get('nor') and mt.update(normalTexture=dict(index=tex(t['nor'])));t.get('mr') and pb.update(metallicRoughnessTexture=dict(index=tex(t['mr'])));t.get('alpha')=='MASK' and mt.update(alphaCutoff=t.get('cut',.5));j['materials'].append(mt);p['material']=len(j['materials'])-1
        j['meshes'].append(q);j['nodes'].append(dict(name=n,mesh=len(j['meshes'])-1,skin=0));kor.append(len(j['nodes'])-1)
    j['scenes']=[dict(nodes=kor)]
    while len(B)%4: B.append(0)
    j['buffers']=[dict(byteLength=len(B))];J=json.dumps(j,separators=(',',':')).encode();J+=b' '*(-len(J)%4)
    open(f,'wb').write(struct.pack('<4sII',b'glTF',2,20+len(J)+8+len(B))+struct.pack('<I4s',len(J),b'JSON')+J+struct.pack('<I4s',len(B),b'BIN\0')+bytes(B))
