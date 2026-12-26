import sys;sys.path.insert(0,'/home/claude/cavalo3d')
import bpy,math,random,json,pickle
import numpy as np
from scipy.optimize import least_squares,brentq
from orto import um,umx,P2,CAM
from mathutils import Vector as V
from mathutils.geometry import tessellate_polygon,delaunay_2d_cdt
from mathutils.bvhtree import BVHTree
from PIL import Image
from shapely.geometry import Polygon,box
R=random.Random(4); REF=np.asarray(Image.open('/home/claude/cavalo3d/ref.jpg').convert('RGB')).astype(float)
az,el,S_,CX,CY=CAM; VIS=V((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)))
hexc=lambda h: tuple((h>>s&255)/255 for s in (16,8,0))
OR1,OR2,OR3,OR4,OR5,OR6=0xdd935c,0xc67845,0xb0643a,0x964f2f,0x7a3c26,0x5c2c1f
DK,DK2,TP,CR,NV,NV2=0x3b2825,0x2c1f1e,0xa09280,0xefd7a9,0x343f4c,0x222c37
CRE,MA1,MA2,MA3,COU,COU2,PRA=0xfbeeb8,0x4f667c,0x313c48,0x1a242e,0x3d2d29,0x5c463c,0xd2d2c8
F=[]   # parte, pontos, cor, auto(amostrar da imagem), direção para fora, espelhar
def u(px,py,y): return V(um((px,py),y))
def ux(px,py,x): return V(umx((px,py),x))
def face(parte,P,cor,out=None,auto=True,esp=True):
    P=[V(p) for p in P]; tri=tessellate_polygon([P]) if len(P)>3 else [(0,1,2)]; T=[]
    for t in tri:
        a,b,c=(P[i] for i in t); n=(b-a).cross(c-a)
        if n.length<1e-8: continue
        T.append((a,b,c) if n.dot(out if out is not None else VIS)>0 else (a,c,b))
    F.append(dict(p=parte,P=P,T=T,c=cor,a=auto,e=esp))
def caixa8(parte,A,B,cor,auto=True,esp=True,tampa=(1,1),cores=None):   # dois anéis de 4 -> prisma
    ce=(sum(A,V((0,0,0)))+sum(B,V((0,0,0))))/8
    for i in range(4):
        j=(i+1)%4; q=[A[i],A[j],B[j],B[i]]; m=sum(q,V((0,0,0)))/4; face(parte,q,cores[i] if cores else cor,m-ce,auto,esp)
    for t,Q in zip(tampa,(A,B)):
        if t: face(parte,Q,cor,sum(Q,V((0,0,0)))/4-ce,auto,esp)
def placa(parte,P,cor,d,auto=True,esp=True,costas=False):   # polígono com espessura d (vetor para fora)
    Q=[p+d for p in P]; face(parte,Q,cor,d,auto,esp)
    if costas: face(parte,P,cor,-d,False,esp)
    ce=sum(P,V((0,0,0)))/len(P); n=len(P); ar=sum(((P[i]-ce).cross(P[(i+1)%n]-ce) for i in range(n)),V((0,0,0)))
    for i in range(n):
        j=(i+1)%n; m=(P[i]+P[j])/2-ce; face(parte,[P[i],P[j],Q[j],Q[i]],cor,(P[j]-P[i]).cross(d)*(1 if ar.dot(d)>0 else -1),False,esp)
def torus(parte,c,ea,eb,RA,ra,cor,n=14,k=6,esp=False):
    en=ea.cross(eb); q=lambda i,j: c+(ea*math.cos(i/n*2*math.pi)+eb*math.sin(i/n*2*math.pi))*(RA+ra*math.cos(j/k*2*math.pi))+en*ra*math.sin(j/k*2*math.pi)
    for i in range(n):
        cc=c+(ea*math.cos((i+.5)/n*2*math.pi)+eb*math.sin((i+.5)/n*2*math.pi))*RA
        for j in range(k): P=[q(i,j),q(i+1,j),q(i+1,j+1),q(i,j+1)]; face(parte,P,cor,sum(P,V((0,0,0)))/4-cc,False,esp)
X,Y,Z=V((1,0,0)),V((0,1,0)),V((0,0,1))
# ================= PERNAS =================
def niv(a,b,c,yc=.27):
    f=lambda v:np.concatenate([P2([v[0],yc-v[2]/2,v[3]],CAM)-a,P2([v[0],yc+v[2]/2,v[3]],CAM)-b,P2([v[1],yc+v[2]/2,v[3]],CAM)-c]); v=least_squares(f,[.7,.5,.18,.5]).x
    return [V((v[0],yc-v[2]/2,v[3])),V((v[0],yc+v[2]/2,v[3])),V((v[1],yc+v[2]/2,v[3])),V((v[1],yc-v[2]/2,v[3]))]
def chao(L): return [V((p.x,p.y,0)) for p in L]
PF=[niv(*q) for q in (((441,948),(476,959),(504,947)),((452,900),(484,912),(505,903)),((450,864),(480,873),(502,864)),((448,826),(478,837),(501,828)),((443,798),(476,809),(502,797)),((428,728),(470,739),(510,720)))]; PF[0]=chao(PF[0])
nm=['casco','quartela','meia','meia2','canela']; cF=[NV,DK2,CR,TP,DK]
for k in range(5): caixa8('F'+nm[k],PF[k],PF[k+1],cF[k],tampa=(1,0) if k==0 else (0,0))
f6=[u(410,668,.14),u(456,668,.345),u(519,645,.345)]; f6.append(V((f6[2].x,.12,f6[2].z))); f7=[V((f6[0].x-.02,.10,1.55)),V((f6[1].x,.30,1.55)),V((f6[2].x,.30,1.55)),V((f6[2].x,.10,1.55))]
caixa8('Fcoxa',PF[5],f6,OR4,tampa=(0,0)); caixa8('Fcoxa',f6,f7,OR5,False,tampa=(0,1))
PH=[niv(*q) for q in (((731,851),(768,862),(794,849)),((742,807),(776,817),(795,809)),((742,769),(774,778),(795,770)),((742,733),(771,742),(796,733)),((741,706),(770,717),(796,704)))]; PH[0]=chao(PH[0])
for k in range(4): caixa8('H'+nm[k],PH[k],PH[k+1],[NV2,DK2,CR,TP][k],tampa=(1,0) if k==0 else (0,0))
h1=[u(722,662,.165),u(763,680,.365),u(797,652,.365)]; h1.append(V((h1[2].x,.165,h1[2].z)))
print('coxa',h1[0],h1[2],u(690,628,.12)); h2=[V((h1[0].x+.13,.13,1.13)),u(727,597,.375),u(778,566,.35)]; h2.append(V((h2[2].x,.12,h2[2].z)))
h3=[V((h2[0].x+.09,.10,1.45)),u(699,531,.365),u(799,539,.32)]; h3.append(V((h3[2].x,.05,h3[2].z)))
caixa8('Hcanela',PH[4],h1,OR6,tampa=(0,0),cores=[OR6,DK2,DK2,DK2]); caixa8('Hcoxa',h1,h2,OR5,tampa=(0,0)); caixa8('Hcoxa',h2,h3,OR3,tampa=(0,1))
# ================= PESCOÇO E PEITO =================
RW=[[(388,166,.235),(400,164,.25),(414,160,.25),(440,190,.20),(478,160,0)],
    [(406,274,.25),(409,273,.255),(430,303,.265),(466,300,.235),(512,232,0)],
    [(406,350,.257),(409,347,.265),(440,345,.285),(480,340,.255),(530,300,0)],
    [(404,398,.260),(408,396,.27),(450,392,.300),(493,398,.265),(545,352,0)],
    [(396,461,.262),(418,462,.285),(468,441,.320),(512,452,.300),(570,395,0)],
    [(387,520,.262),(431,534,.310),(482,504,.342),(524,508,.325),(600,430,0)],
    [(381,585,.258),(441,592,.330),(490,566,.350),(531,575,.335),(640,560,0)],
    [(377,650,.235),(456,668,.345),(480,660,.350),(519,645,.345),(600,640,0)]]
N=[[u(*p) for p in r] for r in RW]
for k,d_ in enumerate((.14,.16,.14,.08)): N[k][4].x+=d_
N[7][4]=V((.30,0,1.19)); N[6][4]=V((.15,0,1.5))
cN=[[OR6,OR6,OR5,OR5],[OR6,OR3,OR5,OR5],[OR6,OR3,OR5,OR5],[OR6,OR2,OR5,OR5],[OR6,OR2,OR3,OR4],[OR5,OR3,OR4,OR5],[OR4,OR3,OR4,OR5]]
for k in range(len(N)-1):
    A,B=N[k],N[k+1]; m=lambda p:V((p.x,-p.y,p.z)); cx=V((A[4].x*.5+A[0].x*.5,0,(A[0].z+B[0].z)/2))
    face('Pescoco' if k<4 else 'Peito',[A[0],B[0],m(B[0]),m(A[0])],cN[k][0],X,True,False)
    for i in range(4):
        q=[A[i],B[i],B[i+1],A[i+1]]; o=sum(q,V((0,0,0)))/4-cx; o.z*=.2; face('Pescoco' if k<4 else 'Peito',q,cN[k][i],o,k!=0 and i<3 or i<2)
bp=[V((.95,0,1.27)),V((.35,0,1.17))]; face('Peito',[N[7][0],N[7][1],N[7][2],N[7][3],bp[1],bp[0]],OR5,-Z,False); face('Peito',[N[7][0],V((N[7][0].x,-N[7][0].y,N[7][0].z)),bp[0]],OR5,-Z,False,False)
# ================= BARRIL E GARUPA =================
zt=2.055
SEC=[(0,zt),(.165,zt-.01),(.30,zt-.135),(.352,zt-.36),(.362,zt-.60),(.27,zt-.77),(.13,zt-.875),(0,zt-.905)]
P1,PM,PP2,P3,P4,P5=u(669,371,.165),u(712,364,.165),u(742,357,.165),u(786,408,.255),u(760,444,.318),u(700,434,.318)
P6,P7,P8,P9,P10,P11=u(697,500,.362),u(745,511,.362),u(799,518,.315),u(699,531,.367),u(799,539,.32),u(778,566,.35); P12=u(727,597,.375)
c=lambda p,z=0: V((p.x,0,p.z+z))
face('Garupa',[c(P1),P1,PM,PP2,c(PP2)],CRE,Z); face('Garupa',[P1,P5,P4,PM],OR1); face('Garupa',[PM,P4,P3,PP2],OR1); face('Garupa',[P5,P6,P7,P4],OR3); face('Garupa',[P4,P7,P8,P3],OR4)
face('Garupa',[P6,P9,P7],OR2); face('Garupa',[P9,P12,P11,P7],OR3); face('Garupa',[P7,P11,P10,P8],OR4)
xr=P3.x-.05; face('Garupa',[PP2,P3,V((xr,0,P3.z)),c(PP2)],OR3,-X,False); face('Garupa',[P3,P8,V((xr-.04,0,P8.z)),V((xr,0,P3.z))],OR4,-X,False); face('Garupa',[P8,P10,P11,V((P11.x,0,P11.z)),V((xr-.04,0,P8.z))],OR5,-X,False)
sx=[.55,.25,-.06]; ST=[[V((x,y,z)) for y,z in SEC] for x in sx]; xs=P1.x
ST.append([c(P1),P1,P5,P6,P9,V((xs,.29,1.27)),V((xs,.15,1.20)),V((xs,0,1.19))]); zc=1.6
for A,B in zip(ST,ST[1:]):
    for i in range(7): q=[A[i],A[i+1],B[i+1],B[i]]; m=sum(q,V((0,0,0)))/4; face('Barril',q,[OR4,OR4,OR4,OR4,OR5,OR6,OR6][i],V((0,m.y,m.z-zc)),False)
E=[V((P11.x+.05,.30,1.25)),V((P11.x+.05,0,1.27))]; face('Barril',[ST[3][4],ST[3][5],E[0],P12],OR5,V((0,1,-.5)),False); face('Barril',[ST[3][5],ST[3][6],ST[3][7],E[1],E[0]],OR5,-Z,False); face('Garupa',[P11,E[0],E[1],V((P11.x,0,P11.z))],OR5,-X,False)
# ================= CABEÇA =================
a0,b0,m0,s0,q0,c0=u(326,179,.245),u(349,195,.278),u(366,204,.29),u(383,215,.292),u(401,250,.282),u(406,274,.25)
a1,b1,m1,j1=u(228,327,.158),u(248,340,.187),u(262,350,.192),u(264,390,.175); a3,b3,cf,ch,j2,mm=u(187,402,.145),u(194,409,.164),u(200,457,.155),u(236,444,.15),u(312,351,.215),u(318,272,.297)
mr=lambda p:V((p.x,-p.y,p.z)); kf,k2=u(238,386,.187),u(222,400,.178)
face('Cabeca',[a0,a1,mr(a1),mr(a0)],CRE,None,True,False); face('Cabeca',[a1,a3,mr(a3),mr(a1)],CRE,None,True,False)
face('Cabeca',[a0,b0,b1,a1],OR1); face('Cabeca',[a1,b1,b3,a3],OR1); face('Cabeca',[b0,m0,mm,m1,b1],OR2); face('Cabeca',[m0,s0,q0,j2,mm],OR4); face('Cabeca',[q0,c0,j2],OR4); face('Cabeca',[mm,j2,j1,m1],OR3)
face('Focinho',[b1,m1,j1,kf],OR4); face('Focinho',[b1,kf,k2,b3],OR4); face('Focinho',[k2,kf,j1,ch,cf,b3],OR6)
face('Focinho',[a3,b3,cf,mr(cf),mr(b3),mr(a3)],0xbd5f39,None,True,False)
for A,B in ((cf,ch),(ch,j1),(j1,j2),(j2,c0)): face('Focinho',[A,B,mr(B),mr(A)],OR6,V((.2,0,-1)),False,False)
tp,tb=V((1.20,.22,3.60)),V((.98,.20,3.52)); face('Cabeca',[a0,mr(a0),mr(tp),tp],OR3,V((1,0,1)),False,False); face('Cabeca',[a0,tp,b0],OR3,V((0,1,.4)),False); face('Cabeca',[b0,tp,tb,s0,m0],MA3,V((0,1,.2)),False); face('Cabeca',[s0,tb,N[0][0],q0],OR5,Y,False); face('Cabeca',[tp,mr(tp),mr(tb),tb],MA3,Z,False,False); face('Cabeca',[tb,mr(tb),mr(N[0][0]),N[0][0]],OR5,-X,False,False)
_h=[f for f in F if f['p'] in('Cabeca','Focinho')]; _v=[p for f in _h for t_ in f['T'] for p in t_]; BC=BVHTree.FromPolygons(_v,[(k,k+1,k+2) for k in range(0,len(_v),3)])
nac=lambda a,b,o: (lambda q: BC.ray_cast(q+VIS*3,-VIS)[0]+VIS*o)(u(a,b,.2))
ol=[nac(a,b,.030) for a,b in ((300,249),(331,232),(331,262),(300,279))]; placa('Olho',ol,0x0c1014,Y*.004,False); placa('Narina',[nac(a,b,.004) for a,b in ((203,412),(206,403),(215,396),(223,410),(216,421))],0x25120f,Y*.003,False)
# orelhas
e=[u(309,45,.17),u(309,83,.11),u(312,137,.12),u(353,163,.35),u(350,113,.34),u(328,53,.25),u(371,113,.30),u(380,160,.33),u(376,176,.35)]; bk=[V((p.x-.20,p.y,p.z-.02)) for p in e[:3]]
face('Orelha',e[:6],OR2); face('Orelha',[e[5],e[4],e[6]],OR1); face('Orelha',[e[4],e[3],e[8],e[7],e[6]],OR4)
i_=[u(311,59,.172),u(325,64,.24),u(341,110,.31),u(341,148,.30),u(324,138,.19),u(318,105,.15)]; face('OrelhaDentro',[p+X*.012 for p in i_],0x7d3a26)
bt=V((e[0].x-.06,.20,e[0].z-.02)); face('Orelha',[e[0],e[5],bt],OR3,Z,False); face('Orelha',[e[5],e[6],bt],OR3,V((-1,.3,0)),False); face('Orelha',[e[6],e[7],e[8],V((e[7].x-.02,.14,e[7].z-.08)),bt],OR4,-X,False); face('Orelha',[e[0],bt,V((e[7].x-.02,.14,e[7].z-.08)),e[2],e[1]],OR4,-Y,False)
# ================= CRINA =================
def casco_(parte,pts,cor,auto=True,esp=False):
    import bmesh; bm=bmesh.new(); [bm.verts.new(p) for p in pts]; bmesh.ops.convex_hull(bm,input=bm.verts); bmesh.ops.dissolve_limit(bm,angle_limit=.09,verts=bm.verts[:],edges=bm.edges[:]); ce=sum(pts,V((0,0,0)))/len(pts)
    for f in bm.faces: P=[v.co.copy() for v in f.verts]; n=sum(P,V((0,0,0)))/len(P)-ce; face(parte,P,cor(f.normal) if callable(cor) else cor,n,auto,esp)
    bm.free()
corM=lambda n: MA1 if n.z>.35 else MA3 if n.y>.3 else MA2
t=[u(208,143,-.20)+VIS*.03,u(238,118,-.24),u(309,86,.17),u(312,133,.235)+VIS*.06,u(227,186,-.01)+VIS*.10,u(217,226,-.13)+VIS*.10,u(229,242,.02)+VIS*.12,u(281,205,.20)+VIS*.12,u(300,165,.235)+VIS*.10]; casco_('Topete',t+[V((1.14,-.26,3.56)),V((1.12,.2,3.50)),V((1.34,-.24,3.40))],corM,False)
A,B,C,D=u(351,84,0),u(443,118,0),u(498,183,0),u(529,255,.12); a,b=u(355,92,.10),u(400,120,.18); g1,g2,l1,l2,l3,l4=u(412,150,.275),u(404,158,.262),u(420,245,.335),u(441,208,.325),u(450,290,.345),u(462,278,.345)
face('Crina',[A,B,b,a],MA1); face('Crina',[B,C,b],MA1); face('Crina',[a,b,g1,g2],MA3); face('Crina',[b,l2,l1,g1],MA2); face('Crina',[b,C,l2],MA2); face('Crina',[C,D,l4,l3,l2],MA2)
E1,E2,E3=u(533,385,.24),u(482,405,.335),u(472,330,.342); s1,s2,s3,s4=u(468,322,.343),u(531,305,.18),u(532,318,.19),u(470,338,.342)
face('Crina',[l4,D,s2,s1],MA3); face('Crina',[s1,s2,s3,s4],0x26313c); face('Crina',[s4,s3,E1,E2],MA3); face('Crina',[D,u(545,297,.12),u(528,285,.16)],MA3)
dn=lambda p,d=.05:V((p.x-d,max(0,p.y-.13),p.z)); face('Crina',[D,V((D.x-.04,0,D.z)),V((E1.x-.02,0,E1.z)),E1],MA3,-X,False); face('Crina',[C,V((C.x-.01,0,C.z)),V((D.x-.04,0,D.z)),D],MA2,V((-1,0,.4)),False)
for q in ([g2,g1,l1],[l1,l2,l3],[l3,l4,E3,E2],[E2,E1,V((E1.x,0,E1.z))]): pass
face('Crina',[g1,l1,dn(l1),dn(g1)],MA3,V((.8,0,-.6)),False); face('Crina',[l2,l3,dn(l3),dn(l2)],MA3,V((1,0,-.2)),False); face('Crina',[l4,E2,dn(E2),dn(l4)],MA3,X,False); face('Crina',[E2,E1,V((E1.x,0,E1.z)),dn(E2)],MA3,-Z,False)
# ================= RABO =================
r0,r1,r2_=u(696,330,-.10),u(736,303,-.12),u(815,329,-.12); L0,L1,L2=u(742,333,.10),u(781,350,.13),u(857,373,.13); mrr=lambda p:V((p.x,-p.y,p.z)); w0=u(790,408,.13); w1=u(790,620,.125); w2=u(860,668,.125); w3=u(858,392,.13)
q0_,q1_,q2_=V((L0.x,.10,L0.z)),V((L1.x,.125,L1.z)),V((L2.x,.13,L2.z))
rz=[V((P3.x+.10,sg*.13,z_)) for sg in (1,-1) for z_ in (1.62,1.96)]; casco_('Rabo',[u(700,331,0),u(736,303,0)-Z*.012,q0_,q1_,mrr(q0_),mrr(q1_),w0-X*.02,mrr(w0)-X*.02]+rz,lambda n: MA1 if n.z>.3 else MA3,False)
K0,K1,K2=u(700,331,0),u(736,303,0),u(815,329,0)
face('Rabo',[K0,K1,q1_,q0_],MA1,V((0,.3,1))); face('Rabo',[K1,K2,q2_,q1_],MA1,V((0,.3,1))); face('Rabo',[K2,q2_,mrr(q2_)],MA2,-X,False,False)
cl=[]; a_,b_=[q1_],[q2_]
for f_ in (.16,.33,.52,.75,1): a_.append(w0.lerp(w1,(f_-.16)/.84)); b_.append(q2_.lerp(w2,f_))
for k in range(5): face('Rabo',[a_[k],a_[k+1],b_[k+1],b_[k]],(0x2f3b48,0x1f2a35,0x263240,0x1c2731,0x202b36)[k],Y); face('Rabo',[a_[k],a_[k+1],mrr(a_[k+1]),mrr(a_[k])],MA3,X,False,False); face('Rabo',[b_[k],b_[k+1],mrr(b_[k+1]),mrr(b_[k])],MA2,-X,False,False)
face('Rabo',[a_[5],b_[5],mrr(b_[5]),mrr(a_[5])],MA3,-Z,False,False); face('Rabo',[q0_,q1_,a_[1],V((P3.x+.05,.10,P3.z+.05))],MA3,Y,False)
# ================= SELA: tudo assentado na curva do lombo =================
SG=[V((0,y,z)) for y,z in SEC]; LS=[0]
for a_1,b_1 in zip(SG,SG[1:]): LS.append(LS[-1]+(b_1-a_1).length)
NR=[]
for i in range(len(SG)):
    n=V((0,0,0))
    for j in (i-1,i):
        if 0<=j<len(SG)-1: d=SG[j+1]-SG[j]; n+=V((0,-d.z,d.y)).normalized()
    NR.append(n.normalized() if i else Z.copy())
def sup(s,t):
    i=max(0,min(len(LS)-2,next((k for k in range(len(LS)-1) if s<=LS[k+1]),len(LS)-2))); f=(s-LS[i])/(LS[i+1]-LS[i]); return SG[i].lerp(SG[i+1],f)+NR[i].lerp(NR[i+1],f)*t
def xs_(px,py,t):   # pixel -> (x, s) sobre a sela
    tt=t if callable(t) else (lambda s:t)
    def e(s): p=sup(s,tt(s)); q=um((px,py),p.y); return q[2]-p.z
    g=np.linspace(0,LS[-3],60); v=[e(s) for s in g]
    for i in range(59):
        if v[i]*v[i+1]<=0: s=brentq(e,g[i],g[i+1]); break
    else: s=float(g[int(np.argmin(np.abs(v)))])
    return (float(um((px,py),sup(s,tt(s)).y)[0]),s)
def manta(parte,poly,cor,t,esp=.02,topo=True,auto=True,cor2=None):
    tt=t if callable(t) else (lambda s:t); pg=Polygon(poly).buffer(0); mp=lambda x,s,d=0: (lambda p:V((x,p.y,p.z)))(sup(s,tt(s)-d))
    for i in range(len(LS)-1):
        g=pg.intersection(box(-9,LS[i],9,LS[i+1]))
        for q in (getattr(g,'geoms',[g])):
            if q.is_empty or q.geom_type!='Polygon' or q.area<1e-5: continue
            co=list(q.exterior.coords)[:-1]; P=[mp(*k) for k in co]; m=sum(P,V((0,0,0)))/len(P); face(parte,P,cor,V((0,max(m.y,.001),(m.z-1.6)*1.0)),auto)
    co=list(pg.exterior.coords)[:-1]; ccw=pg.exterior.is_ccw
    for (x0,s0_),(x1,s1_) in zip(co,co[1:]+co[:1]):
        if s0_<1e-4 and s1_<1e-4: continue
        k=max(1,int(abs(s1_-s0_)/.12)); 
        for j in range(k):
            A_=(x0+(x1-x0)*j/k,s0_+(s1_-s0_)*j/k); B_=(x0+(x1-x0)*(j+1)/k,s0_+(s1_-s0_)*(j+1)/k); p,q=mp(*A_),mp(*B_); r_,o_=mp(*B_,esp),mp(*A_,esp); m=(p+q)/2; cn=pg.centroid; o=m-mp(cn.x,cn.y); face(parte,[p,q,r_,o_],cor2 or cor,o,False)
px=lambda L,t:[xs_(a,b,t) for a,b in L]
q=px([(496,415),(514,462),(541,599),(697,546)],.035); xf=q[0][0]+(q[0][0]-q[1][0])*q[0][1]/max(.05,(q[1][1]-q[0][1])); manta('Manta',[(xf,0)]+q+[(q[-1][0],0)],0x9b7a56,.035,.035)
q2=px([(508,415),(527,462),(549,545),(562,562),(585,568),(690,532),(697,520)],.055); manta('MantaEscura',[(xf-.06,0)]+q2+[(q2[-1][0],0)],0x2f211f,.055,.03)
tf=lambda s:.085+.07*max(0,1-s/.36)
q3=px([(527,405),(545,447),(560,482),(585,503),(603,509),(625,499),(645,472),(652,450),(645,425)],tf); xa,xb=q3[0][0]-.02,q3[-1][0]-.0
manta('Aba',[(xa,0)]+q3+[(xb,0)],0x8c5338,tf,.05)
tp2=lambda s:tf(s)+.014
q4=px([(545,447),(562,470),(588,488),(603,490),(620,484),(633,462),(636,440)],tp2); manta('Assento',[(xa-.03,0)]+q4+[(xb+.03,0)],0x64493c,tp2,.014)
q5=px([(526,403),(545,446),(603,420)],lambda s:tp2(s)+.006); manta('AssentoEscuro',[(xa-.012,.13)]+q5+[(q5[-1][0]+.06,.13)],0x3f2d29,lambda s:tp2(s)+.008,.008)
# arco (patilha) e loro
e1=u(646,365,.235); print('arco',tuple(round(k,3) for k in e1)); xk=e1.x; sb=xs_(657,445,.10); pb=sup(sb[1],.10)
AO=[(0,e1.z+.02),(.235,e1.z),(.335,e1.z-.13),(.425,e1.z-.36),(pb.y+.012,pb.z)]; AI=[(0,e1.z-.09),(.205,e1.z-.10),(.265,e1.z-.21),(.345,e1.z-.40),(pb.y-.03,pb.z)]
for k in range(4):
    (y0,z0),(y1,z1),(y2,z2),(y3,z3)=AO[k],AO[k+1],AI[k+1],AI[k]; x0,x1=xk+.0*k,xk; w_=.105; o=V((0,z0-z1,y1-y0)); f_=[V((xk,y,z)) for y,z in ((y0,z0),(y1,z1),(y2,z2),(y3,z3))]; b_2=[p-X*w_ for p in f_]
    face('Arco',f_,0x6b3522,X); face('Arco',b_2,0x6b3522,-X,False); face('Arco',[f_[0],f_[1],b_2[1],b_2[0]],0x8f5540 if k==0 else 0x74402a,o); face('Arco',[f_[3],f_[2],b_2[2],b_2[3]],0x4a251a,-o,False)
q6=px([(655,478),(660,540),(666,558),(677,550),(679,480)],.10); manta('Loro',q6,0x6b3521,.10,.03)
# correia azul com fivela, furo e ponta clara
yb=.392; f3=lambda L,cor,d=.022,y=yb,n='Correia': placa(n,[u(a,b,y) for a,b in L],cor,Y*d,True,True,True)
f3([(640,430),(652,428),(680,440),(700,445),(760,458),(795,464),(795,501),(760,500),(700,484),(680,478),(655,468)],0x3f4653); f3([(795,464),(819,468),(818,502),(795,501)],0x5a698c)
placa('Furo',[u(728+math.cos(i/7*6.28)*4,467+math.sin(i/7*6.28)*7,yb+.022) for i in range(7)],0x14171c,Y*.004,False)
def barra(L,y,d,cor=PRA,n='Fivela'): placa(n,[u(a,b,y) for a,b in L],cor,Y*d,False)
barra([(761,457),(774,459),(772,502),(759,502)],yb+.018,.022); barra([(759,476),(795,480),(794,484),(759,481)],yb+.030,.018)
yk=.42; barra([(653,442),(661,443),(661,480),(655,481)],yk,.03); barra([(653,470),(678,464),(681,472),(656,482)],yk,.03); barra([(673,440),(680,438),(681,470),(674,470)],yk,.03)
# argola grande, pino, tira
co=u(613,567,.435); torus('Argola',co,X,Z,.128,.024,PRA,esp=True); barra([(610,525),(613,524),(619,567),(616,572),(612,568)],.452,.018); placa('Tira',[u(a,b,.40) for a,b in ((585,508),(632,508),(634,560),(600,602),(589,642),(569,651),(565,640),(583,590))],0x2c1f1d,Y*.02,True)
# ================= PEITORAL, ARGOLA DO PEITO, CABEÇADA, RÉDEAS =================
xp=N[6][0].x+.022; up_=[ux(374,571,xp),u(402,566,.292),u(434,553,.348),u(481,513,.372),u(511,468,.378)]; lo_=[ux(377,596,xp),u(408,593,.292),u(441,585,.352),u(490,550,.374),u(519,500,.380)]
for i in range(4):
    m=(up_[i]+up_[i+1])/2; o=V((1,0,0)) if i==0 else V((.6,1,0)).normalized() if i==1 else V((.25,1,.1)).normalized(); placa('Peitoral',[up_[i],lo_[i],lo_[i+1],up_[i+1]],COU,o*.022)
ca=ux(354,578,xp+.035); torus('ArgolaPeito',ca,Y,Z,.118,.026,0xdcd9c8,esp=False)
face('Peitoral',[up_[0],lo_[0],mr(lo_[0]),mr(up_[0])],COU,X,False,False); 
g=.016
def fx(parte,A,B,cor,out):
    for i in range(len(A)-1): placa(parte,[A[i],B[i],B[i+1],A[i+1]],cor,out[i]*g,True,True,True)
oy=V((.3,1,.1)).normalized(); of=V((.75,0,.66)); od=V((.6,.6,.5)).normalized()
A_=[u(228,327,.160),u(248,340,.190),u(277,366,.198)]; B_=[u(212,353,.157),u(232,364,.187),u(262,389,.180)]; fx('Focinheira',A_,B_,COU2,[od,oy]); placa('Focinheira',[mr(A_[0]),mr(B_[0]),B_[0],A_[0]],0x74564a,of*g,True,False)
fx('Faceira',[u(366,204,.298),u(340,268,.306),u(277,364,.202)],[u(383,215,.300),u(352,281,.300),u(279,391,.190)],COU,[Y,oy])
A_=[u(312,138,.235),u(330,148,.265),u(358,163,.302),u(378,177,.312),u(400,153,.285)]; B_=[u(300,165,.225),u(326,179,.252),u(353,195,.290),u(383,215,.302),u(402,166,.275)]; placa('Testeira',[A_[0],B_[0],B_[1],A_[1]],0x55433a,od*g,True,False); fx('Testeira',A_[1:],B_[1:],0x55433a,[od,oy,Y])
ce=u(270,408,.215)
for r_,y0,y1,c_ in ((.078,-.03,.03,0xc9cabd),(.036,.03,.034,0x3a4744)):
    P=[ce+X*math.cos(i/6*2*math.pi+.3)*r_+Z*math.sin(i/6*2*math.pi+.3)*r_+Y*y0 for i in range(6)]; placa('Bridao',P,c_,Y*(y1-y0),False)
rl=[(265,424,.215),(272,470,.205),(290,520,.185),(318,560,.155),(343,586,.125)]; rr=[(281,428,.215),(291,478,.205),(312,522,.185),(342,556,.155),(367,572,.125)]
A_=[u(*p) for p in rl]; B_=[u(*p) for p in rr]
for i in range(4): placa('Redea',[A_[i],B_[i],B_[i+1],A_[i+1]],COU,V((.35,.9,0))*.030,True,True,True)
# ================= espelha, colore pela imagem e assa sombra leve =================
allv=[];allt=[]
for f in F:
    for t_ in f['T']: i=len(allv); allv+=t_; allt.append((i,i+1,i+2))
bv=BVHTree.FromPolygons(allv,allt)
def amostra(f):
    s=[]
    for t_ in f['T']:
        n=(t_[1]-t_[0]).cross(t_[2]-t_[0]); 
        if n.normalized().dot(VIS)<.12: continue
        for w in ((1/3,1/3,1/3),(.6,.2,.2),(.2,.6,.2),(.2,.2,.6),(.45,.45,.1),(.1,.45,.45),(.45,.1,.45)):
            p=t_[0]*w[0]+t_[1]*w[1]+t_[2]*w[2]
            if bv.ray_cast(p+VIS*.012,VIS)[0] is not None: continue
            x,y=P2(tuple(p),CAM); x,y=int(round(x)),int(round(y))
            if 2<x<1021 and 2<y<1021: s.append(np.median(REF[y-2:y+3,x-2:x+3].reshape(-1,3),0))
    if len(s)<2: return None
    k=np.median(np.array(s),0)/255; return None if k.min()>.93 else tuple(k)
OUT=[]; nA=0
for f in F:
    base=hexc(f['c']); col=base
    if f['a']:
        k=amostra(f)
        if k: col=tuple(k[i]*.72+base[i]*.28 for i in range(3)); nA+=1
    j=1+(R.random()-.5)*.05; col=tuple(min(1,x*j) for x in col)
    OUT.append((f['p'],f['T'],col,1))
    if f['e']: OUT.append((f['p'],[(mr(t_[0]),mr(t_[2]),mr(t_[1])) for t_ in f['T']],col,-1))
print('faces',len(F),'da imagem',nA,'triangulos',sum(len(o[1]) for o in OUT))

sm=lambda a,b,x: (lambda t:t*t*(3-2*t))(max(0,min(1,(x-a)/(b-a))))
def mix_(a,b,k): return {a:1-k,b:k} if 0<k<1 else {a if k<=0 else b:1}
zF,zf,zH,zh=PF[5][0].z,PF[1][0].z,h1[0].z,PH[1][0].z; print('joelho',round(zF,2),'casco',round(zf,2),'jarrete',round(zH,2))
def peso(p,v,lado):
    q=('L' if lado>0 else 'R')
    if p[0] in 'FH' and p[1:] in ('casco','quartela','meia','meia2','canela','coxa'):
        n='perna_%s%s_'%(p[0],q); zz=zF if p[0]=='F' else zH; zc_=zf if p[0]=='F' else zh; tr='corpo' if p[0]=='F' else 'garupa'
        if v.z>1.2: return mix_(n+'cima',tr,sm(1.2,1.55,v.z)*(.55 if p[0]=='F' else .8))
        if v.z>zz-.12: return mix_(n+'baixo',n+'cima',sm(zz-.12,zz+.12,v.z))
        return mix_('casco_%s%s'%(p[0],q),n+'baixo',sm(zc_-.05,zc_+.06,v.z))
    if p in ('Cabeca','Focinho','Olho','Narina','Orelha','OrelhaDentro','Topete','Focinheira','Faceira','Testeira','Bridao'): return {'cranio':1}
    if p in ('Pescoco','Crina','Peito'):
        if v.z<2.3: return mix_('corpo','cabeca',sm(1.75,2.3,v.z))
        if v.z<2.9: return mix_('cabeca','pescoco',sm(2.3,2.8,v.z))
        return mix_('pescoco','cranio',sm(2.85,3.2,v.z))
    if p=='Redea': return mix_('corpo','cranio',sm(1.6,2.3,v.z))
    if p=='Rabo': return mix_('cauda2','cauda',sm(1.0,1.5,v.z)) if v.z<1.75 else mix_('cauda','garupa',sm(1.95,2.1,v.z)*.7)
    if p in ('Garupa','Barril'): return mix_('garupa','corpo',sm(-.55,-.15,v.x))
    return {'corpo':1}
D=[]
for p,T,c_,e_ in OUT: D.append((p,[[tuple(v) for v in t_] for t_ in T],c_,e_,[[peso(p,v,1 if v.y>=0 else -1) if p[0] not in 'FH' or p in('Focinho','Focinheira','Faceira','Furo','Fivela') else peso(p,v,e_) for v in t_] for t_ in T]))
pickle.dump(D,open('malha.pkl','wb')); PV=dict(xF=(PF[5][0].x+PF[5][2].x)/2,xH=(h1[0].x+h1[2].x)/2,zF=zF,zf=zf,zH=zH,zh=zh); pickle.dump(PV,open('pv.pkl','wb'))
