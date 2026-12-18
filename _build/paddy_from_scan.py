import json,struct,io,sys,os,numpy as np
from PIL import Image, ImageFilter
from scipy.interpolate import LinearNDInterpolator, NearestNDInterpolator
from scipy.ndimage import gaussian_filter1d, gaussian_filter
import pygltflib as G
SRC='/tmp/scanwork/out.glb'; OUT=sys.argv[1]; LOGO=sys.argv[2]
ST=float(sys.argv[3]) if len(sys.argv)>3 else 5; SV=float(sys.argv[4]) if len(sys.argv)>4 else 2.5
b=open(SRC,'rb').read(); cl=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+cl]); bin_=b[20+cl+8:]
def acc(i,dt,n):
    a=j['accessors'][i]; bv=j['bufferViews'][a['bufferView']]; o=bv.get('byteOffset',0)+a.get('byteOffset',0)
    return np.frombuffer(bin_[o:o+a['count']*n*np.dtype(dt).itemsize],dtype=dt).reshape(-1,n)
T=acc(0,'<u4',1).reshape(-1,3); P=acc(1,'<f4',3).astype(float); UV=acc(3,'<f4',2).astype(float)
im=j['images'][2]; bv=j['bufferViews'][im['bufferView']]; o=bv.get('byteOffset',0)
base=np.array(Image.open(io.BytesIO(bin_[o:o+bv['byteLength']])).convert('L')).astype(float)
# --- posizione del logo ricamato: vertici della faccia superiore con texel chiaro
px=(UV[:,0]*(base.shape[1]-1)).astype(int).clip(0,base.shape[1]-1); py=(UV[:,1]*(base.shape[0]-1)).astype(int).clip(0,base.shape[0]-1)
lum=base[py,px]; topv=P[:,1]>0.07
lg=P[topv&(lum>150)]
print('logo verts',len(lg))
lx0,lx1=np.percentile(lg[:,0],[1,99]); lz0,lz1=np.percentile(lg[:,2],[1,99])
print('logo bbox x',lx0,lx1,'z',lz0,lz1)
# --- contorno (bordo del taglio, y≈0)
bd=P[P[:,1]<0.003]; ang=np.arctan2(bd[:,2],bd[:,0]); rad=np.hypot(bd[:,0],bd[:,2])
N=240; edges=np.linspace(-np.pi,np.pi,N+1); th=(edges[:-1]+edges[1:])/2
R=np.array([np.percentile(rad[(ang>=edges[k])&(ang<edges[k+1])],90) if ((ang>=edges[k])&(ang<edges[k+1])).sum()>2 else np.nan for k in range(N)])
ok=~np.isnan(R); R=np.interp(th,th[ok],R[ok],period=2*np.pi)
# simmetria a 4 vie (sinistra/destra, sopra/sotto)
def sym(f):  # f campionata su th
    g=lambda t: np.interp(t,th,f,period=2*np.pi)
    return (f+g(-th)+g(np.pi-th)+g(th+np.pi))/4
R=sym(R); R=gaussian_filter1d(R,3,mode='wrap')
# contorno pulito: superellisse adattata al contorno reale
from scipy.optimize import least_squares
def se(p,t): a,bb,n=p; return 1/((np.abs(np.cos(t))/a)**n+(np.abs(np.sin(t))/bb)**n)**(1/n)
fit=least_squares(lambda p: se(p,th)-R,[R.max(),R[N//4],3.0],bounds=([.1,.1,2],[1,1,12]))
print('superellisse',fit.x); R=se(fit.x,th)
# --- altezza H(theta, v)
M=48; v=np.sin(np.linspace(0,np.pi/2,M))  # più fitto verso il bordo
interp=LinearNDInterpolator(P[:,[0,2]],P[:,1]); near=NearestNDInterpolator(P[:,[0,2]],P[:,1])
X=v[None,:]*R[:,None]*np.cos(th)[:,None]; Z=v[None,:]*R[:,None]*np.sin(th)[:,None]
H=interp(X,Z); bad=np.isnan(H); H[bad]=near(X[bad],Z[bad])
Hs=np.stack([np.interp(t,th,np.arange(N)) for t in [th]])  # placeholder
def symH(H):
    out=H.copy(); 
    for f in (lambda t:-t, lambda t:np.pi-t, lambda t:t+np.pi):
        idx=(np.mod(f(th)+np.pi,2*np.pi)/(2*np.pi)*N-.5)
        i0=np.floor(idx).astype(int)%N; i1=(i0+1)%N; w=(idx-np.floor(idx))[:,None]
        out+=H[i0]*(1-w)+H[i1]*w
    return out/4
H=symH(H)
H=gaussian_filter1d(H,ST,axis=0,mode='wrap'); H=gaussian_filter1d(H,SV,axis=1,mode='nearest')
H[:,-1]=0; H=np.maximum(H,0)
# superficie pulita: profilo radiale medio x variazione lenta lungo il contorno
prof=np.median(H,axis=0); prof=gaussian_filter1d(prof,1.5,mode='nearest'); prof[-1]=0
ratio=(H[:,M//4:M*3//4]/np.maximum(prof[None,M//4:M*3//4],1e-6)).mean(1)
ratio=gaussian_filter1d(ratio,24,mode='wrap'); ratio=1+(ratio-1)*.6
H=prof[None,:]*(1+(ratio[:,None]-1)*(v[None,:]**2))
# profilo del bordo arrotondato: forza tangente verticale sul bordo
H[:,-3:]*= np.array([.85,.6,0])[None,:] if True else 1
print('H max',H.max())
# --- mesh (superiore), centro unico
verts=[[0,H[:,0].mean(),0]]; 
for k in range(N):
    for i in range(1,M): verts.append([X[k,i],H[k,i],Z[k,i]])
V=np.array(verts); idx=lambda k,i: 1+(k%N)*(M-1)+(i-1)
F=[]
for k in range(N):
    F.append([0,idx(k+1,1),idx(k,1)])
    for i in range(1,M-1):
        a,b2,c,d=idx(k,i),idx(k,i+1),idx(k+1,i+1),idx(k+1,i)
        F+= [[a,d,b2],[b2,d,c]]
F=np.array(F)
def normals(P,T):
    Nn=np.zeros_like(P); f=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]])
    for q in range(3): np.add.at(Nn,T[:,q],f)
    return (Nn/(np.linalg.norm(Nn,axis=1,keepdims=True)+1e-12)).astype('<f4')
# orienta: normali verso +y
NT=normals(V,F)
if NT[0,1]<0: F=F[:,[0,2,1]]; NT=normals(V,F)
xmin,xmax=V[:,0].min(),V[:,0].max(); zmin,zmax=V[:,2].min(),V[:,2].max()
UVt=np.stack([(V[:,0]-xmin)/(xmax-xmin),(V[:,2]-zmin)/(zmax-zmin)],1).astype('<f4')
VB=V.copy(); VB[:,1]*=-1; FB=F[:,[0,2,1]]; NB=normals(VB,FB)
# --- bordino (tubo lungo il contorno)
rT=0.0075; nS=12
C=np.stack([R*np.cos(th),np.zeros(N),R*np.sin(th)],1)
tg=np.roll(C,-1,0)-np.roll(C,1,0); tg/=np.linalg.norm(tg,axis=1,keepdims=True)
up=np.array([0,1,0.]); nn=np.cross(tg,up); nn/=np.linalg.norm(nn,axis=1,keepdims=True)
TV=[];TN=[]
for k in range(N):
    for s in range(nS):
        a=2*np.pi*s/nS; d=np.cos(a)*nn[k]+np.sin(a)*up
        TV.append(C[k]+rT*d); TN.append(d)
TV=np.array(TV); TN=np.array(TN).astype('<f4'); TF=[]
for k in range(N):
    for s in range(nS):
        a=k*nS+s; b2=k*nS+(s+1)%nS; c=((k+1)%N)*nS+(s+1)%nS; d=((k+1)%N)*nS+s
        TF+=[[a,b2,d],[b2,c,d]]
TF=np.array(TF)
# --- texture: tessuto nero + logo
W=1600; Ht=int(W*(zmax-zmin)/(xmax-xmin))
rng=np.random.default_rng(3)
yy,xx=np.mgrid[0:Ht,0:W]
weave=np.zeros((Ht,W))
tex=np.stack([np.full((Ht,W),19.),np.full((Ht,W),19.),np.full((Ht,W),22.)],2)+weave[...,None]
img=Image.fromarray(np.clip(tex,0,255).astype('uint8'))
logo=Image.open(LOGO).convert('RGBA')
# box del logo nella texture (in coordinate x,z) leggermente allargato per l'aspetto reale del marchio
lw=(lx1-lx0); cx=(lx0+lx1)/2; cz=(lz0+lz1)/2
pw=int(lw/(xmax-xmin)*W); ph=int(pw*logo.height/logo.width)
logo=logo.resize((pw,ph),Image.LANCZOS)
pxc=int((cx-xmin)/(xmax-xmin)*W); pzc=int((cz-zmin)/(zmax-zmin)*Ht)
img.paste(logo,(pxc-pw//2,pzc-ph//2),logo)
bio=io.BytesIO(); img.save(bio,'JPEG',quality=85,optimize=True); texbytes=bio.getvalue()
img.save('/tmp/ind/tex.jpg')
# --- scrittura GLB
blobs=[];views=[];accs=[]
def add(data,target=None):
    o=sum(len(x) for x in blobs); pad=(-len(data))%4; blobs.append(data+b'\0'*pad)
    vv=G.BufferView(buffer=0,byteOffset=o,byteLength=len(data))
    if target: vv.target=target
    views.append(vv); return len(views)-1
def addacc(arr,typ,ct,target,minmax=False):
    vv=add(arr.tobytes(),target); a=G.Accessor(bufferView=vv,componentType=ct,count=len(arr),type=typ)
    if minmax: a.min=arr.min(0).tolist(); a.max=arr.max(0).tolist()
    accs.append(a); return len(accs)-1
meshes=[]
for name,(PP,TT,NN,UU,mat) in {'top':(V,F,NT,UVt,0),'bottom':(VB,FB,NB,UVt,1),'piping':(TV,TF,TN,None,2)}.items():
    ia=addacc(TT.astype('<u4').reshape(-1),'SCALAR',G.UNSIGNED_INT,G.ELEMENT_ARRAY_BUFFER)
    pa=addacc(PP.astype('<f4'),'VEC3',G.FLOAT,G.ARRAY_BUFFER,True)
    na=addacc(NN,'VEC3',G.FLOAT,G.ARRAY_BUFFER)
    at=G.Attributes(POSITION=pa,NORMAL=na)
    if UU is not None: at.TEXCOORD_0=addacc(UU,'VEC2',G.FLOAT,G.ARRAY_BUFFER)
    meshes.append(G.Mesh(name=name,primitives=[G.Primitive(attributes=at,indices=ia,material=mat)]))
iv=add(texbytes)
mats=[G.Material(name='fabric_logo',pbrMetallicRoughness=G.PbrMetallicRoughness(baseColorTexture=G.TextureInfo(index=0),metallicFactor=0,roughnessFactor=.62)),
      G.Material(name='fabric',pbrMetallicRoughness=G.PbrMetallicRoughness(baseColorFactor=[.0075,.0075,.0085,1],metallicFactor=0,roughnessFactor=.62)),
      G.Material(name='piping',pbrMetallicRoughness=G.PbrMetallicRoughness(baseColorFactor=[.58,.008,.006,1],metallicFactor=0,roughnessFactor=.5))]
blob=b''.join(blobs)
g=G.GLTF2(asset=G.Asset(version='2.0'),scene=0,scenes=[G.Scene(nodes=[0,1,2])],nodes=[G.Node(mesh=0,name='top'),G.Node(mesh=1,name='bottom'),G.Node(mesh=2,name='piping')],
  meshes=meshes,accessors=accs,bufferViews=views,buffers=[G.Buffer(byteLength=len(blob))],images=[G.Image(bufferView=iv,mimeType='image/jpeg')],
  textures=[G.Texture(source=0,sampler=0)],samplers=[G.Sampler(magFilter=9729,minFilter=9987,wrapS=33071,wrapT=33071)],materials=mats)
g.set_binary_blob(blob); g.save_binary(OUT); print('size',os.path.getsize(OUT), 'extent',V.min(0),V.max(0))
