import os;RZ=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
# Modelos do porto pirata: casas tortas de telha grossa, cais, mercado, farol, coqueiros e o navio.
import sys
src=open(RZ+'fonte/arte/modelos.py').read()
src=src.replace('0x2f7f86, 4','0x2f7f86, 4').replace('(sx*w*.76, 0, .04), 0x2f7f86)','(sx*w*.76, 0, .04), JN[0])').replace('k*h/5, .09), 0x24666d, 0)','k*h/5, .09), JN[1], 0)')
JN=[0x2f7f86,0x24666d]
exec(src[:src.index("# ---------------- plantas ----------------")])
R=random.Random(11)
MA,MA2,MA3=0x5e3524,0x4a2819,0x8a5a36
RB=0xf1ddb6
# ---------- ferramentas
def tri(m,a,b,c,cor,var=.05):
    k=1+(R.random()-.5)*2*var; co=hexc(cor) if isinstance(cor,int) else cor; m.t.append((V(a),V(b),V(c),tuple(min(1,x*k) for x in co)))
def quad(m,a,b,c,d,cor,var=.05):
    k=1+(R.random()-.5)*2*var; co=hexc(cor) if isinstance(cor,int) else cor; co=tuple(min(1,x*k) for x in co); m.t.append((V(a),V(b),V(c),co)); m.t.append((V(a),V(c),V(d),co))
def junta(m,o,pos=(0,0,0),ry=0,rx=0,rz=0,esc=1):
    x=Matrix.Translation(pos)@Euler((rx,ry,rz),'YXZ').to_matrix().to_4x4()@Matrix.Scale(esc,4)
    for a,b,c,co in o.t: m.t.append((x@a,x@b,x@c,co))
def viga(m,p,q,a,b,cor,var=.06,cima=(0,1,0)):
    p,q=V(p),V(q); d=(q-p).normalized(); u=V(cima); s=d.cross(u); s=s.normalized() if s.length>1e-4 else V((1,0,0)); u=s.cross(d).normalized(); s*=a/2; u*=b/2
    A=[p-s-u,p+s-u,p+s+u,p-s+u]; B=[x+(q-p) for x in A]; k=1+(R.random()-.5)*2*var; co=tuple(min(1,x*k) for x in hexc(cor))
    for i in range(4):
        j=(i+1)%4
        for t in ((A[i],B[j],A[j]),(A[i],B[i],B[j])): m.t.append((*t,co))
    for t in ((A[0],A[1],A[2]),(A[0],A[2],A[3]),(B[0],B[2],B[1]),(B[0],B[3],B[2])): m.t.append((*t,co))
def telhas(m,w,prof,yb,yt,c1,c2,z0=0,x0=0,fi=5,col=7,beiral=.45,so=None):   # telhas grandes, grossas e tortas
    H=yt-yb; L=math.hypot(prof,H); 
    for sg in ((1,-1) if so is None else (so,)):
        S=V((0,-H/L,sg*prof/L)); N=V((0,prof/L,sg*H/L)); top=V((x0,yt,z0))+N*.15; LT=L+beiral
        for q in range(8):
            a,b=-w/2+w*q/8,-w/2+w*(q+1)/8
            for r in range(4):
                u,v=LT*r/4,LT*(r+1)/4; A=[top+V((x,0,0))+S*y-N*.05 for x,y in ((a,u),(a,v),(b,v),(b,u))]; D=[p-N*.03 for p in A]
                quad(m,*(A if sg>0 else A[::-1]),MA2,0); quad(m,*(D[::-1] if sg>0 else D),MA,0)
        for i in range(fi-1,-1,-1):
            n=col+(i%2); ps=LT/fi
            for k in range(n):
                wu=w/n; u=(k+.5)*wu-w/2; s0=i*ps-.04; s1=(i+1)*ps+ps*.28+(R.random()-.5)*ps*.2; hw=wu*.5*(1.0+R.random()*.06); g=.05+R.random()*.035; e=.075+R.random()*.05; q=(R.random()-.5)*.05; bico=ps*(.02+R.random()*.16)
                X=V((1,0,0)); P=lambda a,s,h:top+X*(u+a)+S*s+N*h
                A=[(-hw,s0,.01),(hw,s0,.01),(hw,s1+q,g+e),(hw*.1*(R.random()-.5)*4,s1+bico,g+e+.01),(-hw,s1-q,g+e)]
                T=[P(*a) for a in A]; Bx=[P(a[0],a[1],max(-.02,a[2]-e)) for a in A]
                k0=1+(R.random()-.5)*.24; co=tuple(min(1,x*k0) for x in hexc(c1 if R.random()<.62 else c2)); F=[(T[0],T[4],T[3]),(T[0],T[3],T[2]),(T[0],T[2],T[1])]
                for a,b in ((2,3),(3,4),(1,2),(4,0)): F+=[(T[a],T[b],Bx[b]),(T[a],Bx[b],Bx[a])]
                for f in F: m.t.append((*(f if sg>0 else (f[0],f[2],f[1])),co))
    for k in range(col): m.caixa((w/col*1.05,.2,.42),(x0+(k+.5)*w/col-w/2,yt+.27,z0),c2,(0,0,(R.random()-.5)*.1),.05,var=.1)
def cal(cor,y0,h,f=.16): return lambda c,n:(*mix(tuple(x*.86 for x in hexc(cor)),hexc(cor),max(0,min(1,(c.y-y0)/max(.1,h)*1.3))),f)
def empena(m,w,prof,y,H,cor,z0=0,x0=0):
    for s in (-1,1): m.poli([(-prof,0),(prof,0),(0,H-.12)],-.08,.08,cal(cor,y-1,1),(x0+s*(w/2-.08),y,z0),(0,pi/2,0),.01)
def fachada(w,h,vaos,diag=(),alto=0,g=.2):   # vigas de madeira no plano z=0, base y=0
    f=Mod(); P=lambda x,y:(x+(R.random()-.5)*.05,y,.03)
    for i in range(vaos+1): x=-w/2+w*i/vaos; viga(f,P(x,0),P(x,h),g,.16,MA)
    for y in (g*.4,h-g*.4): viga(f,(-w/2-.05,y,.05),(w/2+.05,y,.05),.18,g,MA2)
    for i,s in diag: a=-w/2+w*i/vaos; b=a+w/vaos; viga(f,(a if s>0 else b,.1,.02),(b if s>0 else a,h-.1,.02),.12,g*.8,MA)
    if alto: viga(f,(0,h,.04),(0,h+alto*.94,.04),g,.16,MA); [viga(f,(s*w*.27,h,.03),(s*w*.02,h+alto*.62,.03),.12,g*.8,MA) for s in (-1,1)]
    return f
def corpo_(m,w,d,h,y=0,cor=RB,vaos=(3,2),diag=((),()),alto=0,x=0,z=0):
    
    for k in range(3): m.caixa((w,h/3+.01,d),(x,y+h*(k+.5)/3,z),cal(cor,y,h),bis=0,var=.012)
    junta(m,fachada(w,h,vaos[0],diag[0]),(x,y,z+d/2)); junta(m,fachada(w,h,vaos[0],diag[0]),(x,y,z-d/2),pi)
    for s in (-1,1): junta(m,fachada(d,h,vaos[1],diag[1],alto),(x+s*w/2,y,z),s*pi/2)
def pedras(m,w,d,h=.5,z=0,x=0):
    for s in (-1,1):
        n=max(3,int(w/1.05)); [m.caixa((w/n*1.02,h*(.8+R.random()*.4),.42),(x+(i+.5)*w/n-w/2,h*.4,z+s*d/2),(PD,PD2,0xb3a493)[R.randrange(3)],(0,(R.random()-.5)*.1,0),.08,torto=.08,var=.08) for i in range(n)]
        n=max(3,int(d/1.05)); [m.caixa((.42,h*(.8+R.random()*.4),d/n*1.02),(x+s*w/2,h*.4,z+(i+.5)*d/n-d/2),(PD,PD2,0xb3a493)[R.randrange(3)],(0,(R.random()-.5)*.1,0),.08,torto=.08,var=.08) for i in range(n)]
def chamine(m,x,z,y0,y1,l=.95):
    n=math.ceil((y1-y0)/.42); y1=y0+n*.42
    for i in range(n): m.caixa((l*(1-.02*i),.44,l*(1-.02*i)),(x+(R.random()-.5)*.05,y0+(i+.5)*.42,z+(R.random()-.5)*.05),(PD,PD2,0xb3a493)[i%3],(0,(R.random()-.5)*.2,0),.07,torto=.05)
    m.caixa((l*1.15,.22,l*1.15),(x,y1+.08,z),PD2,bis=.05); m.caixa((l*.6,.1,l*.6),(x,y1+.2,z),0x2a2326,bis=0)
def porta(m,x,y,z,w,h,cor,ry=0):
    p=Mod(); p.tabuas(w,h,(0,h/2,.02),cor,4,.1); [p.caixa((w,.12,.06),(0,h*k,.1),0x33282a) for k in (.22,.8)]; [p.caixa((.17,h+.1,.24),(s*(w/2+.06),h/2,.03),MA2) for s in (-1,1)]; p.caixa((w+.5,.2,.28),(0,h+.12,.03),MA2); p.ico(.07,(w*.34,h*.48,.12),0xe9b93f,0); p.caixa((w+.7,.16,.6),(0,-.02,.35),0xb3a493,bis=.05)
    junta(m,p,(x,y,z),ry)
def lanterna(m,p,e=1):
    x,y,z=p; m.caixa((.05*e,.2*e,.05*e),(x,y+.3*e,z),0x2a2326,bis=0); m.cil(.17*e,.04*e,.12*e,(x,y+.17*e,z),0x2a2326,6); m.cil(.11*e,.14*e,.24*e,(x,y,z),0xffd98a,6,var=0); m.cil(.15*e,.15*e,.05*e,(x,y-.13*e,z),0x2a2326,6)
def barril_(m,p,e=1,deit=0,cor=0x9a6234):
    b=Mod(); q=[(-.5,.30),(-.25,.38),(0,.41),(.25,.38),(.5,.30)]; 
    for (y0,r0),(y1,r1) in zip(q,q[1:]):
        for i in range(10): a,c=i/10*2*pi,(i+1)/10*2*pi; quad(b,(cos(a)*r0,y0,sin(a)*r0),(cos(a)*r1,y1,sin(a)*r1),(cos(c)*r1,y1,sin(c)*r1),(cos(c)*r0,y0,sin(c)*r0),(*mix(hexc(cor),hexc(MA),.3*(i%2)),.35),.05)
    for y,r in ((-.3,.375),(.3,.375)): b.cil(r+.015,r+.015,.08,(0,y,0),0x3f3b40,10)
    b.cil(.28,.28,.04,(0,.47,0),MA,10); b.cil(.28,.28,.04,(0,-.47,0),MA,10)
    junta(m,b,(p[0],p[1]+(.4*e if deit else .5*e),p[2]),R.random()*6,pi/2 if deit else 0,0,e)
def caixote(m,p,l=.75,ry=0,cor=MA3):
    b=Mod(); b.caixa((l*.94,l*.94,l*.94),(0,l/2,0),cor,bis=0)
    for s in (-1,1):
        for y in (.07,l-.07): b.caixa((l,.12,.05),(0,y,s*l/2),MA,bis=0); b.caixa((.05,.12,l),(s*l/2,y,0),MA,bis=0)
        viga(b,(-l*.42,.1,s*l*.49),(l*.42,l-.1,s*l*.49),.05,.1,MA)
        for x in (-1,1): b.caixa((.12,l,.12),(x*l*.45,l/2,s*l*.45),MA,bis=0)
    junta(m,b,p,ry)
def corda(m,p,r=.32):
    for k in range(4):
        for i in range(9): a,c=i/9*2*pi,(i+1)/9*2*pi; rr=r-.03*k; viga(m,(p[0]+cos(a)*rr,p[1]+.06+k*.085,p[2]+sin(a)*rr),(p[0]+cos(c)*rr,p[1]+.06+k*.085,p[2]+sin(c)*rr),.09,.09,0xd9bd84 if k%2 else 0xc9a86c)
def entorta(m,amp=.12,sag=.18,w=8,y0=0):   # nada certinho: paredes inclinadas e cumeeira cedida
    a=R.random()*6
    def f(p):
        h=max(0,p.y-y0); return V((p.x+amp*.12*h*sin(a)+sin(p.y*.9+a)*amp*.25,p.y-sag*(1-min(1,abs(p.x)/(w/2))**2)*min(1,max(0,h-2.5)/3),p.z+amp*.12*h*cos(a)+sin(p.y*.8+a*2)*amp*.25))
    m.t=[(f(a_),f(b_),f(c_),co) for a_,b_,c_,co in m.t]
VM,VM2=0xcf3f30,0xa92f28
AZ,AZ2=0x6f95bf,0x577aa6
CZ,CZ2=0x565462,0x45434f
OC,OC2=0xb98142,0x9a6733
VD,VD2=0x4c958c,0x3b7a75
M={}
def modelo(f): m=Mod(); f(m); M[f.__name__]=m; return f
# ---------- casas
JN[:]=[0x2f7f86,0x24666d]
@modelo
def taverna(m):
    pedras(m,8.6,6.4,.7); corpo_(m,8.2,6,2.9,.1,0xc9a57c,(4,3),((),((0,1),(2,-1)))); corpo_(m,8.9,6.8,2.5,3.0,RB,(5,3),(((0,1),(4,-1)),((0,1),(2,-1))),2.6)
    empena(m,8.7,3.4,5.5,2.75,RB); telhas(m,9.9,3.4,5.45,8.35,VM,VM2,fi=6,col=9)
    a=Mod(); corpo_(a,3.4,2.6,2.5,0,RB,(2,1),(((0,1),(1,-1)),((0,1),)),0); junta(m,a,(-2.0,3.0,3.6)); b=Mod(); empena(b,2.7,1.7,0,1.8,RB); telhas(b,3.6,1.7,-.05,1.95,VM,VM2,fi=4,col=4); junta(b,fachada(3.4,.1,1,(),1.8,.16),(-1.34,0,0),-pi/2); junta(m,b,(-2.0,5.5,3.4),pi/2)
    [m.poste(x,4.7,2.95,MA,.24) for x in (-3.6,-.4)]; [viga(m,(x,2.2,4.7),(x,3.0,3.6),.14,.16,MA) for x in (-3.6,-.4)]
    porta(m,-2.0,.35,3.02,1.35,2.2,0x7a3a26); m.janela(2.4,1.7,3.05,1.5,1.05,MA2); m.janela(-2.0,4.3,4.94,1.2,1.15,MA2); m.janela(2.3,4.3,3.45,1.1,1.1,MA2); m.janela(4.13,1.8,0,1.1,1,MA2,pi/2); m.janela(4.48,4.3,0,1.1,1.1,MA2,pi/2); m.janela(-4.48,4.3,0,1.1,1.1,MA2,-pi/2); m.janela(1.6,4.3,-3.44,1.1,1.1,MA2,pi)
    chamine(m,3.0,-1.2,5.6,9.3,1.1)
    viga(m,(.55,2.75,3.0),(.55,2.75,4.4),.12,.12,MA2); s=Mod(); s.caixa((1.15,.85,.09),(0,0,0),0x3d2116,bis=.04); 
    for q in (-1,1): s.caixa((.34,.42,.06),(-.06,-.03,q*.06),0xf2b941,bis=.03); s.caixa((.4,.14,.07),(-.06,.22,q*.06),0xfff4dc,bis=.04); s.caixa((.08,.28,.05),(.2,-.02,q*.06),0xf2b941,bis=0)
    junta(m,s,(.55,2.15,3.95),pi/2); [viga(m,(.55,2.7,z),(.55,2.5,z),.03,.03,0x2a2326) for z in (3.55,4.35)]
    lanterna(m,(-.85,2.2,3.35)); lanterna(m,(-3.15,2.2,3.35))
    barril_(m,(3.6,0,3.75)); barril_(m,(2.8,0,3.95),.9); barril_(m,(3.3,.95,3.85),.8); m.caixa((1.7,.12,.4),(.9,.48,3.75),MA3,bis=.03); [m.caixa((.12,.45,.34),(.9+s*.6,.22,3.75),MA) for s in (-1,1)]
    entorta(m,.3,.22,9)
JN[:]=[0x8a3426,0x6e281d]
@modelo
def ferraria(m):
    pedras(m,6.4,5.4,.9); corpo_(m,6,5,2.7,.1,0xa79480,(3,2),(((0,1),),()),2.8); empena(m,5.8,2.5,2.75,2.75,RB); telhas(m,7,2.5,2.7,5.6,CZ,CZ2,fi=6,col=7)
    porta(m,-1.6,.2,2.52,1.3,2.05,0x5a3a2a); m.janela(1.2,1.55,2.54,1.2,1,MA2); m.janela(-3.05,1.6,0,1,1,MA2,-pi/2); chamine(m,2.1,-1.0,3.6,7.0,1.15)
    # coberta da forja
    c=Mod(); [c.poste(x,z,2.6 if z>0 else 3.1,MA,.24) for x in (4.2,7.2) for z in (-2,2.1)]; viga(c,(3.2,2.6,2.1),(7.5,2.6,2.1),.2,.22,MA2); viga(c,(3.2,3.1,-2),(7.5,3.1,-2),.2,.22,MA2)
    telhas(c,4.7,4.6,2.45,3.3,CZ,CZ2,-2.35,5.4,fi=5,col=5,so=1,beiral=.3); m.t+=c.t
    for y in range(3): [m.caixa((.62,.38,1.5),(4.6+i*.58+(y%2)*.1,.2+y*.36,-.9),(PD,PD2)[(i+y)%2],bis=.06,torto=.04) for i in range(4)]
    for i in range(16): m.ico(.13,(4.7+R.random()*1.5,1.2,-.9+(R.random()-.5)*.9),(0xff7a22,0xffb53d,0x3a2f2e)[i%3],0,rui=.3)
    chamine(m,5.5,-1.7,1.3,5.2,1.2)
    m.cil(.36,.44,.62,(5.0,.31,1.0),MA3,9); m.caixa((.45,.2,.3),(5.0,.72,1.0),0x4a4e55); m.caixa((.95,.2,.34),(5.0,.92,1.0),0x5c626a,bis=.04); m.cil(.15,0,.45,(5.68,.93,1.0),0x5c626a,6,(0,0,-pi/2)); barril_(m,(6.7,0,1.2),.95)
    [viga(m,(3.12,2.2-.0*i,-1.6+i*.35),(3.12,1.3,-1.6+i*.35),.04,.04,0x6c727a) for i in range(5)]; lanterna(m,(3.6,2.25,2.1))
    [m.cil(.13,.13,1.3,(-3.6+(j%4)*.27+(j//4)*.13,.15+(j//4)*.24,3.4),0x8a5a36,7,(pi/2,0,0)) for j in range(9)]
    entorta(m,.22,.2,8)
@modelo
def estaleiro(m):
    [m.poste(x,z,4.2,MA,.32) for x in (-5,-1.7,1.7,5) for z in (-3.8,3.8)]
    for z in (-3.8,3.8): viga(m,(-5.4,4.2,z),(5.4,4.2,z),.28,.3,MA2)
    for x in (-5,-1.7,1.7,5): viga(m,(x,4.2,-4.1),(x,4.2,4.1),.24,.26,MA); viga(m,(x,4.2,0),(x,6.9,0),.22,.22,MA); [viga(m,(x,4.3,s*3.7),(x,6.8,0),.2,.22,MA) for s in (-1,1)]; [viga(m,(x,3.0,s*3.8),(x,4.2,s*2.6),.14,.18,MA) for s in (-1,1)]
    telhas(m,11.6,4.1,4.35,7.2,AZ,AZ2,fi=6,col=10,beiral=.7)
    m.tabuas(10.2,3.6,(0,1.95,-3.85),0x9a6a40,18)
    for i in range(17): m.caixa((.58,.12,7.6),(-4.9+i*.61,.12,0),0xa87646,bis=.02,var=.1)
    # barco em construção
    W=lambda z:1.25*(max(0,1-(abs(z)/3.3)**2.4))**.6; b=Mod()
    viga(b,(0,.75,-3.2),(0,.75,3.0),.2,.24,MA); viga(b,(0,.8,3.0),(0,2.1,3.6),.2,.22,MA); viga(b,(0,.8,-3.2),(0,1.9,-3.4),.2,.22,MA)
    for i in range(9):
        z=-2.7+i*.66; w=W(z); p=[(0,.85),(w*.6,.95),(w*.95,1.4),(w,2.0)]
        for s in (-1,1): [viga(b,(s*a[0],a[1],z),(s*c[0],c[1],z),.1,.12,0xd0a068,cima=(0,0,1)) for a,c in zip(p,p[1:])]
    for s in (-1,1):
        for f,y in ((.62,.98),(.86,1.2),(.99,1.5)):
            Z=[-3+i*.75 for i in range(9)]; [viga(b,(s*W(a)*f,y,a),(s*W(c)*f,y,c),.07,.24,0xc08a52) for a,c in zip(Z,Z[1:]) if not (y>1.4 and a>-.5)]
    [b.caixa((1.6,.6,.24),(0,.42,z),MA2) for z in (-2,.2,2.2)]; junta(m,b,(0,.1,0),pi/2)
    caixote(m,(4.3,.18,2.6),.8,.3); barril_(m,(4.4,.18,-2.6)); [m.caixa((3.2,.1,.3),(-3.1,.25+i*.11,3.0+(i%2)*.1),0xc99a62,(0,.03*i,0),.02,var=.1) for i in range(5)]
    lanterna(m,(-1.7,3.5,4.1)); entorta(m,.2,.25,11)
JN[:]=[0x4c7a78,0x3a5f5e]
@modelo
def trapiche(m):
    pedras(m,9.4,6.8,.7); corpo_(m,9,6.4,3.4,.1,0x9c7048,(4,2),(((0,1),(3,-1)),((0,1),(1,-1))),2.6); empena(m,8.8,3.2,3.45,2.6,0xa87a4e); telhas(m,10.2,3.2,3.4,6.2,OC,OC2,fi=6,col=9)
    for s in (-1,1): m.tabuas(1.25,2.5,(s*.66,1.4,3.27),0x4c7a78,4,.1); viga(m,(s*.1,.3,3.36),(s*1.2,2.5,3.36),.08,.16,0x376361)
    m.caixa((3.1,.24,.3),(0,2.8,3.28),MA2); [m.caixa((.2,2.7,.26),(s*1.42,1.4,3.28),MA2) for s in (-1,1)]
    m.janela(-3.2,1.9,3.26,1,1,MA2); m.janela(3.2,1.9,3.26,1,1,MA2)
    viga(m,(4.4,5.1,0),(6.3,5.1,0),.24,.26,MA2); viga(m,(4.6,3.9,0),(5.9,5.0,0),.16,.18,MA); viga(m,(6.05,5.0,0),(6.05,2.2,0),.04,.04,0xd9bd84); r=Mod(); caixote(r,(0,0,0),.85,.3); junta(m,r,(6.05,1.4,0))
    m.tabuas(1.3,1.6,(4.56,4.5,0),0x7a3a26,3,.1,(0,pi/2,0))
    caixote(m,(-3.9,0,4.1),.9,.2); caixote(m,(-2.95,0,4.2),.8,-.2); caixote(m,(-3.5,.9,4.15),.7,.5); barril_(m,(2.6,0,4.0)); barril_(m,(3.5,0,4.2)); lanterna(m,(1.75,2.5,3.5)); entorta(m,.24,.22,9.5)
JN[:]=[0x3d5f86,0x2f4a6b]
@modelo
def casap(m):
    pedras(m,5.9,4.9,.6); corpo_(m,5.5,4.5,2.6,.1,RB,(3,2),(((2,-1),),((0,1),)),2.6); empena(m,5.3,2.25,2.65,2.5,RB); telhas(m,6.5,2.25,2.6,5.3,OC,OC2,fi=6,col=6)
    porta(m,.9,.2,2.27,1.2,2.0,0x8a3426); m.janela(-1.4,1.55,2.29,1.1,1.0,MA2); m.janela(-2.8,1.6,0,1,1,MA2,-pi/2); m.janela(2.8,1.6,0,1,1,MA2,pi/2); m.janela(0,1.6,-2.29,1,1,MA2,pi); chamine(m,-1.8,-.9,3.6,6.3,.9)
    m.caixa((1.3,.26,.34),(-1.4,.86,2.5),MA3); [m.ico(.15,(-1.9+i*.25,1.05,2.5),(0xe5553d,0xf0c04a,0xe5553d,0xf7ead0)[i%4],0,rui=.3) for i in range(5)]; entorta(m,.28,.2,6)
JN[:]=[0xb8452f,0x933522]
@modelo
def casat(m):
    pedras(m,5,5,.6); corpo_(m,4.5,4.6,2.6,.1,0xd8b98f,(2,2),((),((0,1),)),0); corpo_(m,5.1,5.2,2.3,2.7,RB,(3,2),(((0,1),(2,-1)),((0,1),(1,-1))),3.0); empena(m,4.9,2.6,4.95,3.0,RB); telhas(m,6.1,2.6,4.9,8.1,VD,VD2,fi=6,col=6)
    porta(m,-.9,.2,2.32,1.15,2.0,0x3d5f86); m.janela(1.15,1.5,2.34,.95,.95,MA2); m.janela(0,3.85,2.65,1.05,1.05,MA2); m.janela(2.6,3.85,0,1.05,1.05,MA2,pi/2); m.janela(-2.6,3.85,0,1.05,1.05,MA2,-pi/2); chamine(m,1.4,-1.1,6.2,9.1,.85)
    lanterna(m,(.05,2.25,2.7)); entorta(m,.4,.2,5.5)
JN[:]=[0x3f8a86,0x2f6c69]
@modelo
def palafita(m):
    [m.poste(x+(R.random()-.5)*.1,z,5.2,MA,.26,-4) for x in (-2.7,0,2.7) for z in (-2.4,0,2.4,3.9)]
    for i in range(11): m.caixa((.54,.12,7.2),(-2.75+i*.55,1.25,.6),0xa87646,bis=.02,var=.12)
    corpo_(m,5.0,4.2,2.4,1.3,0xb98a58,(3,2),(((0,1),),((1,-1),)),2.0); empena(m,4.8,2.1,3.65,2.0,0xc79a66); telhas(m,6.2,2.1,3.6,5.8,0xd8b05c,0xb98d40,fi=6,col=7,beiral=.75)
    porta(m,-.9,1.35,2.12,1.1,1.9,0x3f8a86); m.janela(1.2,2.6,2.14,1,.95,MA2); m.janela(2.55,2.6,0,1,.95,MA2,pi/2); m.janela(-2.55,2.6,0,1,.95,MA2,-pi/2)
    for a,b in (((-2.8,4.15),(-.7,4.15)),((.7,4.15),(2.8,4.15)),((-2.8,2.4),(-2.8,4.15)),((2.8,2.4),(2.8,4.15))): viga(m,(a[0],2.1,a[1]),(b[0],2.1,b[1]),.1,.12,MA); viga(m,(a[0],1.7,a[1]),(b[0],1.7,b[1]),.07,.08,MA); [m.poste(p[0],p[1],.95,MA,.14,1.2) for p in (a,b)]
    # rede pendurada
    for i in range(7): viga(m,(.9+i*.28,2.1,4.24),(.9+i*.26+.1,1.0+.18*sin(i),4.3),.025,.025,0xe6d6b0)
    for k in range(4): viga(m,(.85,1.95-k*.25,4.25),(2.7,1.9-k*.24,4.27),.025,.025,0xe6d6b0)
    lanterna(m,(-2.0,2.9,2.3)); entorta(m,.22,.16,6)
def _barraca(m,c1,c2,tipo):
    [m.poste(x,z,2.7 if z<0 else 2.15,MA,.16) for x in (-1.7,1.7) for z in (-1.1,1.1)]; viga(m,(-1.8,2.7,-1.1),(1.8,2.7,-1.1),.12,.12,MA); viga(m,(-1.8,2.15,1.1),(1.8,2.15,1.1),.12,.12,MA)
    for i in range(8):
        a=-2+i*.5; b=a+.5; c=c1 if i%2 else c2; A=[(a,2.85,-1.3),(a,2.42,.3),(a,2.12,1.55)]; B=[(b,y,z) for _,y,z in A]
        for (p,q),(r,s) in zip(zip(A,A[1:]),zip(B,B[1:])): quad(m,p,q,s,r,c,.02); quad(m,[p[0],p[1]-.03,p[2]],[r[0],r[1]-.03,r[2]],[s[0],s[1]-.03,s[2]],[q[0],q[1]-.03,q[2]],c,.02)
        tri(m,A[2],((a+b)/2,1.78,1.57),B[2],c); tri(m,A[2],B[2],((a+b)/2,1.78,1.56),c)
    m.tabuas(3.3,.85,(0,.45,.95),MA3,8,.08); m.caixa((3.6,.1,1.1),(0,.92,.6),0xb98350,bis=.02)
    if tipo:
        for x,c in ((-1.15,0xe2542f),(0,0xf2bd3f),(1.15,0x7fae42)):
            m.caixa((.95,.2,.8),(x,1.05,.6),MA,bis=.02); [m.ico(.14,(x+((i%4)-1.5)*.21,1.2+(i//8)*.13,.4+(i//4%2)*.32),c,0,rui=.2) for i in range(11)]
    else:
        for x in (-1.1,0,1.1):
            m.caixa((.95,.12,.8),(x,1.02,.6),0xdfe9ea,bis=.02)
            for i in range(4): z=.32+i*.19; c=(0x7f9fb3,0xd98a6a,0x9fb7a6)[int(x+1.1)%3]; m.loft([((x-.3,1.12,z),.02,.05,0),((x-.12,1.12,z),.06,.07,0),((x+.12,1.12,z),.05,.06,0)],c,5) if False else m.ico(.1,(x,1.13,z),c,0,(2.6,.7,.8)); tri(m,(x+.2,1.13,z),(x+.38,1.13,z-.1),(x+.38,1.13,z+.1),c); tri(m,(x+.2,1.13,z),(x+.38,1.13,z+.1),(x+.38,1.13,z-.1),c)
    barril_(m,(-2.2,0,.6),.9); caixote(m,(2.2,0,.3),.7,.2); lanterna(m,(0,2.05,1.0),.9)
@modelo
def barraca(m): _barraca(m,0xc8402f,0xf7ead0,1)
@modelo
def barraca2(m): _barraca(m,0x3f7f9a,0xf7ead0,0)
JN[:]=[0x3d5f86,0x2f4a6b]
@modelo
def farol(m):
    f=lambda c,n:mix(hexc(0x7d6c5f),hexc(0xb7a795),n.y*.5+.5)
    [m.ico(1.5,(cos(a)*3.3,-.3,sin(a)*3.3),f,0,(1.3,.8,1.1),.4) for a in [i/8*2*pi for i in range(8)]]
    h=[0,2.6,5.2,7.8,10.4,12.6]; r=[2.5,2.2,1.95,1.72,1.52,1.4]
    for i in range(5): m.cil(r[i],r[i+1],h[i+1]-h[i],(0,(h[i]+h[i+1])/2,0),0xf3ead6 if i%2==0 else 0xc44a35,12,var=.03)
    m.cil(1.55,2.05,.4,(0,12.75,0),MA2,12); m.cil(2.1,2.1,.14,(0,13.0,0),0x8a5a36,12); m.cil(1.0,1.0,1.7,(0,13.9,0),0xffe29a,8,var=0); [m.caixa((.1,1.75,.1),(cos(a)*1.02,13.9,sin(a)*1.02),0x2f3a40,(0,-a,0),0) for a in [i/8*2*pi for i in range(8)]]; m.cil(1.5,.12,1.4,(0,15.45,0),VM,8); m.ico(.18,(0,16.2,0),0xe9b93f,0)
    for i in range(12): a,c=i/12*2*pi,(i+1)/12*2*pi; viga(m,(cos(a)*2,13.9,sin(a)*2),(cos(c)*2,13.9,sin(c)*2),.07,.07,0x2f3a40); m.caixa((.07,.9,.07),(cos(a)*2,13.5,sin(a)*2),0x2f3a40,bis=0)
    porta(m,0,.1,2.35,1.2,2.0,0x3d5f86); [m.caixa((.5,.8,.2),(0,y,rr),0xffdc8f,bis=.03) for y,rr in ((4.4,2.0),(8.8,1.62))]
    c=Mod(); pedras(c,4,3.6,.5); corpo_(c,3.7,3.2,2.1,.1,RB,(2,2),(((1,-1),),()),1.7); empena(c,3.5,1.6,2.15,1.6,RB); telhas(c,4.5,1.6,2.1,3.85,CZ,CZ2,fi=5,col=5); c.janela(0,1.3,1.64,.9,.85,MA2); entorta(c,.2,.12,4); junta(m,c,(-4.2,0,-.4))
# ---------- peças do porto
@modelo
def cais(m):   # módulo 4 x 4, piso em y=0
    for i in range(9): m.caixa((4.1+(R.random()-.5)*.35,.14,.42),((R.random()-.5)*.08,-.07+(R.random()-.5)*.02,-1.8+i*.45),(0xa87646,0x976437,0xb98753)[R.randrange(3)],(0,(R.random()-.5)*.03,(R.random()-.5)*.02),.02,var=.08)
    [m.caixa((.24,.26,4.0),(x,-.28,0),MA2,bis=.02) for x in (-1.6,1.6)]; m.caixa((4.2,.24,.24),(0,-.5,0),MA2,bis=.02)
    for x in (-2.0,2.0): m.cil(.2,.17,6.4,(x,-2.55,0),MA,7); m.cil(.23,.23,.3,(x,-.75,0),0xc9a86c,7); m.cil(.2,.15,.08,(x,.69,0),MA2,7)
@modelo
def barril(m): barril_(m,(0,0,0))
@modelo
def tralha(m): barril_(m,(0,0,0)); barril_(m,(.85,0,.15),.95); barril_(m,(.4,.0,.95),.9,1); caixote(m,(-1.05,0,.1),.85,.2); caixote(m,(-1.0,.85,.12),.65,-.3); corda(m,(-.5,0,1.1))
@modelo
def poste(m): m.poste(0,0,3.3,MA,.2); viga(m,(0,3.1,0),(.85,3.1,0),.12,.12,MA2); viga(m,(0,2.5,0),(.6,3.05,0),.08,.1,MA); lanterna(m,(.75,2.6,0),1.25); [m.caixa((.4,.3,.36),(cos(a)*.24,.1,sin(a)*.24),PD if a<2 else PD2,(0,a,0),.06) for a in (0,2,4)]
@modelo
def varal(m):   # peixe secando
    [m.poste(x,0,2.1,MA,.14) for x in (-1.6,1.6)]; viga(m,(-1.8,2.05,0),(1.8,2.05,0),.08,.1,MA)
    for i in range(8): x=-1.35+i*.385; m.ico(.15,(x,1.62,0),(0x8fb0bd,0xc88a64,0xa9bfae)[i%3],0,(.55,1.8,.4)); viga(m,(x,2.0,0),(x,1.85,0),.02,.02,0xe6d6b0); [tri(m,(x,1.42,0),(x-s*.12,1.2,0),(x+s*.12,1.2,0),0x8fb0bd) for s in (-1,1)]
@modelo
def ancora(m):
    c=0x4c5259; viga(m,(0,.1,0),(0,2.0,0),.16,.16,c); viga(m,(-.55,1.6,0),(.55,1.6,0),.13,.13,MA); P=[(-.95,.85),(-.6,.3),(0,.08),(.6,.3),(.95,.85)]; [viga(m,(*a,0),(*b,0),.15,.17,c) for a,b in zip(P,P[1:])]; [m.caixa((.3,.34,.12),(s*.95,.82,0),c,(0,0,s*.5),.02) for s in (-1,1)]
    [viga(m,(cos(a)*.2,2.2+sin(a)*.2,0),(cos(a+pi/4)*.2,2.2+sin(a+pi/4)*.2,0),.07,.07,c) for a in [i*pi/4 for i in range(8)]]
def casco_bote(m,L,W,H,c1,c2):
    f=lambda t:W*(max(0,1-abs(t)**2.6))**.55*(1 if t<0 else 1); n=9; Z=[-1+i*2/n for i in range(n+1)]; pr=[(0,0),(.62,.1),(.93,.45),(1,1)]
    def P(t,k,s): a,b=pr[k]; return (s*max(.05,f(t))*a,b*H+(abs(t)**2.4)*H*.45,t*L)
    for s in (-1,1):
        for a,b in zip(Z,Z[1:]):
            for k in range(3): q=[P(a,k,s),P(b,k,s),P(b,k+1,s),P(a,k+1,s)]; c=c2 if k==2 else c1; quad(m,*(q if s<0 else q[::-1]),c,.05); quad(m,*(q[::-1] if s<0 else q),0xb98753,.08)
            viga(m,P(a,3,s),P(b,3,s),.12,.1,MA)
@modelo
def bote(m):
    casco_bote(m,2.4,.85,.75,0x3f8a86,0xf1ddb6); [m.caixa((1.5 if abs(z)<1 else 1.1,.08,.35),(0,.5,z),0xc08a52,bis=.02) for z in (-1.3,-.1,1.1)]; [viga(m,(s*.35,.62,-1.6),(s*.5,.68,1.5),.07,.07,0xd0a068) for s in (-1,1)]; [m.caixa((.18,.05,.5),(s*.52,.7,1.6),0xd0a068,bis=.02) for s in (-1,1)]
@modelo
def pedrao(m):
    f=lambda c,n:mix(hexc(0x8f7a6d),hexc(0xe0cbb0),max(0,min(1,n.y*.5+.45)))
    for (r,p,e) in ((2.2,(0,.9,0),(1.15,.95,1)),(1.5,(2.0,.4,.8),(1.1,.9,1)),(1.3,(-1.8,.3,.9),(1.1,.8,1)),(1.0,(.4,.2,2.0),(1.3,.7,1))): m.ico(r,p,f,0,e,.55,(R.random()*3,R.random()*3,0),fr=.9)
def _coqueiro(m,curva,h,n):
    an=[]
    for i in range(9): t=i/8; an.append(((curva*t*t,-.3+t*h,0),.24-.1*t+(i%2)*.03,.24-.1*t+(i%2)*.03,pi/2))
    m.loft(an,lambda c,n:hexc(0xa98258 if int(c.y*2.4)%2 else 0x8d683f),7); top=V((curva,h-.35,0))
    for k in range(n):
        a=k/n*2*pi+R.random()*.25; up=(.55,.2,.85)[k%3]; d=V((cos(a),0,sin(a))); L=V((-sin(a),0,cos(a))); ant=None; T=2.5+R.random()*.4; c1,c2=(0x9ccb4a,0x74a83c) if k%2 else (0x7fb542,0x568f35)
        for i in range(6):
            t=i/5; c=top+d*(t*T)+V((0,up*2.4*t-2.9*t*t,0)); w=(.05,.36,.46,.42,.28,.02)[i]; r=(c+L*w-V((0,w*.55,0)),c,c-L*w-V((0,w*.55,0)))
            if ant: quad(m,ant[0],r[0],r[1],ant[1],c1,.06); quad(m,ant[1],r[1],r[2],ant[2],c2,.06)
            ant=r
    [m.ico(.19,top+V((cos(a)*.25,-.12,sin(a)*.25)),0x7a4a28,0) for a in (0,2.1,4.2)]
@modelo
def coqueiro(m): _coqueiro(m,1.1,5.6,10)
@modelo
def coqueiro2(m): _coqueiro(m,2.1,4.6,9)
@modelo
def pontinha(m):   # ponte de pedra e madeira sobre o riacho: 12 m em z, piso em y=0 nas pontas e .5 no meio
    Y=lambda z:.5*cos(z/6.2*pi/2)
    for i in range(27): z=-5.85+i*.45; m.caixa((3.2+(R.random()-.5)*.2,.13,.43),(0,Y(z)-.07,z),(0xa87646,0x976437,0xb98753)[i%3],(-atan(z),0,0) if False else (0,(R.random()-.5)*.04,0),.02,var=.08)
    for s in (-1,1):
        for i in range(5): z=-5.4+i*2.7; m.caixa((.2,2.6,.2),(s*1.6,Y(z)-.3,z),MA,bis=.03)
        for i in range(4): a,b=-5.4+i*2.7,-2.7+i*2.7; viga(m,(s*1.6,Y(a)+.9,a),(s*1.6,Y(b)+.9,b),.12,.14,MA2); viga(m,(s*1.6,Y(a)+.5,a),(s*1.6,Y(b)+.5,b),.08,.1,MA)
        viga(m,(s*1.3,-.35,-6),(s*1.3,.15,0),.2,.24,MA2); viga(m,(s*1.3,.15,0),(s*1.3,-.35,6),.2,.24,MA2)
# ---------- armas brancas (punho na origem, lâmina para +y, fio para +z) e o armeiro
ACO,ACO2,ACO3=0xb9c4cb,0xeef3f2,0x7d8891
LAT,LAT2=0xd9a53a,0xb07f26
def lamina(m,L,t=.028,c=(ACO,ACO2,ACO3),ponta=None):   # L: (y, costas z, bisel z, fio z)
    def lado(a,b,s):
        (y0,b0,m0,f0),(y1,b1,m1,f1)=a,b; h=s*t/2
        F=lambda *q:quad(m,*(q if s>0 else q[::-1]),c[0],.03); G=lambda *q:quad(m,*(q if s>0 else q[::-1]),c[1],.02)
        F((h,y0,b0),(h,y1,b1),(h,y1,m1),(h,y0,m0)); G((h,y0,m0),(h,y1,m1),(0,y1,f1),(0,y0,f0))
    for a,b in zip(L,L[1:]):
        for s in (-1,1): lado(a,b,s)
        h=t/2; quad(m,(-h,a[0],a[1]),(-h,b[0],b[1]),(h,b[0],b[1]),(h,a[0],a[1]),c[2],.03)
    for q,sg in ((L[0],-1),(L[-1],1)):
        y,b,mm,f=q; h=t/2; P=[(-h,y,b),(h,y,b),(h,y,mm),(0,y,f),(-h,y,mm)]
        for i in range(1,4): tri(m,*( (P[0],P[i+1],P[i]) if sg>0 else (P[0],P[i],P[i+1]) ),c[1] if sg>0 else c[2])
def cabo(m,P,cor,n=7):   # P: (y,z,raio)
    for (y0,z0,r0),(y1,z1,r1) in zip(P,P[1:]):
        for i in range(n):
            a,c=i/n*2*pi,(i+1)/n*2*pi; f=lambda y,z,r,t:(cos(t)*r*.82,y,z+sin(t)*r)
            quad(m,f(y0,z0,r0,a),f(y1,z1,r1,a),f(y1,z1,r1,c),f(y0,z0,r0,c),cor,.07)
    for (y,z,r),sg in ((P[0],-1),(P[-1],1)):
        for i in range(n):
            a,c=i/n*2*pi,(i+1)/n*2*pi; q=[(0,y,z),(cos(a)*r*.82,y,z+sin(a)*r),(cos(c)*r*.82,y,z+sin(c)*r)]; tri(m,*( (q[0],q[2],q[1]) if sg>0 else q ),cor)
def enrola(m,y0,y1,r,c1,c2,n=5,z=0):
    d=(y1-y0)/n
    for i in range(n): cabo(m,[(y0+i*d,z,r*.95),(y0+(i+.5)*d,z,r*1.08),(y0+(i+1)*d,z,r*.95)],c1 if i%2 else c2)
def fita(m,p,cor,s=1,k=3):
    x,y,z=p; a=V((x,y,z))
    for i in range(k):
        b=a+V((.012*s*(i%2),-.055,-.03*s+.012*i)); w=.024+.004*i; quad(m,a+V((0,0,w)),b+V((0,0,w)),b-V((0,0,w)),a-V((0,0,w)),cor,.06); quad(m,a-V((0,0,w)),b-V((0,0,w)),b+V((0,0,w)),a+V((0,0,w)),cor,.06); a=b
@modelo
def machadob(m):   # machado de abordagem: lâmina em meia-lua e gancho atrás
    cabo(m,[(-.16,-.012,.034),(-.12,-.008,.028),(.1,0,.026),(.34,.012,.025),(.58,.0,.028),(.66,0,.03)],0x8a5a36); cabo(m,[(-.2,-.014,.026),(-.16,-.012,.04),(-.13,-.01,.036)],LAT); enrola(m,-.1,.1,.031,0x2f7f86,0x24666d,5)
    lamina(m,[(.36,.13,.20,.225),(.40,.09,.215,.275),(.46,.045,.225,.30),(.53,.02,.225,.305),(.60,.035,.215,.29),(.67,.08,.20,.255),(.71,.13,.185,.205)],.034); m.caixa((.085,.17,.13),(0,.55,.0),0x59636b,bis=.02); m.caixa((.05,.09,.1),(0,.55,.07),0x7d8891,bis=.01)
    P=[(0,.58,-.05),(0,.60,-.13),(0,.55,-.2),(0,.46,-.215)]; [viga(m,a,b,.05-.012*i,.062-.016*i,ACO if i else 0x7d8891) for i,(a,b) in enumerate(zip(P,P[1:]))]; fita(m,(.03,.46,-.03),0xe9c25a); fita(m,(-.03,.47,-.035),0x2f7f86,.6,2)
@modelo
def porrete(m):   # madeira de naufrágio com cintas de ferro e tachas
    cabo(m,[(-.13,0,.026),(.12,.0,.03),(.3,.018,.043),(.46,.012,.062),(.6,-.01,.075),(.68,-.016,.066),(.72,-.016,.04)],0x9c7048,8); cabo(m,[(-.17,0,.03),(-.13,0,.036),(-.12,0,.028)],0x6b4428); enrola(m,-.11,.11,.034,0xd9bd84,0xc2a068,6)
    for y,z,r in ((.36,.016,.056),(.58,-.007,.08)): cabo(m,[(y-.022,z,r),(y+.022,z,r+.004)],0x59636b,8)
    for k in range(4): a=k/4*2*pi+.4; m.ico(.016,(cos(a)*.05,.47,.011+sin(a)*.061),LAT,0)
    for k in range(4): a=k/4*2*pi; m.ico(.013,(cos(a)*.068,.58,-.007+sin(a)*.084),LAT,0)
@modelo
def marreta(m):   # marreta de tanoeiro: tora com aros de ferro
    cabo(m,[(-.22,0,.03),(-.1,0,.027),(.3,.006,.026),(.6,0,.03),(.8,0,.032)],0x8a5a36); cabo(m,[(-.25,0,.028),(-.22,0,.037),(-.19,0,.03)],0x59636b); enrola(m,-.12,.09,.032,0x7a3426,0x5f281d,5); enrola(m,.2,.32,.031,0x7a3426,0x5f281d,3)
    h=Mod(); n=8
    for z,r,c in ((-.19,.098,0x9c7048),(0,.118,0xa87b50),(.19,.098,0x9c7048)): pass
    A=[(-.2,.092),(-.1,.114),(0,.12),(.1,.114),(.2,.092)]
    for (z0,r0),(z1,r1) in zip(A,A[1:]):
        for i in range(n): a,c=(i+.5)/n*2*pi,(i+1.5)/n*2*pi; quad(h,(cos(a)*r0,sin(a)*r0,z0),(cos(c)*r0,sin(c)*r0,z0),(cos(c)*r1,sin(c)*r1,z1),(cos(a)*r1,sin(a)*r1,z1),(0xa87b50,0x96683f)[i%2],.06)
    for z,s in ((-.2,-1),(.2,1)):
        for i in range(n): a,c=(i+.5)/n*2*pi,(i+1.5)/n*2*pi; q=[(0,0,z+s*.006),(cos(a)*.092,sin(a)*.092,z),(cos(c)*.092,sin(c)*.092,z)]; tri(h,*(q if s>0 else (q[0],q[2],q[1])),0xc79a66)
    for z in (-.145,.145): 
        for i in range(n): a,c=(i+.5)/n*2*pi,(i+1.5)/n*2*pi; viga(h,(cos(a)*.11,sin(a)*.11,z),(cos(c)*.11,sin(c)*.11,z),.045,.022,0x59636b,cima=(cos((a+c)/2),sin((a+c)/2),0))
    junta(m,h,(0,.7,0)); m.caixa((.05,.05,.05),(0,.835,0),0x59636b,bis=.01)
@modelo
def sabre(m):   # curvo, com concha de latão
    z=lambda y:-.17*max(0,y-.08)**1.7*1.0; Y=[.07,.2,.34,.48,.62,.74]; lamina(m,[(y,z(y)-.024,z(y)+.012,z(y)+.03) for y in Y]+[(.83,z(.83)-.026,z(.83)-.012,z(.83)+.004),(.89,z(.89)-.032,z(.89)-.03,z(.89)-.028)],.022)
    enrola(m,-.085,.055,.024,0x24505a,0x2f6f7a,6); cabo(m,[(-.125,-.006,.016),(-.105,-.004,.034),(-.085,0,.028)],LAT)
    C=[(0,.06,.02),(0,.075,.085),(0,.03,.125),(0,-.04,.12),(0,-.095,.07),(0,-.11,.015)]; [viga(m,a,b,.05 if i<3 else .03,.018,LAT if i%2 else LAT2) for i,(a,b) in enumerate(zip(C,C[1:]))]; m.cil(.062,.05,.022,(0,.06,0),LAT,9); viga(m,(0,.06,-.03),(0,.08,-.09),.03,.02,LAT); m.ico(.02,(0,.083,-.098),LAT,0); fita(m,(.0,-.12,-.012),0x8f2f28,.7,3)
@modelo
def cutelo(m):   # cutelo de peixeiro
    enrola(m,-.1,.08,.026,0x8a5a36,0x75492a,4); cabo(m,[(-.135,0,.022),(-.12,0,.034),(-.095,0,.028)],0x59636b); cabo(m,[(.075,0,.028),(.1,0,.031),(.11,0,.026)],LAT)
    lamina(m,[(.105,-.028,.03,.045),(.15,-.034,.105,.135),(.24,-.036,.122,.155),(.36,-.034,.125,.16),(.45,-.03,.115,.15),(.485,-.02,.07,.1)],.026)
    for s in (-1,1): m.cil(.016,.016,.006,(s*.0145,.41,.0),0x2a2f34,8,(0,0,pi/2)); [viga(m,(s*.0145,y,-.012),(s*.0145,y+.02,.075),.004,.006,ACO3,cima=(1,0,0)) for y in (.2,.25,.3)]
@modelo
def espada(m):   # espada curta, guarda em forma de âncora
    L=[(.06,.036),(.3,.034),(.55,.03),(.74,.024),(.86,.002)]; h=.016
    for (y0,w0),(y1,w1) in zip(L,L[1:]):
        for s in (-1,1):
            for d in (-1,1): q=[(s*h*(1 if y0<.8 else .4),y0,0),(s*h*(1 if y1<.8 else .15),y1,0),(0,y1,d*w1),(0,y0,d*w0)]; quad(m,*(q if s*d>0 else q[::-1]),ACO2 if d>0 else ACO,.03)
    [viga(m,(s*.0165,.08,0),(s*.0145,.5,0),.004,.012,ACO3,cima=(1,0,0)) for s in (-1,1)]
    G=[(-.125,.125),(-.105,.075),(-.055,.045),(0,.04),(.055,.045),(.105,.075),(.125,.125)]; [viga(m,(0,b,a),(0,d,c),.034,.03,LAT if i%2 else LAT2) for i,((a,b),(c,d)) in enumerate(zip(G,G[1:]))]; [m.poli([(-.03,-.005),(.03,-.005),(0,.045)],-.014,.014,LAT,(0,.12,s*.125),(0,pi/2,0),.003) for s in (-1,1)]; m.caixa((.04,.05,.06),(0,.045,0),LAT,bis=.01)
    enrola(m,-.095,.025,.023,0xefe2c4,0xd6c39a,5); cabo(m,[(-.13,0,.02),(-.115,0,.034),(-.095,0,.026)],LAT); m.ico(.024,(0,-.142,0),0x2f7f86,0)
@modelo
def alfanje(m):   # lâmina larga que abre na ponta
    lamina(m,[(.07,-.03,.018,.034),(.22,-.034,.022,.042),(.38,-.042,.034,.06),(.52,-.05,.052,.084),(.6,-.03,.06,.09),(.68,.0,.055,.078),(.745,.045,.052,.056)],.026)
    m.caixa((.05,.03,.15),(0,.058,.0),0x59636b,bis=.01); [m.ico(.027,(0,.058,s*.085),0x59636b,0) for s in (-1,1)]; enrola(m,-.09,.045,.026,0xe6dcc6,0xbfae8c,4); cabo(m,[(-.15,-.03,.014),(-.125,-.015,.034),(-.09,0,.028)],0x59636b); P=[(0,.05,.085),(0,-.02,.105),(0,-.1,.06),(0,-.13,-.005)]; [viga(m,a,b,.026,.018,0x59636b) for a,b in zip(P,P[1:])]
    for y,zc in ((.3,-.038),(.35,-.041),(.4,-.044)): m.caixa((.03,.016,.012),(0,y,zc),0x59636b,bis=0)
@modelo
def faca(m):   # faca de pesca
    enrola(m,-.075,.05,.021,0xc99a62,0xb58450,3); cabo(m,[(.045,0,.024),(.062,0,.026),(.07,0,.02)],LAT); cabo(m,[(-.1,0,.016),(-.09,0,.026),(-.073,0,.022)],LAT)
    lamina(m,[(.066,-.02,.008,.022),(.14,-.022,.012,.028),(.21,-.02,.01,.024),(.265,-.012,.0,.01),(.3,-.006,-.004,-.002)],.018); [m.caixa((.02,.01,.012),(0,.1+i*.024,-.026),ACO3,bis=0) for i in range(4)]
    a=[(cos(t)*.022,-.125+sin(t)*.028,0) for t in [i/6*2*pi for i in range(7)]]; [viga(m,p,q,.009,.009,0xb8452f,cima=(0,0,1)) for p,q in zip(a,a[1:])]
JN[:]=[0x8a3426,0x6e281d]
@modelo
def armeiro(m):
    pedras(m,6.9,5.5,1.0); corpo_(m,6.5,5.1,2.8,.1,0xb3a08b,(4,2),(((0,1),),((0,1),)),2.9); empena(m,6.3,2.55,2.85,2.85,RB); telhas(m,7.5,2.55,2.8,5.8,0x7a8f4e,0x63773d,fi=6,col=7)
    porta(m,-2.2,.2,2.57,1.2,2.05,0x3a3f46); m.janela(-3.3,1.6,-.3,1,1,MA2,-pi/2); chamine(m,-1.9,-1.1,3.9,6.9,.95)
    # balcão aberto com toldo e painel escuro para as armas
    m.caixa((3.5,2.0,.1),(1.25,1.75,2.58),0x4a2e20,bis=.02); [m.caixa((.18,2.3,.3),(1.25+s*1.8,1.6,2.62),MA2) for s in (-1,1)]; m.caixa((3.9,.2,.34),(1.25,2.8,2.62),MA2)
    for y in (1.35,1.95,2.5): m.caixa((3.4,.05,.06),(1.25,y,2.65),0x6b4630,bis=0)
    m.tabuas(3.6,.85,(1.25,.45,3.75),MA3,8,.08); m.caixa((3.9,.12,.75),(1.25,.95,3.65),0xb98350,bis=.02); [m.poste(x,4.35,2.35,MA,.18) for x in (-.65,3.15)]; viga(m,(-.8,2.35,4.35),(3.3,2.35,4.35),.14,.14,MA)
    for i in range(8):
        a=-.85+i*.525; b=a+.525; c=0x6f2a3a if i%2 else 0xf1e2c0; A=[(a,3.02,2.6),(a,2.62,3.7),(a,2.38,4.75)]; B=[(b,y,z) for _,y,z in A]
        for (p,q),(r,s) in zip(zip(A,A[1:]),zip(B,B[1:])): quad(m,p,q,s,r,c,.02); quad(m,*[(x,y-.03,z) for x,y,z in (p,r,s,q)],c,.02)
        tri(m,A[2],((a+b)/2,2.05,4.77),B[2],c); tri(m,A[2],B[2],((a+b)/2,2.05,4.76),c)
    # placa com espadas cruzadas
    viga(m,(-3.35,2.75,2.5),(-3.35,2.75,3.75),.12,.12,MA2); s=Mod(); s.cil(.5,.5,.1,(0,0,0),0x3d2116,10,(pi/2,0,0))
    for q in (-1,1):
        for t in (-1,1): viga(s,(-t*.28,-.28,q*.07),(t*.27,.3,q*.07),.07,.05,ACO2,cima=(0,0,1)); viga(s,(-t*.28-.09,-.28+t*.0+.14,q*.08),(-t*.28+.13,-.28+.04,q*.08),.05,.05,LAT,cima=(0,0,1)); m.ico(.001,(0,0,0),LAT,0)
    junta(m,s,(-3.35,2.1,3.2),pi/2); [viga(m,(-3.35,2.7,z),(-3.35,2.55,z),.03,.03,0x2a2326) for z in (3.0,3.4)]
    lanterna(m,(-.55,2.0,4.2),.9); lanterna(m,(-1.2,2.2,2.95)); barril_(m,(3.75,0,3.0),.95); caixote(m,(3.7,0,3.95),.7,.2); entorta(m,.22,.18,7)
@modelo
def boneco(m):   # boneco de palha para treinar
    m.poste(0,0,1.0,MA,.13); [viga(m,(cos(a)*.42,.05,sin(a)*.42),(0,.4,0),.09,.1,MA) for a in (0,pi/2,pi,3*pi/2)]
    cabo(m,[(.75,0,.17),(.95,0,.25),(1.25,0,.27),(1.45,0,.2)],0xd8b05c,8); viga(m,(-.62,1.32,0),(.62,1.32,0),.13,.13,0xc99a4a); cabo(m,[(1.5,0,.1),(1.6,0,.17),(1.76,0,.17),(1.87,0,.09)],0xe0bd6e,8)
    for y,r in ((.98,.265),(1.24,.285)): cabo(m,[(y-.025,0,r),(y+.025,0,r)],0x8a5a36,8)
    m.cil(.32,.36,.05,(0,1.84,0),0x6b4428,9); m.cil(.17,.2,.16,(0,1.93,0),0x6b4428,9); [m.ico(.03,(s*.07,1.7,.16),0x2a1d20,0) for s in (-1,1)]; m.cil(.15,.15,.03,(0,1.12,.27),0xb8452f,9,(pi/2,0,0)); [m.ico(.09,(s*.66,1.32,0),0xe0bd6e,0) for s in (-1,1)]
# ---------- navio (desenho nosso): brigue verde de velas ferrugem, com carranca de garça e emblema de caranguejo
STZ=[-11,-9.6,-8.2,-6.8,-5.5,-3.8,-2,0,2,4,5.4,6.6,7.8,9,10.2,11.2,12]
def ip(x,P):
    for (a,b),(c,d) in zip(P,P[1:]):
        if x<=c: return b+(d-b)*max(0,(x-a)/(c-a))
    return P[-1][1]
B_=lambda z:ip(z,[(-11,2.35),(-9,2.75),(-6,3.05),(-2,3.25),(2,3.25),(4,3.1),(6.6,2.65),(8.4,2.0),(10.2,1.15),(11.2,.62),(12,.07)])
SH=lambda z:2.25+(.0078 if z>0 else .0044)*z*z
KE=lambda z:ip(z,[(-11,-1.2),(-8,-1.5),(5,-1.5),(8.5,-1.25),(10.5,-.6),(11.4,.3),(12,1.4)])
FS=[(0,.07),(.13,.52),(.29,.84),(.46,.98),(.63,1.0),(.80,.985),(.90,.965),(1,.94)]
def H(z,s): return (B_(z)*ip(s,FS),KE(z)+(SH(z)-KE(z))*s,z)
def hx(z,y): return B_(z)*ip(max(0,min(1,(y-KE(z))/(SH(z)-KE(z)))),FS)
HC=[0x7c3b2c,0x7c3b2c,0x2b5450,0x234743,0x2b5450,0xe8d3a4,0x6b3a22]
CT=lambda z:4.12+.01*(z+5.5)**2
@modelo
def navio(m):
    for a,b in zip(STZ,STZ[1:]):
        for (s0,_),(s1,_),c in zip(FS,FS[1:],HC):
            p=[H(a,s0),H(b,s0),H(b,s1),H(a,s1)]; quad(m,*[(-x,y,z) for x,y,z in p],c,.06); quad(m,*p[::-1],c,.06)
        for s in (-1,1):
            for f,g,c in ((.72,.2,0xa9713d),(1.0,.16,0xb98147)): x0,y0,_=H(a,f); x1,y1,_=H(b,f); viga(m,(s*(x0+.03),y0,a),(s*(x1+.03),y1,b),.26 if f==1 else .18,g,c)
            if b<=-5.4:   # castelo de popa
                q=[(s*hx(a,9),SH(a),a),(s*hx(b,9),SH(b),b),(s*hx(b,9)*.95,CT(b),b),(s*hx(a,9)*.95,CT(a),a)]; md=lambda i,j:tuple((q[i][k]+q[j][k])/2 for k in range(3)); u,v=md(0,3),md(1,2)
                for w,c in (([q[0],q[1],v,u],0x2b5450),([u,v,q[2],q[3]],0x356660)): quad(m,*(w if s<0 else w[::-1]),c); quad(m,*(w[::-1] if s<0 else w),0xa9713d)
                viga(m,(q[3][0],q[3][1]+.04,a),(q[2][0],q[2][1]+.04,b),.3,.16,0xb98147)
            elif a>=-5.5:   # amurada por dentro
                yd=1.35 if b<=6.6 else 2.0; I=lambda z,y:(s*(hx(z,y)-.14),y,z)
                if SH(a)>yd: w=[I(a,yd),I(b,yd),I(b,SH(b)),I(a,SH(a))]; quad(m,*(w[::-1] if s<0 else w),0xa9713d,.08)
    # quilha, roda de proa e leme
    P=[(0,KE(z)-.12,z) for z in (-10.8,-6,0,5,8.5,10.5,11.4,12)]; [viga(m,a,b,.3,.34,0x5e3524) for a,b in zip(P,P[1:])]; viga(m,(0,1.2,12.0),(0,3.75,12.45),.34,.42,0xa9713d); viga(m,(0,-1.5,-11.35),(0,1.6,-11.25),.16,.8,0x5e3524,cima=(0,0,1))
    # popa com janelas
    w0,w1=2.35,2.2; C=[(-w0*.55,-.9,-11),(w0*.55,-.9,-11),(w0*.98,.6,-11),(w0*.94,SH(-11),-11),(w1*.95,CT(-11),-11),(-w1*.95,CT(-11),-11),(-w0*.94,SH(-11),-11),(-w0*.98,.6,-11)]
    for i in range(1,7): tri(m,C[0],C[i],C[i+1],0x2b5450,.03); tri(m,C[0],C[i+1],C[i],0xa9713d,.03)
    m.caixa((4.7,.2,.5),(0,1.55,-11.2),0xb98147); m.caixa((4.6,.2,.5),(0,3.15,-11.2),0xb98147); [m.caixa((.2,1.45,.4),(x,2.35,-11.15),0xb98147) for x in (-2.15,-1.1,0,1.1,2.15)]
    for x in (-1.62,-.55,.55,1.62): m.caixa((.86,1.25,.12),(x,2.35,-11.06),0xffd98a,bis=0,var=0); m.caixa((.06,1.25,.16),(x,2.35,-11.1),MA2,bis=0); m.caixa((.86,.06,.16),(x,2.45,-11.1),MA2,bis=0)
    m.caixa((4.4,.22,.3),(0,CT(-11)+.06,-11),0xb98147); [m.ico(.22,(s*2.15,CT(-11)+.3,-11),0xe9b93f,0) for s in (-1,1)]; viga(m,(0,CT(-11),-11.1),(0,5.0,-11.4),.12,.12,0x2a2326); lanterna(m,(0,5.35,-11.4),2.0)
    for s in (-1,1): 
        for z in (-9.6,-7.4): m.caixa((.12,.9,.95),(s*(hx(z,2.6)+.02),2.75,z),0xb98147,(0,s*.06,0),.02); m.caixa((.16,.62,.66),(s*(hx(z,2.6)+.03),2.75,z),0xffd98a,(0,s*.06,0),0,var=0); m.caixa((.2,.64,.05),(s*(hx(z,2.6)+.03),2.75,z),MA2,bis=0)
    # convés de tábuas
    def piso(z0,z1,y,folga=.12):
        n=int((z1-z0)/1.6)+1; Z=[z0+(z1-z0)*i/n for i in range(n+1)]
        for i in range(-8,8):
            c=(0xc08d56,0xb27f49,0xcc9a62)[i%3]
            for a,b in zip(Z,Z[1:]):
                wa,wb=hx(a,y)-folga,hx(b,y)-folga; g=lambda x,w:max(-w,min(w,x)); x0,x1=i*.42,(i+1)*.42
                if g(x0,wa)==g(x1,wa) and g(x0,wb)==g(x1,wb): continue
                quad(m,(g(x0,wa),y,a),(g(x0,wb),y,b),(g(x1,wb),y,b),(g(x1,wa),y,a),c,.05)
    piso(-5.5,6.6,1.35); piso(6.6,11.3,2.0,.1)
    for a,b in zip(STZ[:5],STZ[1:5]):
        for i in range(-8,8): g=lambda x,w:max(-w,min(w,x)); wa,wb=hx(a,9)*.96-.05,hx(b,9)*.96-.05; x0,x1=i*.42,(i+1)*.42; quad(m,(g(x0,wa),3.35,a),(g(x0,wb),3.35,b),(g(x1,wb),3.35,b),(g(x1,wa),3.35,a),(0xc08d56,0xb27f49,0xcc9a62)[i%3],.05)
    # parede da cabine, porta e escadas
    m.tabuas(5.8,2.0,(0,2.35,-5.52),0xa9713d,14,.1); m.caixa((6.1,.2,.3),(0,3.38,-5.45),0xb98147); p=Mod(); p.tabuas(1.0,1.65,(0,.85,.02),0xc4503a,4,.1); [p.caixa((.14,1.8,.2),(s*.56,.9,.03),MA2) for s in (-1,1)]; p.caixa((1.3,.16,.2),(0,1.78,.03),MA2); p.ico(.06,(.32,.85,.12),0xe9b93f,0); junta(m,p,(0,1.35,-5.46))
    lanterna(m,(.95,2.65,-5.25)); lanterna(m,(-.95,2.65,-5.25))
    for s in (-1,1):
        for i in range(7): t=(i+.5)/7; m.caixa((1.05,.1,.34),(s*2.1,1.35+2.0*t+.1,-3.4-2.1*t),0xcc9a62,bis=.02)
        for x in (1.56,2.64): viga(m,(s*x,1.4,-3.25),(s*x,3.45,-5.45),.1,.26,MA3)
        viga(m,(s*1.56,2.25,-3.3),(s*1.56,4.2,-5.4),.09,.1,MA); m.caixa((.1,.95,.1),(s*1.56,1.85,-3.3),MA,bis=.02)
    viga(m,(-1.56,4.2,-5.4),(1.56,4.2,-5.4),.14,.12,0xb98147); [m.caixa((.09,.8,.09),(x,3.8,-5.4),MA3,bis=.01) for x in (-1.56,-1.04,-.52,0,.52,1.04,1.56)]
    # proa: degrau, gurupés e carranca
    m.tabuas(5.0,.65,(0,1.67,6.6),0xa9713d,12,.1); m.caixa((1.7,.33,.4),(0,1.5,6.3),0xcc9a62,bis=.02)
    viga(m,(0,2.7,9.6),(0,5.4,17.4),.3,.3,0xa9713d); viga(m,(0,3.0,11.0),(0,3.35,12.4),.7,.5,0x6b3a22)
    m.loft([((0,2.6,12.6),.3,.34,.4),((0,3.0,13.1),.27,.32,.2),((0,3.55,13.35),.17,.19,-.9),((0,4.05,13.35),.14,.15,-1.2),((0,4.4,13.6),.17,.17,-.4),((0,4.42,13.9),.1,.1,0)],0xe9b93f,7); m.cil(.09,0,.9,(0,4.36,14.35),0xc98a2a,5,(pi/2,0,0)); [m.poli([(0,0),(1.0,.55),(1.5,1.2),(.4,.95)],-.05,.05,0xf2cf57,(s*.16,2.35,12.9),(0,s*.0+(-pi/2 if s>0 else -pi/2)+s*.35,0)) for s in (-1,1)]
    # mastros, vergas, cesto e enxárcias
    for z,h,r in ((-1.6,17.2,.3),(5.2,14.4,.26)):
        m.cil(r,r*.8,h*.62-1.0,(0,1.0+(h*.62-1.0)/2,z),0xa9713d,8); m.cil(r*.72,r*.4,h*.42,(0,h*.79,z),0xb98147,8); m.cil(r*1.35,r*1.35,.4,(0,1.55,z),0x6b3a22,8); [m.cil(r*1.12,r*1.12,.14,(0,y,z),0x3f3b40,8) for y in (3.4,5.0,h*.6)]
    m.cil(.62,.95,.8,(0,11.05,-1.6),0xa9713d,8); m.cil(1.0,1.0,.12,(0,11.45,-1.6),0xb98147,8); m.cil(.8,.8,.05,(0,11.47,-1.6),0x6b3a22,8)
    for z,y,l in ((-1.6,10.3,8.6),(-1.6,15.6,6.0),(5.2,9.1,7.2),(5.2,13.4,5.0)): viga(m,(-l/2,y,z+.3),(l/2,y,z+.3),.2,.2,0xb98147); [viga(m,(s*l*.48,y,z+.3),(0,y+1.3,z),.035,.035,0x4a3a2c) for s in (-1,1)]
    for z,y in ((-1.6,10.6),(5.2,9.4)):
        for s in (-1,1):
            b=[(s*(hx(z+d,SH(z+d))+.1),SH(z+d)+.05,z+d-.5) for d in (-1.0,0,1.0)]; t=(s*.25,y,z); [viga(m,q,t,.045,.045,0x4a3a2c) for q in b]
            for k in range(1,9): f=k/9.5; a_,c_=[tuple(q[i]+(t[i]-q[i])*f for i in range(3)) for q in (b[0],b[2])]; viga(m,a_,c_,.035,.035,0xc9a86c)
    viga(m,(0,14.0,5.2),(0,5.3,17.1),.04,.04,0x4a3a2c); viga(m,(0,16.8,-1.6),(0,13.6,5.2),.04,.04,0x4a3a2c); [viga(m,(0,16.6,-1.6),(s*2.1,4.3,-10.6),.04,.04,0x4a3a2c) for s in (-1,1)]
    # porão, bagagem e portinholas dos canhões
    m.caixa((2.4,.24,2.0),(0,1.45,1.8),MA2); [viga(m,(-1.0+i*.4,1.6,.95),(-1.0+i*.4,1.6,2.65),.12,.08,0xb98147) for i in range(6)]; [viga(m,(-1.1,1.62,1.1+i*.36),(1.1,1.62,1.1+i*.36),.12,.08,0xa9713d,cima=(0,1,0)) for i in range(5)]
    barril_(m,(-.75,1.35,-4.9),.85); barril_(m,(.8,1.35,-4.95),.85); corda(m,(.9,2.0,8.0)); caixote(m,(-.8,2.0,7.9),.6,.3)
    for s in (-1,1):
        for z in (-.6,1.6,3.7): x=hx(z,1.9); m.caixa((.14,.66,.78),(s*(x+.02),1.86,z),0xb98147,bis=.02); m.caixa((.2,.44,.54),(s*(x+.02),1.86,z),0x201a1c,bis=0); m.caixa((.06,.5,.74),(s*(x+.26),2.24,z),0xc4503a,(0,0,s*1.15),.02)
        viga(m,(s*1.2,2.2,10.6),(s*1.7,2.1,10.4),.14,.14,MA); 
    a=Mod(); ancora_=M['ancora']; junta(m,ancora_,(1.75,.3,10.0),.75,0,0,.75); junta(m,ancora_,(-1.75,.3,10.0),-.75,0,0,.75)
def vela(m,wt,wb,h,cor,cor2,emb=False,bel=1.15):   # presa na verga (y=0), barriga para a frente
    nu,nv=7,6
    def P(u,v,d=0): w=(wt+(wb-wt)*v)/2; x=(u*2-1)*w; k=(1-(u*2-1)**2*.55); return V((x,-h*v+(.55*(1-(u*2-1)**2) if v>.99 else .55*(1-(u*2-1)**2)*v**3),bel*sin(min(1,v*1.02)*pi*.86)*k+d))
    for i in range(nu):
        for j in range(nv):
            c=cor2 if (i in (0,nu-1) and cor2!=cor) or j==nv-1 and cor2!=cor else cor; quad(m,P(i/nu,(j+1)/nv),P((i+1)/nu,(j+1)/nv),P((i+1)/nu,j/nv),P(i/nu,j/nv),c,.035)
    if emb:
        cr=0xf4e6c4
        def pol(pts,c=cr):
            for d in (.07,-.07):
                q=[P(.5+x/wb,.52-y/h,d) for x,y in pts]
                for i in range(1,len(q)-1): m.t.append((q[0],q[i],q[i+1],hexc(c)) if d>0 else (q[0],q[i+1],q[i],hexc(c)))
        E=[(cos(a)*1.15,sin(a)*.72-.2) for a in [i/12*2*pi for i in range(12)]]; 
        for i in range(12): pol([(0,-.2),E[i],E[(i+1)%12]])
        for s in (-1,1):
            F=lambda L:L if s>0 else [(-x,y) for x,y in L][::-1]
            pol(F([(.85,.2),(1.45,.62),(1.3,.82),(.7,.42)])); pol(F([(1.2,.62),(1.75,.7),(1.95,1.2),(1.62,1.72),(1.55,1.2),(1.2,1.1)])); pol(F([(1.2,1.1),(1.42,1.22),(1.38,1.75),(1.08,1.4)]))
            for k in range(3): y=-.25-k*.24; pol(F([(1.0-.16*k,y+.07),(1.72-.2*k,y+.05-.1*k),(1.95-.25*k,y-.5-.05*k),(1.55-.2*k,y-.13-.1*k),(1.0-.18*k,y-.09)]))
            pol(F([(.28,.4),(.42,.4),(.42,.8),(.28,.8)])); pol([(s*.35+cos(a)*.17,.88+sin(a)*.17) for a in [i/6*2*pi for i in range(6)]]); pol([(s*.4+cos(a)*(.15 if s>0 else .23),-.02+sin(a)*(.16 if s>0 else .21)) for a in [i/6*2*pi for i in range(6)]],0x7a2a20 if s>0 else 0x2a1d20)
        pol([(-1.05,.32),(-.98,.42),(.62,.5),(.6,.4)],0x2a1d20); pol([(-.4,-.62),(0,-.47),(.4,-.62),(.32,-.68),(0,-.57),(-.32,-.68)],0x7a2a20)
FE,CM=0xb8452f,0xf1e2c0
@modelo
def vela1(m): vela(m,8.0,8.6,5.4,FE,0x9c3626,True,1.35)
@modelo
def vela2(m): vela(m,5.6,7.8,4.5,CM,FE,bel=1.0)
@modelo
def vela3(m): vela(m,6.6,7.2,4.7,CM,FE,bel=1.15)
@modelo
def vela4(m): vela(m,4.6,6.4,3.8,FE,0x9c3626,bel=.9)
@modelo
def bujarrona(m):   # triângulo da proa
    A,B,C=V((0,12.2,6.4)),V((0,5.0,16.6)),V((0,4.4,7.4)); n=5
    def P(i,j): a,b=i/n,j/n; p=A*(1-a-b)+B*a+C*b; return p+V((sin(pi*min(1,(a+b)))*0+4.2*a*b*1.1+(1-a-b)*b*1.6,0,0))
    for i in range(n):
        for j in range(n-i):
            tri(m,P(i,j),P(i+1,j),P(i,j+1),CM,.04)
            if i+j<n-1: tri(m,P(i+1,j),P(i+1,j+1),P(i,j+1),CM,.04)
@modelo
def flamula(m):
    X=[(0,.42),(.7,.4),(1.4,.33),(2.1,.24),(2.9,.02)]
    for (a,h),(b,k) in zip(X,X[1:]): quad(m,(0,-h+sin(a*2)*.1,-a),(0,-k+sin(b*2)*.1,-b),(0,k+sin(b*2)*.1,-b),(0,h+sin(a*2)*.1,-a),0x2c2229,.05)
@modelo
def timao(m):   # roda do leme, eixo em z, centro na origem
    for i in range(12): a,c=i/12*2*pi,(i+1)/12*2*pi; viga(m,(cos(a)*.62,sin(a)*.62,0),(cos(c)*.62,sin(c)*.62,0),.12,.12,0xa9713d,cima=(0,0,1))
    for i in range(8): a=i/8*2*pi; viga(m,(0,0,0),(cos(a)*.88,sin(a)*.88,0),.06,.06,0xcc9a62,cima=(0,0,1))
    m.cil(.15,.15,.18,(0,0,0),0xe9b93f,8,(pi/2,0,0))
@modelo
def timaope(m): m.caixa((.36,1.05,.5),(0,.52,0),0x6b3a22,bis=.05); m.caixa((.44,.12,.58),(0,1.05,0),0xb98147,bis=.04)
@modelo
def canhao(m):   # cano para +z, chão em y=0
    m.caixa((.52,.26,1.05),(0,.34,-.1),0xa04a34,bis=.04); [m.caixa((.12,.34,.75),(s*.24,.55,-.1),0xa04a34,bis=.04) for s in (-1,1)]; [m.cil(.17,.17,.12,(s*.34,.17,z),MA2,8,(0,0,pi/2)) for s in (-1,1) for z in (-.45,.25)]
    m.cil(.2,.14,1.55,(0,.66,.35),0x3a3d44,9,(pi/2,0,0)); m.cil(.18,.18,.12,(0,.66,1.1),0x4c5259,9,(pi/2,0,0)); m.cil(.1,.1,.02,(0,.66,1.165),0x141216,8,(pi/2,0,0)); m.cil(.225,.225,.1,(0,.66,-.05),0x4c5259,9,(pi/2,0,0)); m.ico(.1,(0,.66,-.52),0x4c5259,0)
@modelo
def bala_(m): m.ico(.16,(0,0,0),0x2a2a30,1,var=0)
# ---------- embarcações pequenas: botinho a remo e barco de uma vela (frente para +z, linha d'água em y=0)
@modelo
def botinho(m):
    b=Mod(); L,W,H=2.15,.86,.74; MEL,MEL2=0xd9973f,0xc07f33
    f=lambda t:W*(max(0,1-abs(t)**2.6))**.55*(1 if t>-.6 else 1.0+.35*(-.6-t)); Z=[-1+i*2/12 for i in range(13)]; pr=[(0,0),(.6,.08),(.86,.32),(.96,.62),(1,1)]
    def P(t,k,s): a,c=pr[k]; return (s*max(.05,f(t))*a,c*H+(abs(t)**2.4)*H*(.42 if t>0 else .2),t*L)
    for s in (-1,1):
        for a,c in zip(Z,Z[1:]):
            for k in range(4):
                q=[P(a,k,s),P(c,k,s),P(c,k+1,s),P(a,k+1,s)]; quad(b,*(q if s<0 else q[::-1]),(0xf1e4c8,0xf1e4c8,0xc23a2c,0xcf4733)[k],.04); quad(b,*(q[::-1] if s<0 else q),MEL2,.07)
            viga(b,P(a,4,s),P(c,4,s),.17,.11,MEL)
        for z in (-1.35,-.75,.8,1.4): t=z/L; q=[P(t,k,s) for k in (2,3,4)]; [viga(b,(u[0]*.95,u[1],u[2]),(v[0]*.95,v[1],v[2]),.07,.05,MEL) for u,v in zip(q,q[1:])]
    fw=lambda z:.86*(max(0,1-abs(z/2.15)**2.6))**.55*.8
    Z=[-1.95+i*.39 for i in range(11)]
    for i in range(-3,3):
        for a,c in zip(Z,Z[1:]):
            g=lambda x,w:max(-w,min(w,x)); wa,wb=fw(a),fw(c); x0,x1=i*.28,(i+1)*.28
            if g(x0,wa)==g(x1,wa) and g(x0,wb)==g(x1,wb): continue
            quad(b,(g(x0,wa),.33,a),(g(x0,wb),.33,c),(g(x1,wb),.33,c),(g(x1,wa),.33,a),(0xc08d56,0xb27f49,0xcc9a62)[i%3],.06)
    [b.caixa((1.5 if abs(z)<1 else 1.12,.08,.34),(0,.6,z),MEL,bis=.02) for z in (-1.15,-.1,1.15)]
    for s in (-1,1): b.caixa((.13,.09,.3),(s*.84,.8,.42),0x8b9196,bis=.02); [viga(b,(s*.84,.8,z),(s*.84,1.02,z),.055,.055,0x8b9196) for z in (.33,.51)]
    viga(b,(0,.0,1.95),(0,.7,2.24),.15,.17,MEL); viga(b,(0,.68,2.23),(0,1.3,2.3),.15,.17,MEL); corda(b,(0,.42,1.55),.18); caixote(b,(.05,.34,-1.62),.32,.3)
    junta(m,b,(0,-.2,0))
@modelo
def remo(m):   # eixo na forquilha, pá para +x
    viga(m,(-.6,0,0),(1.15,0,0),.075,.075,0xd9973f); m.ico(.065,(-.62,0,0),0xd9973f,0); m.caixa((.16,.05,.16),(1.17,0,0),0xd9973f,bis=.02); m.caixa((.5,.04,.27),(1.48,0,0),0xe0a34c,bis=.016); m.caixa((.05,.05,.28),(1.68,0,0),0xf1e4c8,bis=.01)
ZV=[-3.8,-3.2,-2.4,-1.4,0,1.2,2.2,3.0,3.6,4.0]
BV=lambda z:ip(z,[(-3.8,.98),(-3.2,1.16),(-2,1.36),(0,1.44),(1.2,1.33),(2.2,1.04),(3.0,.64),(3.6,.28),(4.0,.05)])
SV=lambda z:.98+(.036 if z>0 else .02)*z*z
KV=lambda z:ip(z,[(-3.8,-.22),(-2,-.5),(1.8,-.5),(3.0,-.3),(3.6,.12),(4.0,.75)])
def HV(z,s): return (BV(z)*ip(s,FS),KV(z)+(SV(z)-KV(z))*s,z)
def hv(z,y): return BV(z)*ip(max(0,min(1,(y-KV(z))/(SV(z)-KV(z)))),FS)
@modelo
def barco1(m):
    HCV=[0x7c3b2c,0x7c3b2c,0x7c3b2c,0x2f6f86,0x3a7f96,0x3a7f96,0xf1ddb6]
    for a,b in zip(ZV,ZV[1:]):
        for (s0,_),(s1,_),c in zip(FS,FS[1:],HCV):
            p=[HV(a,s0),HV(b,s0),HV(b,s1),HV(a,s1)]; quad(m,*[(-x,y,z) for x,y,z in p],c,.06); quad(m,*p[::-1],c,.06)
        for s in (-1,1):
            x0,y0,_=HV(a,1); x1,y1,_=HV(b,1); viga(m,(s*(x0+.01),y0,a),(s*(x1+.01),y1,b),.16,.11,0xb98147)
            x0,y0,_=HV(a,.8); x1,y1,_=HV(b,.8); viga(m,(s*(x0+.02),y0,a),(s*(x1+.02),y1,b),.09,.1,0xa9713d)
            I=lambda z,y:(s*(hv(z,y)-.09),y,z); w=[I(a,.4),I(b,.4),I(b,SV(b)),I(a,SV(a))]; quad(m,*(w[::-1] if s<0 else w),0xb98753,.07)
    P=[(0,KV(z)-.05,z) for z in (-3.7,-2,0,1.8,3.0,3.6,4.0)]; [viga(m,a,b,.14,.16,0x5e3524) for a,b in zip(P,P[1:])]; viga(m,(0,.6,4.0),(0,1.95,4.22),.15,.2,0xa9713d); m.ico(.13,(0,2.05,4.24),0xe9b93f,0)
    w=BV(-3.8); C=[(-w*.5,-.15,-3.8),(w*.5,-.15,-3.8),(w*.98,.42,-3.8),(w*.95,SV(-3.8),-3.8),(-w*.95,SV(-3.8),-3.8),(-w*.98,.42,-3.8)]
    for i in range(1,5): tri(m,C[0],C[i],C[i+1],0x2f6f86,.03); tri(m,C[0],C[i+1],C[i],0xb98753,.03)
    m.caixa((1.95,.12,.18),(0,SV(-3.8)+.02,-3.8),0xb98147,bis=.02)
    # piso, bancos e castelinho de proa
    for i in range(-4,4):
        c=(0xc08d56,0xb27f49,0xcc9a62)[i%3]; Z=[-3.72,-2.4,-1.2,0,1.2,2.4,3.2]
        for a,b in zip(Z,Z[1:]):
            wa,wb=hv(a,.42)-.06,hv(b,.42)-.06; g=lambda x,w:max(-w,min(w,x)); x0,x1=i*.36,(i+1)*.36
            if g(x0,wa)==g(x1,wa) and g(x0,wb)==g(x1,wb): continue
            quad(m,(g(x0,wa),.42,a),(g(x0,wb),.42,b),(g(x1,wb),.42,b),(g(x1,wa),.42,a),c,.05)
    Z=[2.35,2.9,3.4,3.85]
    for a,b in zip(Z,Z[1:]):
        for i in range(-3,3): g=lambda x,w:max(-w,min(w,x)); wa,wb=hv(a,1.02)-.05,hv(b,1.02)-.05; x0,x1=i*.36,(i+1)*.36; quad(m,(g(x0,wa),1.02,a),(g(x0,wb),1.02,b),(g(x1,wb),1.02,b),(g(x1,wa),1.02,a),(0xc08d56,0xcc9a62)[i%2],.05)
    m.tabuas(1.75,.6,(0,.72,2.34),0xa9713d,5,.07)
    m.caixa((2.35,.09,.42),(0,.86,-2.75),0xcc9a62,bis=.02)
    # mastro, verga e cabos
    m.cil(.14,.1,5.4,(0,2.95,.9),0xa9713d,8); m.cil(.2,.2,.22,(0,.5,.9),0x6b3a22,8); [m.cil(.16,.16,.09,(0,y,.9),0x3f3b40,8) for y in (1.5,3.2)]; m.cil(.16,.13,.3,(0,5.6,.9),0x2f6f86,8); m.ico(.12,(0,5.86,.9),0xe9b93f,0)
    for s in (-1,1): [viga(m,(s*(BV(z)-.02),SV(z),z),(s*.08,5.1,.9),.03,.03,0x4a3a2c) for z in (.1,1.5)]
    viga(m,(0,5.4,.95),(0,1.95,4.15),.03,.03,0x4a3a2c)
    # porão, barril, corda e lampião
    m.caixa((1.0,.16,.9),(.12,.5,-.35),MA2,bis=.02); [viga(m,(-.3+i*.2,.6,-.72),(-.3+i*.2,.6,.02),.07,.05,0xb98147) for i in range(5)]
    barril_(m,(.86,.42,1.75),.62); corda(m,(-.72,.46,1.85),.24); viga(m,(.55,1.2,-3.75),(.55,2.0,-3.85),.06,.06,0x2a2326); lanterna(m,(.55,2.1,-3.85),1.0)
    m.caixa((.1,.4,.5),(-1.38,.98,-.75),0xb98147,bis=.02)
@modelo
def vela5(m):   # latina: verga em x (proa em -x), pano desce para -y, barriga em z
    A,B,C=V((-2.5,0,0)),V((3.45,0,0)),V((-.25,-3.95,0)); n=7
    def P(i,j): a,b=i/n,j/n; p=A*(1-a-b)+B*a+C*b; return p+V((0,0,3.4*a*b*(1-a-b)*2.6+a*b*.9))
    def cor(i,j):
        if (i,j) in ((1,3),(2,3),(1,4)): return 0xc98a4a
        if (i,j) in ((4,1),(4,2)): return 0x5f8f9c
        return FE if i+j>=n-1 else CM
    for i in range(n):
        for j in range(n-i):
            tri(m,P(i,j),P(i,j+1),P(i+1,j),cor(i,j),.045)
            if i+j<n-1: tri(m,P(i+1,j),P(i,j+1),P(i+1,j+1),cor(i,j),.045)
@modelo
def verga5(m): viga(m,(-2.75,.03,0),(3.75,.03,0),.12,.12,0xb98147); [m.cil(.09,.09,.16,(x,.03,0),0xe8d3a4,6,(0,0,pi/2)) for x in (-2.3,-1.1,.0,1.2,2.4,3.3)]
@modelo
def cana(m):   # leme de cana: eixo em cima da popa
    viga(m,(0,.08,-.1),(0,.3,1.05),.08,.08,0xcc9a62); m.caixa((.09,1.35,.42),(0,-.5,-.2),0x5e3524,bis=.02); m.caixa((.13,.12,.3),(0,.05,-.12),0x3f3b40,bis=.02)
# ---------- exporta com sombra assada
i=src.index('D=dirs()'); k=src.rindex('\ndef dirs',0,i); b=src[k:src.index('# ---------------- cavalo: reduz')]
b=b.replace("SEM={","SEM={'coqueiro','coqueiro2','vela1','vela2','vela3','vela4','vela5','bujarrona','flamula','bala_',").replace("SOLO={","SOLO={'machadob','porrete','marreta','sabre','cutelo','espada','alfanje','faca','navio','botinho','remo','verga5','barco1','cana','timao','timaope','canhao','cais','pontinha','palafita','bote','barril','ancora',")
b=b.replace("cc=[x*ao for x in col]","ao=1-(1-ao)*(col[3] if len(col)>3 else 1); cc=[x*ao for x in col[:3]]")
exec(b)
if __name__=='__main__':
    j=json.load(open(RZ+'fonte/arte_base.json')); j.update(out); json.dump(j,open(RZ+'arte.json','w'),separators=(',',':')); import os
    print('KB',os.path.getsize(RZ+'arte.json')//1024,'tri',{k:len(m.t) for k,m in M.items()},sum(len(m.t) for m in M.values()))
