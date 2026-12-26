# Garimpeiro: formas esculpidas por volume e depois facetadas (redução de malha), cor por face e sombra assada
import bpy,bmesh,math,random,json
import numpy as np
from mathutils import Vector as V,Matrix
from mathutils.bvhtree import BVHTree
from skimage.measure import marching_cubes
R=random.Random(8); A=np.array; pi=math.pi
def rc(p,a,b,r1,r2):
    a,b=A(a,float),A(b,float); ab=b-a; h=np.clip(((p-a)@ab)/(ab@ab),0,1); return np.linalg.norm(p-a-h[:,None]*ab,axis=1)-(r1+(r2-r1)*h)
def ell(p,c,r):
    q=p-A(c,float); r=A(r,float); k0=np.linalg.norm(q/r,axis=1); k1=np.linalg.norm(q/(r*r),axis=1)+1e-9; return k0*(k0-1)/k1
def cx(p,c,d,rot=0,r=.0):
    q=p-A(c,float); ca,sa=math.cos(rot),math.sin(rot); q=np.stack([q[:,0]*ca-q[:,2]*sa,q[:,1],q[:,0]*sa+q[:,2]*ca],1); w=np.abs(q)-A(d,float)+r; return np.linalg.norm(np.maximum(w,0),axis=1)+np.minimum(w.max(1),0)-r
def su(k,*f):
    o=f[0]
    for g in f[1:]: h=np.maximum(k-np.abs(o-g),0)/k; o=np.minimum(o,g)-h*h*k*.25
    return o
def sub(a,b,k=.012): h=np.maximum(k-np.abs(-a-(b))*1,0)/k; return np.maximum(a,-b)+h*h*k*.25
PARTES=[]   # (nome, triangulos, cor, variação)
def malha(nome,f,lo,hi,passo,alvo,cor,var=.05,M=None,sim=False):
    lo,hi=A(lo,float),A(hi,float); n=np.ceil((hi-lo)/passo).astype(int)+1; g=np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*passo for i in range(3)],indexing='ij'),-1).reshape(-1,3)
    d=f(g).reshape(n); v,t,_,_=marching_cubes(d,0,spacing=(passo,)*3); v=v+lo
    me=bpy.data.meshes.new(nome); me.from_pydata([tuple(x) for x in v],[],[tuple(int(i) for i in x) for x in t]); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o)
    s=o.modifiers.new('s','SMOOTH'); s.factor=.5; s.iterations=3
    m=o.modifiers.new('d','DECIMATE'); m.ratio=min(1,alvo/len(t)); m.use_symmetry=sim
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); e=o.evaluated_get(dg).to_mesh(); e.calc_loop_triangles(); T=[[e.vertices[i].co.copy() for i in q.vertices] for q in e.loop_triangles]
    # normais para fora
    c=sum((a.cross(b).dot(c_) for a,b,c_ in T)); T=[t_ if c>0 else [t_[0],t_[2],t_[1]] for t_ in T]
    if M: T=[[M@p for p in t_] for t_ in T]
    PARTES.append([nome,T,cor,var]); print(nome,len(T),end=' | '); return T
def solto(nome,T,cor,var=.04): PARTES.append([nome,T,cor,var])
def cavex(nome,pts,cor,var=.07):
    bm=bmesh.new(); [bm.verts.new(p) for p in pts]; r=bmesh.ops.convex_hull(bm,input=bm.verts); bmesh.ops.delete(bm,geom=[g for g in r['geom_interior'] if isinstance(g,bmesh.types.BMVert)],context='VERTS'); bmesh.ops.triangulate(bm,faces=bm.faces[:]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); solto(nome,[[v.co.copy() for v in f.verts] for f in bm.faces],cor,var); bm.free()
def bloco(nome,c,d,cor,rot=None,var=.04,fino=0):
    m=(rot or Matrix.Identity(3)); P=[]
    for x in (-1,1):
        for y in (-1,1):
            for z in (-1,1):
                for k in ((1,1-fino,1-fino),(1-fino,1,1-fino),(1-fino,1-fino,1)) if fino else ((1,1,1),): P.append(V(c)+m@V((x*d[0]*k[0],y*d[1]*k[1],z*d[2]*k[2])))
    cavex(nome,P,cor,var)
eul=lambda x,y,z: (Matrix.Rotation(y,3,'Y')@Matrix.Rotation(x,3,'X')@Matrix.Rotation(z,3,'Z'))
PELE,CREME,LARANJA,COURO,CALCA,BOTA,BARBA,PALHA,OURO=0xe6a878,0xe3d3a8,0xb27444,0x74452a,0x54535f,0x67473a,0x3a3a42,0xe6c486,0xf0a92c
# ---- tronco
tor=lambda p: su(.07,ell(p,(0,1.155,-.005),(.222,.195,.158)),ell(p,(0,.985,.012),(.186,.165,.146)),rc(p,(-.10,1.258,-.01),(.10,1.258,-.01),.084,.084),rc(p,(-.10,1.258,-.01),(-.215,1.215,-.01),.084,.080),rc(p,(.10,1.258,-.01),(.215,1.215,-.01),.084,.080),rc(p,(0,1.27,-.012),(0,1.34,-.012),.09,.074))
E={-1:((-.255,1.200,-.01),(-.352,1.045,-.055),(-.300,.872,.060)),1:((.255,1.200,-.01),(.350,1.040,-.060),(.292,.868,.050))}
def camisa(p):
    d=tor(p)
    for s in (-1,1): o,c,_=E[s]; d=su(.05,d,su(.03,rc(p,o,c,.100,.080),ell(p,(o[0]*1.03,o[1]+.008,o[2]),(.098,.096,.100))))
    d=np.maximum(d,p[:,1]-1.350); d=np.maximum(d,.86-p[:,1]); return sub(d,ell(p,(0,1.365,.105),(.052,.105,.07)),.02)
malha('camisa',camisa,(-.48,.84,-.24),(.48,1.36,.22),.0115,430,CREME)
malha('colo',lambda p: np.maximum(su(.03,rc(p,(0,1.20,-.005),(0,1.40,-.012),.078,.072),ell(p,(0,1.235,.055),(.075,.10,.075))),1.16-p[:,1]),(-.12,1.12,-.11),(.12,1.42,.16),.009,60,0xd08f60)
for s in (-1,1):
    o,c,w=(A(x) for x in E[s]); a=o+(c-o)*.80; b=o+(c-o)*1.10; malha('punho%d'%s,lambda p: np.maximum(np.maximum(rc(p,a,b,.100,.098),-((p-a)@(c-o))/np.linalg.norm(c-o)),((p-b)@(c-o))/np.linalg.norm(c-o)),np.minimum(a,b)-.13,np.maximum(a,b)+.13,.0095,64,0xf0e2bb)
    m=c+(w-c)*.38
    def ante(p): return su(.03,rc(p,c,m,.060,.074),rc(p,m,w,.072,.049))
    malha('ante%d'%s,ante,np.minimum(c,w)-.11,np.maximum(c,w)+.11,.0095,96,PELE)
    # punho fechado, dedos dobrados para dentro
    h=w+A((-.004*s,-.052,.022)); d=A((-.12*s,-.92,.36)); d/=np.linalg.norm(d); t=A((-.35*s,.36,.86)); t-=d*(t@d); t/=np.linalg.norm(t); i=np.cross(d,t); i=i if i[0]*s<0 else -i   # d dedos, t lado do polegar, i para dentro
    def mao(p):
        f=su(.018,rc(p,w,h,.046,.052),ell(p,h,(.050,.055,.056)))
        for k in range(4):
            z=.050-k*.033; q=h+t*z+d*(.040-.004*abs(k-1)); g=q+i*.040+d*.012; e=g+i*.012-d*.046; f=su(.006,f,rc(p,h+t*z*.8,q,.024,.0245),rc(p,q,g,.0245,.022),rc(p,g,e,.021,.018))
        a_=h+t*.052-d*.018; b_=a_+i*.034+d*.034+t*.012; return su(.008,f,rc(p,a_,b_,.026,.022),rc(p,b_,b_+i*.036+d*.006-t*.018,.021,.018))
    malha('mao%d'%s,mao,np.minimum(w,h)-.15,np.maximum(w,h)+.15,.0062,300,PELE,.045)
# ---- colete
def colete(p):
    x,y,z=np.abs(p[:,0]),p[:,1],p[:,2]; d=np.abs(tor(p)-.016)-.015; ab=.050+np.clip(y-1.06,0,1)*.34; fr=np.where(z>0,ab-x,-1.); d=np.maximum(d,fr); d=np.maximum(d,y-1.318); bx=.905+.030*np.clip(x/.15,0,1); d=np.maximum(d,bx-y)
    for s in (-1,1): d=np.maximum(d,-ell(p,(s*.268,1.180,-.005),(.094,.140,.122)))
    return d
malha('colete',colete,(-.27,.88,-.21),(.27,1.34,.21),.0072,560,LARANJA,.06)
# ---- calça e botas
PX={-1:(-.096,.02),1:(.104,-.035)}
def calca(p):
    d=ell(p,(0,.862,.0),(.176,.115,.140))
    for s in (-1,1): x,z=PX[s]; d=su(.045,d,rc(p,(s*.082,.80,0),(x*1.12,.50,z*.6+.012),.112,.092),rc(p,(x*1.12,.50,z*.6+.012),(x*1.22,.27,z),.092,.094))
    return np.maximum(np.maximum(d,p[:,1]-.925),.24-p[:,1])
malha('calca',calca,(-.27,.22,-.19),(.27,.95,.19),.0115,330,CALCA)
for s in (-1,1):
    x,z=PX[s]; x*=1.24; r=s*.20; q=lambda px,py,pz:(x+px*math.cos(r)+pz*math.sin(r),py,z-px*math.sin(r)+pz*math.cos(r))
    malha('cano%d'%s,lambda p: np.maximum(su(.02,rc(p,q(0,.285,0),q(0,.17,0),.106,.094),ell(p,q(0,.27,.0),(.118,.046,.118))),.13-p[:,1]),(x-.16,.10,z-.16),(x+.16,.36,z+.16),.0095,92,0x68473a)
    malha('bota%d'%s,lambda p: np.maximum(su(.03,ell(p,q(0,.085,-.025),(.092,.105,.100)),ell(p,q(0,.070,.085),(.094,.092,.125)),rc(p,q(0,.17,-.01),q(0,.10,.02),.086,.086)),.026-p[:,1]),(x-.22,.0,z-.18),(x+.22,.27,z+.27),.0095,128,BOTA)
    malha('sola%d'%s,lambda p: np.maximum(np.maximum(su(.03,ell(p,q(0,.03,-.025),(.100,.09,.108)),ell(p,q(0,.03,.085),(.102,.09,.133))),-p[:,1]),p[:,1]-.034),(x-.22,-.02,z-.18),(x+.22,.06,z+.27),.009,76,0x35231b)
# ---- cinto
malha('cinto',lambda p: np.maximum(np.minimum(np.abs(su(.05,tor(p),ell(p,(0,.862,0),(.176,.115,.140)))-.018)-.014,9),np.abs(p[:,1]-.905)-.030),(-.25,.86,-.21),(.25,.95,.21),.0072,170,COURO)
# ---- cabeça
C=V((0,1.36,0)); MC=Matrix.Translation(C)@Matrix.Rotation(.30,4,'Y')@Matrix.Rotation(-.03,4,'X')@Matrix.Translation(-C)
def cab(p):
    x=np.abs(p[:,0]); p2=np.stack([x,p[:,1],p[:,2]],1)
    d=su(.04,ell(p,(0,1.515,-.004),(.108,.128,.120)),ell(p,(0,1.435,.024),(.088,.088,.092))); d=su(.012,d,rc(p2,(0,1.548,.100),(.062,1.545,.080),.022,.017)); d=su(.014,d,ell(p2,(.056,1.480,.082),(.032,.024,.026)))
    d=sub(d,ell(p2,(.042,1.516,.128),(.030,.017,.028)),.008); d=su(.010,d,rc(p,(0,1.530,.108),(0,1.478,.142),.0145,.024),rc(p2,(.012,1.472,.124),(.018,1.470,.118),.016,.014)); d=su(.006,d,ell(p2,(.113,1.492,-.004),(.017,.036,.026)))
    return su(.03,d,rc(p,(0,1.36,-.018),(0,1.43,-.012),.066,.066))
T=malha('cabeca',cab,(-.15,1.33,-.15),(.15,1.66,.19),.0062,440,PELE,.045,MC)
bc=BVHTree.FromPolygons([p for t in T for p in t],[(i*3,i*3+1,i*3+2) for i in range(len(T))]); iM=MC.inverted(); fr=(MC.to_3x3()@V((0,0,1)))
def pr(x,y,o=0): q=MC@V((x,y,.4)); h=bc.ray_cast(q,-fr)[0]; return (h if h else MC@V((x,y,.1)))+fr*o
for s in (-1,1):
    c=(s*.043,1.513); zc=pr(*c); K=lambda x,y,o: MC@V((x,y,(iM@zc).z+o-abs(x-c[0])*.32))
    al=[(-.024,-.002),(-.012,.0095),(.006,.0105),(.021,.003),(.012,-.0095),(-.008,-.0100)]; al=[(a*s,b) for a,b in al]
    def lq(P,cor,nome,ce): 
        t=[[ce,P[i],P[(i+1)%len(P)]] for i in range(len(P))]; t=[q if (q[1]-q[0]).cross(q[2]-q[0]).dot(fr)>0 else [q[0],q[2],q[1]] for q in t]; solto(nome,t,cor,0)
    lq([K(c[0]+a,c[1]+b,.004) for a,b in al],0xf4efe4,'olho',K(*c,.0065)); g=(c[0]+.003,c[1]+.001)
    for r,o,k in ((.0098,.0078,0x5f8f9c),(.0050,.0088,0x15171b)): lq([K(g[0]+math.cos(i/8*2*pi)*r,min(c[1]+.0092,g[1]+math.sin(i/8*2*pi)*r),o) for i in range(8)],k,'iris',K(*g,o))
    lq([K(g[0]+.0030+math.cos(i/5*2*pi)*.0022,g[1]+.0036+math.sin(i/5*2*pi)*.0022,.0096) for i in range(5)],0xffffff,'brilho',K(g[0]+.0030,g[1]+.0036,.0097))
    b=[pr(s*x,y,o) for x,y,o in ((.012,1.531,.002),(.012,1.548,.004),(.038,1.560,.004),(.070,1.548,.002),(.072,1.538,.0),(.040,1.543,.004),(.014,1.539,.017),(.038,1.552,.016),(.064,1.545,.011))]; cavex('sobr',b,BARBA,.08)
# ---- barba, bigode e cabelo
def barba(p):
    x=np.abs(p[:,0]); q=np.stack([x,p[:,1],p[:,2]],1); d=su(.03,ell(p,(0,1.392,.058),(.100,.082,.086)),ell(p,(0,1.318,.085),(.072,.085,.058)),rc(q,(.103,1.515,.004),(.088,1.415,.036),.017,.040))
    return sub(d,ell(p,(0,1.505,.120),(.072,.068,.075)),.012)
malha('barba',barba,(-.15,1.20,-.05),(.15,1.56,.19),.0066,250,BARBA,.13,MC)
malha('bigode',lambda p: su(.010,rc(np.stack([np.abs(p[:,0]),p[:,1],p[:,2]],1),(.012,1.452,.140),(.050,1.436,.126),.021,.017),rc(np.stack([np.abs(p[:,0]),p[:,1],p[:,2]],1),(.050,1.436,.126),(.080,1.402,.104),.017,.007)),(-.11,1.37,.07),(.11,1.49,.18),.0058,96,0x45454e,.13,MC)
malha('labio',lambda p: ell(p,(0,1.418,.136),(.026,.009,.014)),(-.04,1.40,.11),(.04,1.44,.16),.004,22,0xb06a50,.03,MC)
malha('cabelo',lambda p: np.maximum(np.maximum(su(.02,ell(p,(0,1.515,-.012),(.121,.138,.130)),ell(p,(0,1.435,-.060),(.085,.065,.060))),p[:,2]-.022+np.clip(1.50-p[:,1],0,1)*1.2),p[:,1]-1.60),(-.15,1.35,-.17),(.15,1.62,.06),.0075,130,BARBA,.13,MC)
# ---- chapéu
MH=MC@Matrix.Translation((0,1.572,0))@Matrix.Rotation(-.07,4,'X')@Matrix.Rotation(.045,4,'Z')
aba=lambda p: np.maximum(np.abs(p[:,1]-(.95*np.abs(p[:,0])**2.0*1.25-.55*p[:,2]**2*np.where(p[:,2]>0,1,.35)-.004))*.86-.0115,np.hypot(p[:,0],p[:,2]/1.10)-.252)
malha('aba',aba,(-.27,-.06,-.30),(.27,.12,.30),.0072,250,PALHA,.05,MH)
def copa(p):
    y=p[:,1]; r=.126-.20*np.clip(y,0,1); d=np.hypot(p[:,0]/.93,p[:,2]/1.08)-r; d=su(.03,np.maximum(d,y-.150),np.maximum(d+.01,y-.160)); d=np.maximum(d,-y-.004)
    d=sub(d,ell(p,(0,.185,-.004),(.030,.055,.115)),.02)
    for s in (-1,1): d=sub(d,ell(p,(s*.092,.150,.070),(.034,.075,.052)),.025)
    return d
malha('copa',copa,(-.15,-.03,-.16),(.15,.18,.16),.0072,210,PALHA,.05,MH)
malha('fita',lambda p: np.maximum(np.abs(np.hypot(p[:,0]/.93,p[:,2]/1.08)-(.126-.20*np.clip(p[:,1],0,1))-.003)-.006,np.abs(p[:,1]-.026)-.017),(-.15,-.01,-.16),(.15,.06,.16),.0055,120,0x5a2f1a,.05,MH)
# ---- detalhes da roupa
tc=[t for n,q,_,_ in PARTES if n in ('camisa','colete') for t in q]; bt=BVHTree.FromPolygons([p for t in tc for p in t],[(i*3,i*3+1,i*3+2) for i in range(len(tc))])
fz=lambda x,y: bt.ray_cast(V((x,y,.5)),V((0,0,-1)))[0].z
Ys=[1.245,1.18,1.11,1.04,.98,.93]; L=[]
for a,b in zip(Ys,Ys[1:]):
    q=[V((x,y,fz(x*.5,y)+o)) for y in (a,b) for x,o in ((-.017,.002),(-.017,.009),(.017,.009),(.017,.002))]
    for i in range(3): L+=[[q[i],q[i+4],q[i+5]],[q[i],q[i+5],q[i+1]]]
L=[t if (t[1]-t[0]).cross(t[2]-t[0]).z>-1e-9 and not ((t[1]-t[0]).cross(t[2]-t[0]).z<0) else [t[0],t[2],t[1]] for t in L]; solto('vista',L,0xf0e4c0,.03)
for y in (1.21,1.145,1.075,1.005,.955): z=fz(0,y)+.010; cavex('botao',[V((math.cos(i/7*2*pi)*r,y+math.sin(i/7*2*pi)*r,z+o)) for r,o in ((.0095,0),(.007,.006)) for i in range(7)],0x8a5a34,.03)
for s in (-1,1):
    cavex('gola',[V((s*x,y,z)) for x,y,z in ((.050,1.345,.055),(.094,1.325,.030),(.098,1.262,.112),(.052,1.236,.140),(.034,1.270,.128),(.050,1.352,.068),(.098,1.333,.042),(.100,1.264,.124),(.054,1.238,.152),(.036,1.274,.140))],0xf3e6c2,.05)
    x=s*.125; y=1.075; z=bt.ray_cast(V((x,y,.5)),V((0,0,-1)))[0].z; bloco('bolso',(x,y,z+.004),(.036,.034,.010),0x9a6038,eul(-.10,s*.55,0),.04,.10); bloco('aba_b',(x*1.0,y+.030,z+.011),(.039,.011,.010),0x855030,eul(-.10,s*.55,0),.04,.12)
zb=max(p.z for n,q,_,_ in PARTES if n=='cinto' for t in q for p in t)
for c,d in (((-.024,.905,zb),(.006,.030,.008)),((.024,.905,zb),(.006,.030,.008)),((0,.930,zb),(.030,.006,.008)),((0,.880,zb),(.030,.006,.008)),((.006,.905,zb+.004),(.020,.004,.004))): bloco('fivela',c,d,0xe3b45a)
# lenço enrolado e picareta (a nossa marca neste personagem)
rot=lambda p,c,m: c+m@p
def picareta(c,m,k=1):
    def cil(a,b,ra,rb,cor,n=6):
        a,b=V(a),V(b); d=(b-a).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); cavex('pic',[c+m@((q+(u*math.cos(i/n*2*pi)+w*math.sin(i/n*2*pi))*r)*k) for q,r in ((a,ra),(b,rb)) for i in range(n)],cor,.06)
    cil((0,-.50,0),(0,.0,0),.026,.021,0x8a5a30); cil((0,.0,0),(0,.42,0),.021,.024,0x9c6838); cil((0,.33,0),(0,.44,0),.036,.036,0x4d545d,6)
    P=[(-.34,.285,.010,.008),(-.20,.368,.020,.024),(0,.395,.027,.036),(.20,.368,.020,.024),(.34,.285,.010,.008)]
    for (x,y,a,b),(X,Y,a2,b2) in zip(P,P[1:]): cavex('pic',[c+m@(V((q,h+sy*bb,sz*aa))*k) for q,h,aa,bb in ((x,y,a,b),(X,Y,a2,b2)) for sy in (-1,1) for sz in (-1,1)],0x77808a,.07)
picareta(V((-.60,.47,-.20)),eul(-.16,.55,-.26),1.0)
# ---- ouro, planta, pedras, chão
for i in range(46):
    a=R.uniform(0,2*pi); q=R.random()**.6; x=-.62+math.cos(a)*.30*q; z=.02+math.sin(a)*.24*q; h=max(.03,.30*(1-q)**.9*R.uniform(.55,1.05)); s=R.uniform(.038,.066); m=eul(R.uniform(0,6),R.uniform(0,6),R.uniform(0,6))
    P=[]
    for sx in (-1,1):
        for sy in (-1,1):
            for sz in (-1,1): P.append(V((x,h,z))+m@V((sx*s*R.uniform(.7,1.05),sy*s*R.uniform(.7,1.05),sz*s*R.uniform(.7,1.05))))
    P=[V((p.x,max(p.y,.006),p.z)) for p in P]; cavex('ouro',P,(OURO,0xf7bd45,0xd98d1f,0xffd36a)[R.randrange(4)],.06)
for i in range(9): a=R.uniform(-.6,3.6); r=R.uniform(.26,.35); s=R.uniform(.015,.028); cavex('pepita',[V((-.60+math.cos(a)*r,s*.6,.02+math.sin(a)*r*.85))+V((R.uniform(-1,1),R.uniform(-.5,1),R.uniform(-1,1)))*s for _ in range(9)],(OURO,0xffd36a)[i%2],.05)
for i in range(12):
    a=i/12*2*pi+R.uniform(-.2,.2); k=(i%3)/2; L_=R.uniform(.20,.30)*(1.15-.35*k); inc=.35+.75*k; b=V((.60,.0,-.02)); d=V((math.cos(a)*math.sin(inc),math.cos(inc),math.sin(a)*math.sin(inc))); l=V((-math.sin(a),0,math.cos(a))); u=l.cross(d).normalized(); u=u if u.y>0 else -u; m1=b+d*L_*.45; t=b+d*L_-V((0,.04*k,0)); w=.036
    c=(0x7fa04c,0x98b95a,0x668a42)[i%3]; P=[b+l*w*.45,b-l*w*.45,m1+l*w,m1-l*w,t]; cen=m1-u*.016; bb=b-u*.008
    q=[[P[0],P[2],cen],[P[0],cen,bb],[P[1],cen,P[3]],[P[1],bb,cen],[P[2],P[4],cen],[P[3],cen,P[4]]]
    solto('folha',[t_ if (t_[1]-t_[0]).cross(t_[2]-t_[0]).dot(u)>0 else [t_[0],t_[2],t_[1]] for t_ in q],c,.05); solto('folha',[[x-u*.004 for x in ([t_[0],t_[2],t_[1]] if (t_[1]-t_[0]).cross(t_[2]-t_[0]).dot(u)>0 else t_)] for t_ in q],0x587a3a,.05)
for x,z,s in ((.52,.16,.05),(.72,.12,.062),(.66,.21,.034),(-.30,-.34,.06),(.36,-.26,.045)): cavex('pedra',[V((x,s*.4,z))+V((R.gauss(0,1),abs(R.gauss(0,.8))-.4,R.gauss(0,1))).normalized()*s for _ in range(16)],0x8d8078,.08)
from mathutils.geometry import delaunay_2d_cdt
from mathutils import Vector
n=30; bor=[Vector((math.cos(i/n*2*pi)*(1.0+.07*math.sin(i*2.3)+R.uniform(-.05,.05)),math.sin(i/n*2*pi)*(.62+.045*math.sin(i*1.7)+R.uniform(-.03,.03)))) for i in range(n)]
dn=[]
while len(dn)<46:
    p=Vector((R.uniform(-.95,.95),R.uniform(-.58,.58)))
    if (p.x/.95)**2+(p.y/.58)**2<.86 and all((p-q).length>.13 for q in dn): dn.append(p)
pv,_,pf,*_=delaunay_2d_cdt(bor+dn,[],[list(range(n))],1,1e-5); alt=[0 if (p.x/.95)**2+(p.y/.58)**2>.9 or abs(p.x)<.3 else R.uniform(0,.012) for p in pv]
ch=[]
for f in pf:
    t=[V((pv[i].x,alt[i],pv[i].y)) for i in f]; ch.append(t if (t[1]-t[0]).cross(t[2]-t[0]).y>0 else [t[0],t[2],t[1]])
for i in range(n):
    a,b=bor[i],bor[(i+1)%n]; A_,B_=V((a.x,0,a.y)),V((b.x,0,b.y)); a2,b2=V((a.x*.95,-.05,a.y*.95)),V((b.x*.95,-.05,b.y*.95)); ch+=[[A_,B_,b2],[A_,b2,a2]]
solto('chao',ch,0x9cb53c,.07)
for i in range(26):
    a=R.uniform(0,2*pi); r=R.uniform(.55,.92); b=V((math.cos(a)*r,0,math.sin(a)*r*.6)); 
    if b.x<-.25 and b.z<.35 and b.z>-.3: continue
    for k in range(3): d=V((R.uniform(-.03,.03),R.uniform(.04,.08),R.uniform(-.02,.02))); w=V((.008,0,R.uniform(-.006,.006))); solto('capim',[[b-w,b+w,b+d],[b+w,b-w,b+d]],(0x86a52c,0xb3cf45)[k%2],.05)
# ---- sombra assada e saída
hexc=lambda h: tuple((h>>s&255)/255 for s in (16,8,0)); srgb=lambda x: x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
vs=[];fs=[]
for _,T,_,_ in PARTES:
    for t in T: i=len(vs); vs+=t; fs.append((i,i+1,i+2))
bv=BVHTree.FromPolygons(vs,fs); D=[]; N=48
for i in range(N): y=math.sqrt(1-(i+.5)/N); r=math.sqrt(1-y*y); a=i*2.399963; D.append(V((math.cos(a)*r,y,math.sin(a)*r)))
VS=[];CS=[]; cont={}
for nome,T,cor,var in PARTES:
    c0=hexc(cor)
    for t in T:
        nn=(t[1]-t[0]).cross(t[2]-t[0])
        if nn.length<1e-9: continue
        nn.normalize(); ce=(t[0]+t[1]+t[2])/3; q=nn.to_track_quat('Y','X') if abs(nn.y)<.999 else None; hit=0
        if nome not in ('olho','iris','brilho'):
            H=[]
            for pt in (ce,ce.lerp(t[0],.62),ce.lerp(t[1],.62),ce.lerp(t[2],.62)):
                g=0
                for d in D:
                    h=bv.ray_cast(pt+nn*.004,(q@d) if q else (d if nn.y>0 else -d),.45)
                    if h[0] is not None: g+=1-h[3]/.45*.6
                H.append(g)
            H.sort(); hit=(H[0]*2+H[1])/3
        ao=1-min(.5,hit/N*.72); k=1+(R.random()-.5)*2*var; col=[min(1,x*k*ao) for x in c0]; col=[min(1,col[0]*(1+.05*(1-ao))),col[1],min(1,col[2]*(1+.22*(1-ao)))]
        VS+=t; CS+=[tuple(srgb(x) for x in col)]*3; cont[nome]=cont.get(nome,0)+1
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
me=bpy.data.meshes.new('Garimpeiro'); me.from_pydata([(p.x,-p.z,p.y) for p in VS],[],[(i,i+1,i+2) for i in range(0,len(VS),3)]); ob=bpy.data.objects.new('Garimpeiro',me); bpy.context.scene.collection.objects.link(ob)
ca=me.color_attributes.new('Color','FLOAT_COLOR','CORNER')
for i,l in enumerate(me.loops): ca.data[i].color=(*CS[l.vertex_index],1)
mt=bpy.data.materials.new('facetas'); mt.use_nodes=True; nt=mt.node_tree; bs=nt.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value=.82; at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='Color'; nt.links.new(at.outputs[0],bs.inputs['Base Color']); me.materials.append(mt)
bpy.context.view_layer.objects.active=ob; ob.select_set(True)
bpy.ops.export_scene.gltf(filepath='garimpeiro.glb',export_format='GLB',use_selection=True,export_vertex_color='ACTIVE',export_all_vertex_colors=True,export_normals=True); bpy.ops.wm.save_as_mainfile(filepath='/home/claude/garimpeiro/garimpeiro.blend')
print('\nTRI',len(VS)//3)
