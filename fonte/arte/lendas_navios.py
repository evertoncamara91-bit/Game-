# Os navios das cinco lendas, fundeados em Nassau: só cenário, uma peça só cada um. Linha d'água em y=0, proa em +z. Desenho nosso, a partir do que os relatos contam.
# Sem figura de proa em nenhum (dono, 01/01/2027): não há registro. Só a proa de ataque nos três grandes, a pedido dele; William e Mary ficam com a proa lisa.
# Porta, janela, gávea, timão e ponta de ferro vêm de rico.py.
# Roda sozinho: python3 fonte/arte/lendas_navios.py [nome...]  ->  fonte/gente/galeria_lendas/navios.json
import os,sys,json
from math import atan2
RL=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
_f=open(RL+'fonte/arte/frota.py').read()
def _t(a,b):
    global _f
    assert _f.count(a)==1,(_f.count(a),a); _f=_f.replace(a,b)
# peças ricas no casco comum: só em quem tem c['est'] (os navios do jogo continuam iguais até o dono aprovar)
_t("wj=w*1.72; [m.caixa((wj+.5,.18,.46),(0,yj+d,za-.2),TR) for d in (-.86,.8)]","wj=w*1.72; est=c.get('est'); est and popaR(m,c,yj,za,wj,nj); [m.caixa((wj+.5,.18,.46),(0,yj+d,za-.2),TR) for d in (() if est else (-.86,.8))]")
_t("(-wj/2+wj*i/nj,yj,za-.14),TR) for i in range(nj+1)]","(-wj/2+wj*i/nj,yj,za-.14),TR) for i in range(0 if est else nj+1)]")
_t("    for i in range(nj): x=-wj/2+wj*(i+.5)/nj;","    for i in range(0 if est else nj): x=-wj/2+wj*(i+.5)/nj;")
_t("    if yq-y1>1.4: p=Mod();","    if est and yq-y1>1.4: portaC(m,c,y1,zq+.05,yq-y1+.1)\n    elif yq-y1>1.4: p=Mod();")
_t("    if cesto: m.cil(.62,.95,.8","    if cesto and GAV: junta(m,gaveaR(r*.84,GAV[1],GAV[2],GAV[3],GAV[0],GAV[4]),(0,Y(cesto),0))\n    elif cesto: m.cil(.62,.95,.8")
_t("t=(s*.25,Y((vergas[0][0] if vergas else h*.8)+.3),0); [viga(m,q,t,.045,.045,CB) for q in b]","t=(s*(r*.8 if GAV else .25),Y(cesto-1.0 if GAV and cesto else (vergas[0][0] if vergas else h*.8)+.3),0); [viga(m,q,t,.045,.045,CB) for q in b]; GAV and enfrech(m,b,t,s,cesto and Y(cesto))")
_t("        if len(b)>2:\n            for k in range(1,9)","        if len(b)>2 and not GAV:\n            for k in range(1,9)")
_t("    for s in (-1,1): junta(m,ANC,(s*(B(zb-2.2)+.45)","    for s in ((-1,1) if est else ()):   # turco de madeira com a âncora pendurada por corda\n        h_=len(c['mt']); a_=(s*(B(zb-2.2)-.7),S(zb-2.2)+.42,zb-2.6); b_=(s*(B(zb-2.2)+.62),S(zb-2.2)+.55,zb-2.1); viga(m,a_,b_,.22,.26,MD); m.caixa((.3,.34,.3),b_,c['trim'],bis=0); [viga(m,(b_[0]-s*.1,b_[1]-.1,b_[2]+d),(s*(B(zb-2.2)+.45),S(zb-2.2)-.28,zb-2.2),.05,.05,CB) for d in (-.07,.07)]; viga(m,(s*(B(zb-2.2)-.2),S(zb-2.2)-.3,zb-2.3),b_,.14,.16,MD); junta(m,ancoraR(),(s*(B(zb-2.2)+.45),S(zb-2.2)-.2,zb-2.2),s*atan2(1,(B(zb-3)-B(zb-1.4))/1.6),0,0,.95 if h_>1 else .6)\n    for s in (() if est else (-1,1)): junta(m,ANC,(s*(B(zb-2.2)+.45)")
_t("(0,TOP(zb,'f')+.75,zb+.4),.34,.42,MD)","(0,TOP(zb,'f')+.75,zb+.4),.34,.42,clar(c['est'][1],1.1) if c.get('est') else MD)")
_t("    m.caixa((w*1.86,.2,.28),(0,ty+.04,za),TR); [m.ico(","    if c.get('alta'): pass\n    else: m.caixa((w*1.86,.2,.28),(0,ty+.04,za),TR); [m.ico(")
_t("for x in ((0,) if c['lamp']<2 else (-w*.55,w*.55)):","for x in (() if c.get('alta') else (0,) if c['lamp']<2 else (-w*.55,w*.55)):")
GAV=None;__file__=RL+'fonte/arte/frota.py';_arg=sys.argv[1:];exec(_f[:_f.index('# ---------- medidas para o jogo')]);ANC2=ANC;M.clear();R=random.Random(1718)
exec(open(RL+'fonte/arte/rico.py').read())
for _k,_v in ESTN.items():
    if _k in CSC: CSC[_k]['est']=_v
ALTA=('qar','fortuna','satis')   # têm mais um andar na popa: a coroa e os lampiões vão lá em cima
def enfrech(m,b,t,s,yg):   # escada de corda nas enxárcias, degrau a cada palmo e meio, e as cordas que passam para fora até a borda da gávea
    b=sorted(b,key=lambda q:q[2]); H_=t[1]-b[0][1]; n=int(H_/.46)
    for k in range(1,n):
        f=k/n*.97; P=[tuple(q[i]+(t[i]-q[i])*f for i in range(3)) for q in b]
        if abs(P[-1][2]-P[0][2])<.22: break
        for p_,q_ in zip(P,P[1:]): viga(m,p_,q_,.03,.04,0xc9a86c)
    for q in b: d=V(t)-V(q); m.ico(.1,tuple(V(q)+d.normalized()*.16),0x3a2a22,0,(.7,1.2,1)); m.caixa((.12,.12,.16),tuple(q),0x3a3a3e,bis=0)   # bigota e chapa presas na borda
    if yg:
        for z in (-.5,0,.5): viga(m,(s*abs(t[0]),t[1],z*.3),(s*1.2,yg-.06,z),.04,.04,CB)
        for k in (1,2): f=k/3; viga(m,(s*(abs(t[0])+(1.2-abs(t[0]))*f),t[1]+(yg-.06-t[1])*f,-.15-.35*f),(s*(abs(t[0])+(1.2-abs(t[0]))*f),t[1]+(yg-.06-t[1])*f,.15+.35*f),.035,.035,0xc9a86c)
OU,OU2,TEIA,PAN=0xd9a441,0xa87624,0x8f7f63,0xd8ccb0
G=random.Random(7)
def pt2(m,a,b,c,cor):   # face dos dois lados
    a,b,c=V(a),V(b),V(c); n=(b-a).cross(c-a); n=n.normalized()*.005 if n.length>1e-7 else V((0,0,0)); m.t.append((a+n,b+n,c+n,(*hexc(cor),.45))); m.t.append((a-n,c-n,b-n,(*hexc(cor),.45)))
def tubo(m,pts,r,cor,n=6):   # corda ou galho grosso que dobra liso; r número ou lista
    C=[V(p) for p in pts]; A=[]; N=len(C)
    for i,q in enumerate(C):
        d=(C[min(N-1,i+1)]-C[max(0,i-1)]).normalized(); u=d.cross(V((0,1,0))); u=u.normalized() if u.length>.1 else V((1,0,0)); w=u.cross(d); rr=r[i] if isinstance(r,(list,tuple)) else r; A.append([q+(u*cos(k*2*pi/n)+w*sin(k*2*pi/n))*rr for k in range(n)])
    for i in range(N-1):
        for k in range(n):
            a,b,c,d=A[i][k],A[i][(k+1)%n],A[i+1][(k+1)%n],A[i+1][k]
            if (b-a).cross(d-a).dot((a+b+c+d)/4-(C[i]+C[i+1])/2)<0: a,b,c,d=d,c,b,a
            quad(m,a,b,c,d,cor,.06)
    for e,s in ((0,-1),(N-1,1)):
        for k in range(1,n-1):
            a,b,c=A[e][0],A[e][k],A[e][k+1]; d=C[min(N-1,e+1)]-C[max(0,e-1)]
            if (b-a).cross(c-a).dot(d)*s<0: b,c=c,b
            tri(m,a,b,c,cor,.04)
def pende(a,b,f,n=8): a,b=V(a),V(b); return [a+(b-a)*(i/n)+V((0,-f*4*(i/n)*(1-i/n),0)) for i in range(n+1)]   # corda com barriga
LX=lambda c,z,y:c['lx'](z,min(y,c['S'](z)))
def nr(c,s,z,y):   # para fora do costado
    d=.15; x=LX(c,z,y); a=V((0,d,LX(c,z,y+d)-x)); n=V((d,-(LX(c,z,y+d)-x),-(LX(c,z+d,y)-x))).normalized(); return V((n.x*s,n.y,n.z))
def noC(c,s,z,y,o=.04): n=nr(c,s,z,y); p=V((s*LX(c,z,y),y,z)); return p+n*o,n
def remendo(m,c,s,z,y,w,h,cor,pregos=0x2a2629,g=.1,rot=0):   # chapa pregada que acompanha a curva do casco
    nx=max(2,int(w/.45)); P=lambda u,v:noC(c,s,z+(u-.5)*w+rot*(v-.5)*h,y+(v-.5)*h-rot*(u-.5)*w*.3,.07+g)[0]
    for i in range(nx):
        a,b,d,e=P(i/nx,0),P((i+1)/nx,0),P((i+1)/nx,1),P(i/nx,1); q=(a,b,d,e) if s<0 else (e,d,b,a); n=nr(c,s,z,y); q=q if (q[1]-q[0]).cross(q[3]-q[0]).dot(n)>0 else q[::-1]; quad(m,*q,cor,.08)
    for a,b in (((0,0),(1,0)),((0,1),(1,1)),((0,0),(0,1)),((1,0),(1,1))): viga(m,P(*a),P(*b),.14,.14,cor)
    k=max(2,int(w/.3))
    for i in range(k+1):
        for v in (.08,.92): p=P(.04+.92*i/k,v)+nr(c,s,z,y)*.02; m.ico(.035,tuple(p),pregos,0,var=0)
def furo(m,c,s,z,y,r,cor=0x0d0b0c):   # buraco de bala: fundo escuro e lascas em volta
    p,n=noC(c,s,z,y,.1); u=V((0,0,1)); w=n.cross(u).normalized(); k=9; L=[p+(u*cos(i/k*2*pi)+w*sin(i/k*2*pi))*r*G.uniform(.75,1.2) for i in range(k)]
    for i in range(1,k-1):
        a,b,d=L[0],L[i],L[i+1]; a,b,d=(a,b,d) if (b-a).cross(d-a).dot(n)>0 else (a,d,b); m.t.append((a,b,d,hexc(cor)))
    for i in range(k): a=L[i]; d=(a-p).normalized(); e=a+d*r*G.uniform(.3,.9)+n*r*G.uniform(.1,.5); viga(m,a-d*.04-n*.16,e,.07,.05,0xc39a63 if i%2 else 0xa8804c)
def canos(m,c,zs,y,tam=1,porta=None,borda=None,fora=.75):   # fileira de canhões para fora, com portinhola levantada
    for s in (-1,1):
        for z in zs:
            p,n=noC(c,s,z,y,.02); ang=s*pi/2; e=tam
            m.caixa((.14,.74*e,.84*e),tuple(p),borda or c['trim'],bis=.02); m.caixa((.2,.5*e,.58*e),tuple(p),0x141013,bis=0)
            if porta: a_=V((p.x+s*.05,p.y+.36*e,p.z)); b_=a_+V((s*.46*e,.17*e,0)); viga(m,a_,b_,.74*e,.07,porta); [viga(m,a_+V((-s*.06,.05,d*e)),b_+V((-s*.06,.055,d*e)),.07,.04,0x2a2c31) for d in (-.22,.22)]; viga(m,b_+V((0,0,0)),(p.x-s*.02,p.y+.95*e,p.z),.03,.03,CB)
            m.cil(.15*e,.12*e,fora,(p.x+s*fora*.42,p.y-.02,p.z),0x2b2c31,8,(0,0,-s*pi/2)); m.cil(.155*e,.155*e,.1,(p.x+s*fora*.84,p.y-.02,p.z),0x3c3e45,8,(0,0,-s*pi/2)); m.cil(.075*e,.075*e,.02,(p.x+s*(fora*.84+.06),p.y-.02,p.z),0x0c0b0d,7,(0,0,-s*pi/2))
def ferrada(m,y,z,l,cor,cor2=CB,r=.24,sem=1,trapos=0,d=.3):   # vela enrolada na verga, amarrada, com ou sem trapo pendurado
    r*=1.45
    g=random.Random(sem); n=max(8,int(l/.5)); P=[((-.5+i/n)*l*.94,y+.05-.1*abs(sin(i*1.3)),z+d+.06) for i in range(n+1)]; Rr=[r*(.45+.55*sin(pi*min(1,max(.08,i/n))))*(1 if i%3 else .74) for i in range(n+1)]; tubo(m,P,Rr,cor,7)
    for i in range(0,n+1,3): x=P[i][0]; m.cil(Rr[i]*1.12,Rr[i]*1.12,.07,(x,P[i][1],P[i][2]),cor2,7,(0,0,pi/2))
    for _ in range(trapos):
        x=g.uniform(-.42,.42)*l; w=g.uniform(.35,.8); h=g.uniform(.7,2.2); a,b=V((x-w/2,y-.1,z+d+.1)),V((x+w/2,y-.1,z+d+.1)); e=V((x+g.uniform(-.3,.3),y-h,z+d+.25)); f=(a+e)/2+V((-.12,0,.05)); pt2(m,a,b,e,cor); pt2(m,a,f,e,cor)
def rasgada(m,y,z,wt,wb,h,c1,c2,sem=1,bel=.8,furos=3,listra=0,d=.35):   # vela solta com buracos e barra em tiras
    g=random.Random(sem); nu,nv=12,8; som={(g.randrange(1,nu-1),g.randrange(2,nv-1)) for _ in range(furos*2)}; T=[g.uniform(.2,1) for _ in range(nu)]
    P=lambda u,v:V(((u*2-1)*(wt+(wb-wt)*v)/2,y-h*v,z+d+bel*sin(min(1,v*1.02)*pi*.86)*(1-(u*2-1)**2*.55)))
    for i in range(nu):
        co0=c2 if listra and i%2 else c1
        for j in range(nv):
            if (i,j) in som: continue
            a,b,v0,v1=i/nu,(i+1)/nu,j/nv,(j+1)/nv; co=co0 if listra else (c1 if (i+j)%5 else c2)
            if j<nv-1 and T[i]*nv*1.25>j-1.5: pt2(m,P(a,v0),P(b,v0),P(b,v1),co); pt2(m,P(a,v0),P(b,v1),P(a,v1),co)
            elif j<nv-1 or T[i]>.5: pt2(m,P(a,v0),P(b,v0),P((a+b)/2,v0+(v1-v0)*.9),co); break
    viga(m,(-wt/2,y,z+d),(wt/2,y,z+d),.06,.1,c2)
def bandeira(m,p,L,A,cor,des=(),onda=.16,rasgo=0,sem=2,dirz=-1):   # presa em p (canto de cima), voa para dirz; des = [(pontos u,v 0..1,cor)]
    g=random.Random(sem); n=9; P=lambda u,v:V((p[0]+onda*sin(u*5.2+v*.9)*min(1,u*3),p[1]-v*A*(1-.06*u)-.1*A*sin(u*3.1)*u,p[2]+dirz*u*L))
    for i in range(n):
        for j in range(4):
            a,b,c_,d=P(i/n,j/4),P((i+1)/n,j/4),P((i+1)/n,(j+1)/4),P(i/n,(j+1)/4)
            if rasgo and i==n-1: e=P((i+g.uniform(.1,.9))/n,(j+.5)/4); pt2(m,a,e,d,cor); continue
            pt2(m,a,b,c_,cor); pt2(m,a,c_,d,cor)
    for pts,co in des:
        for s in (.035,-.035):
            q=[P(u,v)+V((s*(1+.15*des.index((pts,co))),0,0)) for u,v in pts]
            for i in range(1,len(q)-1): pt2(m,q[0],q[i],q[i+1],co)
ci=lambda x,y,r,n=10,k=1.6,e=1:[(x+cos(i/n*2*pi)*r/k,y+sin(i/n*2*pi)*r*e) for i in range(n)]   # k = largura/altura da bandeira
def caveira2(x,y,t,k=1.6,o=0xe6dcc2,f=0x171417): return [(ci(x,y,t,10,k),o),([(x-t*.55/k,y+t*.55),(x+t*.55/k,y+t*.55),(x+t*.45/k,y+t*1.3),(x-t*.45/k,y+t*1.3)],o)]+[(ci(x+s*t*.4/k,y+t*.1,t*.27,7,k),f) for s in (-1,1)]+[([(x-t*.1/k,y+t*.55),(x+t*.1/k,y+t*.55),(x,y+t*.3)],f)]
def osso2(x0,y0,x1,y1,w,o=0xe6dcc2): d=((x1-x0)**2+(y1-y0)**2)**.5; a,b=(y1-y0)/d*w,-(x1-x0)/d*w; return ([(x0+a,y0+b),(x1+a,y1+b),(x1-a,y1-b),(x0-a,y0-b)],o)
def amarra(m,c,s=1,lon=9):   # fundeado: a amarra sai da proa e entra na água
    zb=c['K'][-1][0]; z=zb-1.3; y=c['S'](z)-.75; p,n=noC(c,s,z,y,.05); m.cil(.19,.19,.1,tuple(p),0x241f20,8,(0,0,pi/2)); tubo(m,pende(tuple(p),(s*(p.x*s+1.4),-1.2,z+lon),.55,12),.085,0xb59a6a,6)
def maos(m,x,y,z,esc,f,ry=0,rx=0,rz=0): p=Mod(); f(p); junta(m,p,(x,y,z),ry,rx,rz,esc)
def mastros(m,k,velas,cestos=(),altos=None):   # põe os mastros prontos no lugar; velas = função por mastro
    global GAV
    c=CSC[k]; GAV=c['est']
    for i,(z,h,r) in enumerate(c['mt']):
        cs=c.get('cs') or (c['vg'][i][0][0]+1.25) if i in cestos else None
        L='q' if z<c['zq'] else 'f' if z>c['zf'] else 'm'; yb=c['yb'][i]; B=lambda z:ip(z,c['B'])*.98; e=[]
        if i==1 or len(c['mt'])==1: e=[(h*.93,(0,c['gur'][0]-.1,c['gur'][1]-.4-z)),(cs-1.0 if cs else h*.6,(0,c['TOP'](c['K'][-1][0]-1,'f')+.4,c['K'][-1][0]-.6-z))]
        ld=[(B(z+d)*(.9 if L!='m' else 1),c['TOP'](z+d,L)+.05,d-.4) for d in ((-1.3,-.45,.45,1.3) if h>11 else (-.7,.5))]
        p=Mod(); mastro(p,h,r,yb,c['vg'][i],ld,e,cs,c.get('mcor',MD)); junta(m,p,(0,yb,z)); velas(i,z,h)
    GAV=None
def popaAlta(m,c,zp,yp,h1,h2,jan=5,cor=None):   # mais um andar na popa, com parede, piso, balaústre e janelas
    za=c['K'][0][0]; B=lambda z:ip(z,c['B'])*.9; Z=[za+(zp-za)*i/5 for i in range(6)]; y0=c['yq']; f=lambda z:yp+.9+.02*(z-zp)**2; zf=za-.5
    for a,b in zip(Z,Z[1:]):
        for s in (-1,1):
            A,D=(s*B(a),y0+.3,a),(s*B(b),y0+.3,b); E,F=(s*B(b)*.93,f(b),b),(s*B(a)*.93,f(a),a); q=(A,D,E,F); md=lambda i,j:tuple((q[i][k]+q[j][k])/2 for k in range(3)); u,v=md(0,3),md(1,2)
            for w,co in (((A,D,v,u),h1),((u,v,E,F),h2)): quad(m,*(w if s<0 else w[::-1]),co); quad(m,*[(x*.95,y,z) for x,y,z in (w[::-1] if s<0 else w)],MD,.08)
            viga(m,(F[0],F[1]+.05,a),(E[0],E[1]+.05,b),.28,.16,c['trim']); viga(m,(u[0]*1.02,u[1],a),(v[0]*1.02,v[1],b),.1,.14,c['trim'])
    n=14; xs=lambda z:B(z)*.95
    for i in range(n):
        for a,b in zip(Z,Z[1:]): quad(m,(-xs(a)+2*xs(a)*i/n,yp,a),(-xs(b)+2*xs(b)*i/n,yp,b),(-xs(b)+2*xs(b)*(i+1)/n,yp,b),(-xs(a)+2*xs(a)*(i+1)/n,yp,a),FAIXA[i%3],.05)
    w=B(zp)*.95; m.tabuas(w*2,yp-y0,(0,(y0+yp)/2,zp),MD,10,.1); m.caixa((w*2+.3,.16,.22),(0,yp+.02,zp+.05),c['trim']); xe=-w*.66; dv=yp-y0; rn=dv*.8; ne=max(5,int(dv/.27))
    for a_,b_ in ((-w,xe-.52),(xe+.52,w)):
        viga(m,(a_,yp+.85,zp),(b_,yp+.85,zp),.14,.12,c['trim']); nb=max(1,round((b_-a_)/.55)); [m.cil(.06,.085,.85,(a_+(b_-a_)*i/nb,yp+.43,zp),c['trim'],6) for i in range(nb+1)]
    [m.caixa((.96,.1,.34),(xe,y0+dv*(i+.5)/ne+.08,zp+.1+rn-rn*(i+.5)/ne),0xcc9a62,bis=0) for i in range(ne)]
    for q in (-.5,.5): viga(m,(xe+q,y0+.04,zp+rn+.18),(xe+q,yp+.02,zp+.08),.1,.28,MA3); viga(m,(xe+q,y0+.95,zp+rn+.05),(xe+q,yp+.86,zp+.02),.08,.09,c['trim']); m.cil(.055,.07,1.0,(xe+q,y0+.48,zp+rn+.05),c['trim'],6)
    _,mo,ou,_,_=c['est']; portaC(m,c,y0,zp+.06,yp-y0+.1); e=(yp-y0)/2.6; [junta(m,janelaR(min(.8,w*.26),1.05,mo,ou,1,2,4,3+s),(s*w*.66,y0+.82*e,zp+.1),0,0,0,e) for s in (1,)]
    # espelho da popa: janelas em arco e moldura
    wa=B(za); y1=f(za); tri(m,(-wa,y0,za),(0,y1+.75,za),(wa,y0,za),h1,.03); quad(m,(wa,y0,za),(-wa,y0,za),(-wa*.93,y1,za),(wa*.93,y1,za),h1,.03); tri(m,(wa*.93,y1,za),(-wa*.93,y1,za),(0,y1+.75,za),h2,.03); tri(m,(-wa*.93,y1,za+.02),(wa*.93,y1,za+.02),(0,y1+.75,za+.02),h2,.03)
    wi=xs(za); quad(m,(-wi,yp,za+.14),(wi,yp,za+.14),(wa*.93,y1,za+.14),(-wa*.93,y1,za+.14),MD,.06); tri(m,(-wa*.93,y1,za+.14),(wa*.93,y1,za+.14),(0,y1+.72,za+.14),MD,.05)   # a parede de trás vista do convés de cima
    for s in (-1,1): viga(m,(s*wa*.95,y1,za+.03),(0,y1+.8,za+.03),.24,.36,c['trim'])
    yj=(y0+yp)/2+.3
    popaR(m,c,yj,za,wa*1.66,jan,.9)
    return f
def galeriaL(m,c,z,y,L=2.2,H=1.9,cor=None):   # jardim de popa: janela saliente de cada lado, com telhadinho e pingente
    fx=raioX(m)
    for s in (-1,1):
        x=max(fx(s,z,y+H*k) for k in (.1,.5,.9)); fn=lambda zz:min(fx(s,zz,y+H*k) for k in (.02,.25,.5,.75,.98))-.1; a=[(fn(z-L/2),z-L/2),(x+.5,z-L*.36),(x+.57,z),(x+.5,z+L*.36),(fn(z+L/2),z+L/2)]; tp,bx=fx(s,z,y+H+.7),fx(s,z,y-.8)
        for (x0,z0),(x1,z1) in zip(a,a[1:]):
            q=[(s*x0,y,z0),(s*x1,y,z1),(s*x1,y+H,z1),(s*x0,y+H,z0)]; quad(m,*(q if s<0 else q[::-1]),cor or c['cast']); m_=lambda f,g,o=.03:(s*(x0+(x1-x0)*f+o),y+H*g,z0+(z1-z0)*f)
            e=.55; _,mo,ou,_,_=c['est']; f0,f1=0,1   # só a parte que fica para fora do costado leva janela
            if x0<x1-.2: f0=max(0,min(.9,(fx(s,z0+.1,y+H*.6)+.06-x0)/(x1-x0)))
            if x1<x0-.2: f1=1-max(0,min(.9,(fx(s,z1-.1,y+H*.6)+.06-x1)/(x0-x1)))
            l=((x1-x0)**2+(z1-z0)**2)**.5*(f1-f0); fm=(f0+f1)/2
            if l*.9-.31*e>.16: junta(m,janelaR((l*.9-.31*e)/e,H*.5/e,mo,ou,1,2,4,int(z0*10)%9,0),(s*(x0+(x1-x0)*fm),y+H*.33,z0+(z1-z0)*fm),atan2(s*(z1-z0),-(x1-x0)),0,0,e)
            for g in (0,.28,.9): viga(m,(s*x0*1.01,y+H*g,z0),(s*x1*1.01,y+H*g,z1),.13,.13,c['trim'])
            t=(s*(min(tp,x)-.1),y+H+.75,z); w=[(s*(x0+.08),y+H,z0),(s*(x1+.08),y+H,z1),t]; tri(m,*(w if s<0 else w[::-1]),c['cast2'],.05); b=(s*(bx-.05),y-.8,z); w=[(s*x1,y,z1),(s*x0,y,z0),b]; tri(m,*(w if s<0 else w[::-1]),c['trim'],.06)
        m.ico(.16,(s*(bx+.02),y-.8,z),c['trim'],0); m.ico(.14,(s*(min(tp,x)-.02),y+H+.76,z),c['trim'],0)
def friso(m,c,z0,z1,f,cor,n=26,r=.1,t='bola'):   # enfeite repetido ao longo do costado, f = altura na borda (0..1 acima da borda)
    from mathutils.bvhtree import BVHTree
    B_=BVHTree.FromPolygons([V(q) for t_ in m.t for q in t_[:3]],[(3*i,3*i+1,3*i+2) for i in range(len(m.t))])   # encosta no costado de verdade, e pula onde tem galeria ou canhão
    for s in (-1,1):
        for i in range(n):
            z=z0+(z1-z0)*(i+.5)/n; y=c['S'](z)+f; h=B_.ray_cast(V((s*9,y,z)),V((-s,0,0)))[0]; l=ip(z,c['B'])
            if h is None or not l*.8<abs(h.x)<l+.12: continue
            x=abs(h.x)+.01; (m.ico(r,(s*x,y,z),cor,0) if t=='bola' else m.caixa((.07,r*2.2,r*2.2),(s*x,y,z),cor,(pi/4,0,0),0))
def escadaC(m,c,s,z,n=7):   # escada de corda no costado
    y=c['S'](z)+.1; P=[noC(c,s,z,y-.42*i,.16)[0] for i in range(n+1)]
    for d in (-.28,.28): tubo(m,[p+V((0,0,d)) for p in P],.03,0xb59a6a,4)
    for p in P[1:]: viga(m,p+V((0,0,-.3)),p+V((0,0,.3)),.08,.05,0xb98147)
def limo(m,c,n=40,sem=3):   # craca e alga na linha d'água
    g=random.Random(sem)
    for _ in range(n): s=g.choice((-1,1)); z=g.uniform(c['K'][0][0]+1,c['K'][-1][0]-1.6); y=g.uniform(-.35,.28); p,_n=noC(c,s,z,y,.03); m.ico(g.uniform(.06,.16),tuple(p),g.choice((0x8fa08a,0xb9b6a2,0x5f7a5a)),0,(1,.7,1.5))
def taboas(m,c,s,L,cor=0xb98a55):   # tábuas de conserto, de cor diferente
    for z,y,w in L: remendo(m,c,s,z,y,w,.3,cor,0x3a3234,.02)
def base(k,**d): CSC[k]=dict(d); CSC[k]['est']=ESTN[k]; CSC[k]['alta']=k in ALTA; return CSC[k]
def convesC(m,c,zs,y,balas=()):   # canhões no convés, balas empilhadas e balde
    for z in zs:
        for s in (-1,1): p=Mod(); canhao(p); junta(m,p,(s*(LX(c,z,y+.4)-1.0),y,z),s*pi/2,0,0,1.0)
    for x,z in balas: [m.ico(.14,(x+a*.28-.28+.14*b,y+.14+.23*b,z+d*.28),0x2a2a30,0) for b in (0,1) for a in range(3-b) for d in range(2-b)]; m.cil(.2,.16,.34,(x+.9,y+.17,z),0x9a6234,8)
def esporao(m,c,mad=0x3a2b24,fe=0x4b4f56,e=1.0,chap=3):   # proa de ataque: bico de madeira grossa com ponta e cintas de ferro, chapas no costado e escoras. Aprovada nos navios das lendas (01/01/2027); no Corvo e no Carrasco é peça comprada
    K=c['K']; zy=lambda y:next((a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1]) for a,b in zip(K[-4:],K[-3:]) if a[1]<=y<=b[1]),K[-1][0]); z0=zy(.75)
    an=lambda z,w,a,b:[V((-w,a,z)),V((-w*.62,b,z)),V((w*.62,b,z)),V((w,a,z)),V((w*.45,a-(b-a)*.55,z)),V((-w*.45,a-(b-a)*.55,z))]
    def casco_(L,cor):
        for A,B in zip(L,L[1:]):
            o=sum(A+B,V((0,0,0)))/12
            for i in range(6):
                q=[A[i],A[(i+1)%6],B[(i+1)%6],B[i]]; n=(q[1]-q[0]).cross(q[3]-q[0]); q=q if n.dot(sum(q,V((0,0,0)))/4-o)>0 else q[::-1]; quad(m,*q,cor,.07)
        for A,s in ((L[0],-1),(L[-1],1)):
            for i in range(1,5): t=[A[0],A[i],A[i+1]]; t=t if (t[1]-t[0]).cross(t[2]-t[0]).z*s>0 else t[::-1]; tri(m,*t,cor,.04)
    z1=z0+2.5*e; casco_([an(z0-1.3*e,.62*e,.5,1.35*e),an(z0+.2,.52*e,.5,1.28*e),an(z1-.7*e,.36*e,.55,1.12*e)],mad)
    est,mo,ou,_,_=c['est']; junta(m,pontaR(est),(0,.7,z1-.72*e),0,0,0,.98*e)   # ponta forjada
    for z,w,b in ((z0+.25,.57*e,1.34*e),(z0+.75*e,.51*e,1.28*e)): casco_([an(z-.11,w,.47,b),an(z+.11,w*.97,.47,b*.99)],fe)
    for z,w in ((z0+.25,.56*e),(z0+.75*e,.5*e)): [m.ico(.06*e,(s*w,.68,z),0x1f2024,0) for s in (-1,1)]
    for i in range(5): z=z0+.38+.07*i; casco_([an(z,.545*e,.48,1.31*e),an(z+.05,.545*e,.48,1.31*e)],0xb59a6a if i%2 else 0x9a8258)   # volta de corda apertando a madeira
    tr=PTA[est][2]
    for s in (-1,1): arab(m,c,s,z0-1.0,2.15,.34*e,tr,1,.075,1.35,0,1.5); arab(m,c,s,z0-2.9,2.0,.26*e,tr,-1,.06,1.3,0,1.1)   # entalhe nas bochechas da proa
    for s in (-1,1):   # bigodes de ferro que abraçam o costado, e escora até a roda de proa
        for y,l in ((.55,2.6),(1.25,2.0)):
            P=[noC(c,s,z0-.5-l*t*e,y+.1*t,.09)[0] for t in (0,.33,.66,1)]; P=[V((s*.5*e,y,z0+.45))]+P
            for a_,b_ in zip(P,P[1:]): viga(m,a_,b_,.13,.24*e,fe)
            for q in P[1:]: m.ico(.065,tuple(q+V((s*.08,0,0))),0x1f2024,0)
        for i in range(chap): remendo(m,c,s,z0-1.5-i*1.25*e,.9,1.05*e,1.15,0x565a61 if i%2 else fe,0x1f2024,.03)
        viga(m,(s*.3*e,1.15*e,z1-1.0*e),(s*.12,2.15,K[-1][0]+.05),.17,.17,mad)
def caca(m,c,e=1.0):   # dois canhões de caça, um de cada lado da proa, virados para a frente
    zb=c['K'][-1][0]; z=zb-4.5; y=c['S'](z)-.55
    for s in (-1,1):
        p,n=noC(c,s,z,y,.02); d=V((s*.55,0,1)).normalized(); m.caixa((.2,.72*e,.8*e),tuple(p),c['trim'],(0,-s*.35,0),.02); m.cil(.16*e,.12*e,1.35,tuple(p+d*.45),0x2b2c31,9,(pi/2,0,0) if 0 else (pi/2,s*.5,0)); m.cil(.165*e,.165*e,.12,tuple(p+d*1.08),0x3c3e45,9,(pi/2,s*.5,0))
def lampA(m,c,zp,yp,k=.5,enc=1):   # lampiões no alto da popa, apoiados na empena
    za=c['K'][0][0]; w=ip(za,c['B'])*.9*enc; y=yp+.9+.02*(za-zp)**2+.78*(1-k)
    for s_ in (-1,1): viga(m,(s_*w*k,y-.1,za),(s_*w*k,y+.62,za-.35),.13,.13,FE2); m.ico(.12,(s_*w*k,y+.02,za-.03),FE,0); lanterna(m,(s_*w*k,y+.92,za-.35),1.8)
def remate(m,c):
    zb=c['K'][-1][0]; y=c['TOP'](zb,'f')+.75; _,mo,ou,_,_=c['est']; m.caixa((.5,.34,.58),(0,y-.1,zb+.38),mo,bis=.03); m.caixa((.6,.1,.68),(0,y+.1,zb+.39),ou,bis=.02); m.caixa((.44,.12,.5),(0,y+.2,zb+.39),mo,bis=.02); [m.caixa((.42,.09,.52),(0,y-d,zb+.35),FE,bis=0) for d in (.5,.85)]
def TIMAO(m,c,z,e=1): remate(m,c); junta(m,timaoR(c['est'][0]),(0,c['yq'],z),0,0,0,e)
# ---------- 1. Queen Anne's Revenge (Edward Teach): o maior e o mais pesado; negreiro francês tomado, cheio de canhão, remendado com chumbo
base('qar',B=[(-14.6,3.0),(-11,3.8),(-6.5,4.5),(-1,4.8),(5,4.7),(8.8,3.9),(11.6,2.7),(13.8,1.3),(15.2,.09)],K=[(-14.6,-1.5),(-11,-2.2),(7,-2.2),(10.8,-1.8),(13.2,-.6),(14.4,.7),(15.2,2.2)],sh=(3.5,.0068,.0068),y1=2.1,zq=-5.6,yq=4.7,zf=9.3,yf=3.95,sx=3.1,
   cores=[0x2a211e,0x2a211e,0x3a2b24,0x33261f,0x4b3628,0x2a211e,0x1e191a],cast=0x2b2124,cast2=0x3a2a2a,trim=0x6e1f1c,porta=0x6e1f1c,jan=6,lamp=2,gur=(8.6,22.4),mt=[(-.8,23.5,.44),(10.2,20.0,.38),(-9.6,17.0,.31)],yb=[3.9,5.5,6.3],can=[],mcor=0x6b5238,vg=[[(12.2,12.6),(18.4,8.8)],[(11.6,10.8),(16.8,7.4)],[(11.4,7.6)]])
def qar(m):
    k='qar'; c=CSC[k]; navioP(m,c); f=popaAlta(m,c,-10.2,7.0,0x2b2124,0x6e1f1c,6); lampA(m,c,-10.2,7.0,.48); galeriaL(m,c,-12.3,3.6,2.6,2.2); galeriaL(m,c,-12.5,1.1,2.1,1.7)
    canos(m,c,[-7.4,-5.4,-3.4,-1.4,.6,2.6,4.6,6.6,8.6],1.35,1.05,c['porta']); canos(m,c,[-4.4,-2.4,-.4,1.6,3.6,5.6,7.6],2.85,.9,c['porta'])
    for s in (-1,1):   # canhões do castelo de popa por cima da borda
        for z in (-9,-7.2): m.cil(.12,.1,.8,(s*(ip(z,c['B'])*.93+.25),5.25,z),0x2b2c31,8,(0,0,-s*pi/2))
    # remendos: chapas de chumbo e tábuas de outra cor, com prego à mostra
    for s,z,y,w,h,r in ((1,9.9,.9,1.9,.85,.12),(1,-1.9,.45,1.5,.7,-.08),(1,3.4,2.1,1.2,.6,.15),(-1,7.6,.7,2.2,.9,-.1),(-1,-6.2,.5,1.6,.75,.1),(-1,1.4,2.2,1.1,.6,-.12),(-1,11.6,2.0,1.2,.7,.1)): remendo(m,c,s,z,y,w,h,0x8d949b if (z*10)%3 else 0x7b838a,rot=r)
    taboas(m,c,1,[(6.6,.35,2.6),(6.9,.68,2.1),(-4.6,2.15,1.8)]); taboas(m,c,-1,[(-2.6,.4,2.4),(-2.2,.74,1.7),(4.9,2.05,2.0)],0xa2774a)
    for a in ((1,5.2,.35,.24),(-1,9.6,1.5,.2)): furo(m,c,*a)
    # caveiras na popa e gaiola de ferro pendurada na verga
    za=c['K'][0][0]
    for x,y in ((0,8.55),(-2.35,7.8),(2.35,7.8)): maos(m,x,y,za-.35,1.0,lambda p:(p.ico(.34,(0,0,0),0xe0d6bd,1),p.caixa((.34,.22,.3),(0,-.32,-.04),0xe0d6bd,bis=.03),[p.ico(.11,(q*.14,.03,-.28),0x120f11,0) for q in (-1,1)]))
    escotilha(m,2.1,3.2,2.8,2.4); escotilha(m,2.1,-2.9,2.0,1.5); corda(m,(1.6,3.95,11.2)); [barril_(m,(x,2.1,z),.95) for x,z in ((-3.5,8.2),(-2.7,8.4),(3.5,8.0),(3.4,-4.2))]; barril_(m,(-3.4,2.1,-4.0),.95,1); caixote(m,(3.2,2.1,.9),.95,.3)
    for s in (-1,1): escadaC(m,c,s,-.3)
    convesC(m,c,[1.6,3.6,5.6],2.1,((1.6,5.2),(-1.9,.6))); [m.cil(.11,.11,.42,(x,2.3,z),0x2f4a2c,6) for x,z in ((-1.5,-3.6),(-1.2,-3.4),(-1.45,-3.2))]
    limo(m,c,60)
    for s in (-1,1):   # rede de abordagem na borda
        N_=14; pz=lambda i:-2.6+i*.82; pb=lambda i,h:(s*(ip(pz(i),c['B'])*.94-.02),c['TOP'](pz(i),'m')+h,pz(i)); [viga(m,pb(i,-.12),pb(i,.8),.08,.08,0x6b4a30) for i in range(N_+1)]
        for i in range(N_): [viga(m,pb(i,a_),pb(i+1,b_),.03,.03,TEIA) for a_,b_ in ((.08,.42),(.42,.08),(.42,.76),(.76,.42))]
        tubo(m,[pb(i,.78) for i in range(N_+1)],.045,0xb59a6a,5); tubo(m,[pb(i,.42) for i in range(N_+1)],.03,0xb59a6a,4)
    def V_(i,z,h):
        p=Mod(); vg=c['vg'][i]; P1,P2=0x2b272a,0x332d30
        if i==0: rasgada(p,vg[0][0]-.1,0,vg[0][1]*.9,vg[0][1]*.82,6.0,P1,P2,11,1.0,4); ferrada(p,vg[1][0],0,vg[1][1],P2,CB,.26,3,3)
        if i==1: ferrada(p,vg[0][0],0,vg[0][1],P2,CB,.3,5,4); rasgada(p,vg[1][0]-.1,0,vg[1][1]*.9,vg[1][1]*.95,2.5,P1,P2,23,.4,2)
        if i==2: ferrada(p,vg[0][0],0,vg[0][1],P2,CB,.24,8,2)
        junta(m,p,(0,0,z))
    TIMAO(m,c,-7.5); esporao(m,c,0x2a211e,0x4b4f56,1.15); caca(m,c,.95); mastros(m,k,V_,(0,1))
    for x,l in ((4.9,1.7),(-4.2,2.3)):   # gaiolas
        y=12.1-l; tubo(m,[(x,12.1,-.5),(x,y,-.5)],.035,0x3a3a3e,4); [m.cil(r,r,.06,(x,y-d,-.5),0x2b2c31,8) for r,d in ((.16,.0),(.42,.35),(.42,1.0),(.34,1.35))]; [tubo(m,[(x+cos(a)*.16,y,-.5+sin(a)*.16),(x+cos(a)*.42,y-.35,-.5+sin(a)*.42),(x+cos(a)*.42,y-1.0,-.5+sin(a)*.42),(x+cos(a)*.34,y-1.35,-.5+sin(a)*.34)],.03,0x3a3a3e,4) for a in [i/7*2*pi for i in range(7)]]
    maos(m,4.9,9.5,-.5,.8,lambda p:(p.ico(.28,(0,0,0),0xe0d6bd,1),[p.ico(.09,(q*.11,.02,.22),0x120f11,0) for q in (-1,1)]))
    D=[(ci(.3,.42,.3),0xe6dcc2)]+caveira2(.3,.36,.2)+[([(.18,.24),(.1,.06),(.23,.16)],0xe6dcc2),([(.42,.24),(.5,.06),(.37,.16)],0xe6dcc2),osso2(.5,.9,.86,.2,.014),([(.86,.06),(.9,.24),(.8,.22)],0xe6dcc2),(ci(.68,.74,.1),0xb3261e),([(.6,.78),(.76,.78),(.68,.96)],0xb3261e)]
    bandeira(m,(0,23.4,-.9),4.6,2.9,0x171417,D[1:],rasgo=1); viga(m,(0,6.9,za-.1),(0,11.6,za-1.3),.13,.13,0x6b5238); bandeira(m,(0,11.5,za-1.35),3.2,2.0,0x171417,caveira2(.42,.4,.24),rasgo=1,sem=5)
    amarra(m,c,1)
# ---------- 2. Royal Fortune (Bartholomew Roberts): vermelho e ouro, música e luxo; mastro de ré partido e costado furado de metralha, da última batalha
base('fortuna',B=[(-14.2,2.6),(-11,3.3),(-6,3.95),(0,4.15),(5.5,3.95),(9.4,3.1),(12.2,1.9),(14.2,.85),(15.4,.08)],K=[(-14.2,-1.3),(-10.5,-1.95),(7,-1.95),(11,-1.55),(13.4,-.4),(14.6,.8),(15.4,2.1)],sh=(3.1,.0066,.0072),y1=1.85,zq=-6.4,yq=4.1,zf=9.6,yf=3.0,sx=2.7,
   cores=[0xe9dfc6,0xe9dfc6,0xe9dfc6,0x9c2420,0x9c2420,0x7d1a1c,0xd9a441],cast=0x9c2420,cast2=0xb53029,trim=0xd9a441,porta=0x2b2327,jan=6,lamp=2,gur=(7.6,23.0),mt=[(-1.0,23.0,.4),(8.6,20.4,.35),(-9.8,11.6,.3)],yb=[3.6,3.7,5.7],can=[],mcor=0xb07a45,vg=[[(11.6,11.6),(18.2,8.2)],[(11.0,10.0),(16.8,7.0)],[]])
def fortuna(m):
    k='fortuna'; c=CSC[k]; navioP(m,c); za=c['K'][0][0]; popaAlta(m,c,-10.6,6.2,0x9c2420,0xb53029,6); lampA(m,c,-10.6,6.2,.6); galeriaL(m,c,-12.0,3.0,2.8,2.2,0x9c2420); galeriaL(m,c,-12.1,.7,2.2,1.6,0x7d1a1c)
    canos(m,c,[-8.0,-6.2,-4.4,-2.6,-.8,1.0,2.8,4.6,6.4,8.2],1.25,1.0,c['porta'],OU); canos(m,c,[-5.3,-3.5,-1.7,.1,1.9,3.7,5.5,7.3],2.6,.82,c['porta'],OU)
    friso(m,c,-5.8,13.6,-.14,0xf0c65a,40,.1,'los'); friso(m,c,-13.6,-6.8,.9,0xf0c65a,14,.12,'los')
    # coroa, sol e ramos dourados na popa
    y=7.65; m.cil(.75,.75,.16,(0,y-.05,za-.2),OU,14,(pi/2,0,0)); [m.cil(.11,0,.5,(cos(a)*1.0,y-.05+sin(a)*1.0,za-.2),0xf0c65a,4,(0,0,a-pi/2)) for a in [i/12*2*pi for i in range(12)]]; m.ico(.42,(0,y-.05,za-.28),0xf0c65a,1,(1,1,.4))
    for s in (-1,1): tubo(m,[(s*.9,6.6,za-.22),(s*1.6,6.9,za-.25),(s*2.15,6.5,za-.25),(s*2.0,6.1,za-.25),(s*1.75,6.3,za-.25)],[.1,.1,.09,.07,.04],0xf0c65a,6); m.ico(.3,(s*ip(za,c['B'])*.86,7.35,za-.1),OU,1); m.cil(.1,0,.7,(s*ip(za,c['B'])*.86,7.9,za-.1),0xf0c65a,6)
    # metralha e balas da última batalha: bombordo crivado, borda arrancada e mastro de ré partido
    g=random.Random(4)
    for _ in range(26): z=g.uniform(-4.5,6.5); furo(m,c,1,z,g.uniform(.9,2.9),g.uniform(.06,.12))
    for a in ((1,-1.9,1.95,.3),(1,2.0,.75,.26),(1,5.6,1.9,.34),(1,-6.8,2.3,.28),(-1,3.2,1.95,.25)): furo(m,c,*a)
    taboas(m,c,1,[(9.8,1.3,1.9),(9.6,1.62,1.5)]); taboas(m,c,-1,[(-3.2,.5,2.0)])
    for z in [.3+i*.33 for i in range(7)]: p=(ip(z,c['B'])*.94,c['S'](z)-.05,z); viga(m,p,(p[0]+g.uniform(-.1,.35),p[1]+g.uniform(.1,.55),z+g.uniform(-.2,.2)),.14,.1,0xc39a63)
    zt=c['mt'][2][0]; yq_=11.6   # toco do mastro de ré com lascas, e a ponta caída por cima da borda, ainda presa nas cordas
    for i in range(7): a=i/7*2*pi; viga(m,(cos(a)*.14,11.4,zt+sin(a)*.14),(cos(a)*.2,11.4+g.uniform(.4,1.3),zt+sin(a)*.2),.1,.07,0xd8b27a)
    A,B_2=V((.5,9.6,zt-.3)),V((6.9,-.4,zt+2.0)); tubo(m,[A,(A+B_2)/2,B_2],[.24,.2,.13],0xb07a45,8); viga(m,A+V((2.3,-3.0,-2.2)),A+V((2.9,-4.0,3.4)),.17,.17,VG); [viga(m,tuple(A),tuple(A+V((g.uniform(-.5,.0),g.uniform(.2,.8),g.uniform(-.2,.2)))),.09,.07,0xd8b27a) for _ in range(5)]
    for q in ((0,11.5,zt),(.1,8.4,zt),(-2.6,7.0,zt-.6)): tubo(m,pende(q,tuple(A+(B_2-A)*.35),.5,8),.035,CB,4)
    for a,b,d in (((2.6,6.6,zt-1.3),(3.6,5.3,zt+3.0),(4.6,1.0,zt+.6)),((3.6,5.3,zt+3.0),(5.9,1.6,zt+3.1),(4.6,1.0,zt+.6)),((4.6,1.0,zt+.6),(5.9,1.6,zt+3.1),(6.4,-.5,zt+1.7))): pt2(m,a,b,d,0xe9dcc0)
    escotilha(m,1.85,2.9,2.5,2.2); corda(m,(1.3,3.0,11.0)); [barril_(m,(x,1.85,z),.9) for x,z in ((-3.0,8.6),(3.0,8.5))]; m.caixa((1.5,.8,1.0),(2.3,4.5,-8.9),0x6b3a22); m.caixa((1.65,.1,1.15),(2.3,4.95,-8.9),OU); [m.cil(.16,.12,.5,(x,5.25,-8.9),0xa8322c,8) for x in (1.9,2.7)]
    m.ico(.55,(2.4,4.5,-7.6),0xa8322c,1,(1,.8,1)); m.cil(.06,.06,1.0,(2.1,4.9,-7.4),0xd8b27a,5,(.9,0,.6))   # tambor e música a bordo
    for s in (-1,1): escadaC(m,c,s,-.6)
    convesC(m,c,[1.9,5.5,7.3],1.85,((1.4,5.2),(-1.5,.3))); caixote(m,(-1.4,1.85,6.6),.8,.2); m.caixa((1.0,.6,.6),(1.5,2.15,7.2),0x6b3a22); m.cil(.3,.3,1.02,(1.5,2.45,7.2),0xa8322c,8,(0,0,pi/2)); [m.ico(.07,(1.2+.13*i,2.78,7.2+.06*(i%2)),0xf0c65a,0) for i in range(6)]
    limo(m,c,26)
    def V_(i,z,h):
        p=Mod(); vg=c['vg'][i]
        if i==0: ferrada(p,vg[0][0],0,vg[0][1],0xf1e6cf,0xa8322c,.32,3); rasgada(p,vg[1][0]-.1,0,vg[1][1]*.9,vg[1][1]*1.05,4.0,0xa8322c,0xf1e6cf,31,.7,3,1)
        if i==1: ferrada(p,vg[0][0],0,vg[0][1],0xa8322c,OU,.3,5); ferrada(p,vg[1][0],0,vg[1][1],0xf1e6cf,0xa8322c,.25,6)
        junta(m,p,(0,0,z))
    TIMAO(m,c,-7.7); esporao(m,c,0x7d1a1c,0x4b4f56,1.1); caca(m,c,.95); mastros(m,k,V_,(0,1))
    o=0xe6dcc2; D=caveira2(.34,.8,.1)+caveira2(.66,.8,.1)+[(ci(.5,.14,.08),o),([(.45,.22),(.55,.22),(.57,.48),(.43,.48)],o),osso2(.46,.46,.38,.74,.016),osso2(.54,.46,.62,.74,.016),osso2(.55,.26,.68,.34,.013),osso2(.68,.36,.76,.06,.011),osso2(.45,.26,.34,.38,.013)]   # ele em pé em cima de duas caveiras
    bandeira(m,(0,22.9,-1.1),4.2,2.7,0x171417,D); viga(m,(0,6.6,za-.1),(0,11.2,za-1.2),.12,.12,OU2); bandeira(m,(0,11.1,za-1.25),3.0,1.9,0xa8322c,caveira2(.42,.4,.24),sem=8)
    amarra(m,c,-1)
# ---------- 3. Satisfaction (Henry Morgan): francês antigo, popa muito alta, azul e ouro; rasgado pelo recife de Lajas, cheio de canoas para subir o rio
base('satis',B=[(-11.8,2.7),(-9,3.4),(-5,3.95),(0,4.15),(4,3.95),(7,3.25),(9.4,2.2),(11.2,1.1),(12.4,.09)],K=[(-11.8,-1.2),(-8.5,-1.85),(5,-1.85),(8.4,-1.5),(10.6,-.5),(11.6,.7),(12.4,2.1)],sh=(2.8,.0125,.0125),y1=1.7,zq=-3.6,yq=4.3,zf=6.9,yf=3.7,sx=2.6,
   cores=[0x5a3a28,0x5a3a28,0x7a5032,0x8a5c38,0x2f4f7c,0x27406a,0xd9a441],cast=0x27406a,cast2=0x35568a,trim=0xd9a441,porta=0x8a2a24,jan=5,lamp=2,gur=(8.6,18.2),mt=[(-.4,20.6,.4),(7.7,12.2,.34),(-8.2,14.6,.27)],yb=[3.3,5.2,6.0],can=[],mcor=0xa9713d,vg=[[(11.0,11.0),(16.6,7.4)],[(10.2,8.0)],[(10.2,6.0)]])
def satis(m):
    k='satis'; c=CSC[k]; navioP(m,c); za=c['K'][0][0]; popaAlta(m,c,-7.0,6.5,0x27406a,0x35568a,5); galeriaL(m,c,-9.6,2.9,2.6,2.3); galeriaL(m,c,-9.6,.7,2.0,1.6,0x7a5032)
    c2=dict(c); c2['yq']=6.5; c2['K']=c['K']; B0=c['B']; c2['B']=[(z,b*.86) for z,b in B0]; popaAlta(m,c2,-9.2,8.4,0x35568a,0x27406a,4); lampA(m,c,-9.2,8.4,.6,.86)   # o segundo andar da popa
    canos(m,c,[-5.6,-3.4,-1.2,1.0,3.2,5.4],1.25,1.0,c['porta'],OU); canos(m,c,[7.6],3.1,.8,c['porta'],OU)
    friso(m,c,-3.2,10.6,-.14,0xf0c65a,26,.11,'los'); friso(m,c,-11.2,-4.2,1.05,0xf0c65a,12,.13,'bola')
    for s in (-1,1):   # colunas torcidas e dois leões na popa
        x=ip(za,c['B'])*.9; [coluna(m,s*(x+.02),2.1+1.5*i,za-.2,1.5,.11,OU,0xf0c65a) for i in range(3)]; m.ico(.36,(s*x,7.0,za-.3),OU,1); m.ico(.24,(s*x,7.0,za-.6),0xf0c65a,1); [m.ico(.05,(s*x+q*.1,7.08,za-.8),0x1a1214,0) for q in (-1,1)]
    # brasão na popa
    q=Mod(); emblema(q,(0,0,0),.42,'morgan',OU); junta(m,q,(0,9.3,za-.12),pi)
    # o recife: rombo na proa a boreste, costelas à mostra, coral preso e uma vela passada por fora para segurar a água
    s=1; zc,yc=8.3,.55; L=[]
    for i in range(13): a=i/13*2*pi; L.append(noC(c,s,zc+cos(a)*1.75*G.uniform(.75,1.15),yc+sin(a)*.95*G.uniform(.7,1.15),.1)[0])
    n=nr(c,s,zc,yc); q0=noC(c,s,zc,yc,.1)[0]
    for i in range(13):
        a,b=L[i],L[(i+1)%13]; t=(q0,a,b) if (a-q0).cross(b-q0).dot(n)>0 else (q0,b,a); m.t.append((*t,hexc(0x0d0b0c))); d=(a-q0).normalized(); viga(m,a-d*.15,a+d*G.uniform(.25,.7)+n*G.uniform(.1,.5),.3,.09,(0xc39a63,0xa8804c,0x7a5032)[i%3])
    for z in (7.2,7.9,8.6,9.3): a=noC(c,s,z,-.25,.13)[0]; b=noC(c,s,z,1.3,.13)[0]; viga(m,a,b,.2,.16,0x6b4a30)
    for z,y,r in ((6.2,-.1,.5),(9.9,.0,.42),(7.4,-.35,.6),(5.2,-.25,.35)): p,_=noC(c,s,z,y,.1); m.ico(r,tuple(p),0xb9806a,1,(1,.8,1.2),rui=.5); [tubo(m,[tuple(p),tuple(p+V((.3*cos(i*2),.45,.3*sin(i*2))))],[.09,.05],0xc98f78,5) for i in range(3)]
    P=lambda u,v:noC(c,s,5.9+u*2.0+.15*sin(v*9),2.5-v*2.9,.2+.06*sin(u*9+v*7))[0]   # vela de tapar rombo
    for i in range(6):
        for j in range(7): a,b,d,e=P(i/6,j/7),P((i+1)/6,j/7),P((i+1)/6,(j+1)/7),P(i/6,(j+1)/7); pt2(m,a,b,d,0xe2d5b8 if (i+j)%3 else 0xcdbd9a); pt2(m,a,d,e,0xe2d5b8 if (i+j)%3 else 0xcdbd9a)
    for u in (0,.5,1): a=P(u,0); tubo(m,[a,(a.x-.25,c['S'](6.5)+.3,a.z),(a.x-1.2,c['S'](6.5)+.2,a.z)],.045,0xb59a6a,5)
    taboas(m,c,1,[(3.6,.35,1.8),(3.9,.68,1.5)]); taboas(m,c,-1,[(7.2,.6,2.2),(6.8,.92,1.6),(-4.0,.5,1.6)]); [furo(m,c,-1,z,y,.24) for z,y in ((2.2,2.2),(-2.3,.5))]
    # queimado da explosão do Oxford: manchas pretas na borda da proa
    for z in (7.4,8.4,9.2): remendo(m,c,-1,z,2.9,.9,.5,0x1c1718,0x1c1718,.0)
    # canoas do rio Chagres: no convés e penduradas do lado
    def canoa(p,cor): casco_bote(p,2.5,.5,.5,cor,0xc39a63); [p.caixa((.8,.07,.22),(0,.36,z),0x8a5c38) for z in (-1.0,0,1.0)]
    for x,y,z,co,ry in ((-1.15,2.05,2.6,0x6b4a30,.05),(1.15,2.05,2.5,0x8a5c38,-.06),(0,2.75,2.5,0xa9713d,.02)): maos(m,x,y-.22,z,1,lambda p:canoa(p,co),ry)
    [m.caixa((3.6,.2,.24),(0,1.78,2.5+d),MA2) for d in (-1.4,1.4)]
    for s2 in (-1,1):
        x=ip(.6,c['B'])+.95; maos(m,s2*x,2.2,.6,1,lambda p:canoa(p,0x35568a if s2>0 else 0x8a2a24)); [(viga(m,(s2*(x-1.6),3.1,z),(s2*(x+.1),4.3,z),.13,.16,MD),tubo(m,[(s2*x,4.25,z),(s2*x,2.6,z)],.035,CB,4)) for z in (-1.0,2.2)]
    convesC(m,c,[5.0],1.7,((-.4,5.0),)); escotilha(m,1.7,-2.2,1.8,1.3); corda(m,(1.2,3.7,8.9)); [barril_(m,(x,1.7,z),.9) for x,z in ((-3.0,5.9),(3.0,5.8),(3.1,-2.3))]; m.caixa((1.1,.7,.7),(-2.9,2.05,-2.2),0x8a5c38); m.cil(.36,.36,1.12,(-2.9,2.4,-2.2),0x6b3a22,8,(0,0,pi/2)); [m.ico(.07,(-3.1+.14*i,2.82,-2.1+.06*(i%2)),0xf0c65a,0) for i in range(5)]   # arca do saque do Panamá
    for s2 in (-1,1): escadaC(m,c,s2,-1.6)
    limo(m,c,44)
    zf_=c['mt'][1][0]; g=random.Random(9)   # mastro da frente partido, emendado com verga e corda
    for i in range(7): a=i/7*2*pi; viga(m,(cos(a)*.17,11.9,zf_+sin(a)*.17),(cos(a)*.22,11.9+g.uniform(.3,1.1),zf_+sin(a)*.22),.11,.08,0xd8b27a)
    viga(m,(.3,7.4,zf_+.1),(.42,15.6,zf_+.1),.22,.22,VG); [m.cil(.5,.5,.3,(.15,y,zf_),0xc9a86c,9,esc=(1,1,.9)) for y in (8.2,9.3,11.1)]
    def V_(i,z,h):
        p=Mod(); vg=c['vg'][i]
        if i==0: ferrada(p,vg[0][0],0,vg[0][1],0xefe3c8,0x27406a,.32,2); ferrada(p,vg[1][0],0,vg[1][1],0xefe3c8,0x27406a,.25,3)
        if i==1: rasgada(p,vg[0][0]-.1,0,vg[0][1]*.9,vg[0][1]*.85,4.4,0xe2d5b8,0xc9b892,41,.6,4)
        if i==2: ferrada(p,vg[0][0],0,vg[0][1],0xefe3c8,0x27406a,.2,6)
        junta(m,p,(0,0,z))
    TIMAO(m,c,-5.1); esporao(m,c,0x5a3a28,0x4b4f56,1.0); caca(m,c,.95); mastros(m,k,V_,(0,))
    sj=[([(0,.4),(1,.4),(1,.6),(0,.6)],0xa8322c),([(.42,0),(.58,0),(.58,1),(.42,1)],0xa8322c)]; bandeira(m,(0,20.5,-.5),4.4,2.7,0xf4ecd8,sj); viga(m,(0,9.6,za+.1),(0,14.2,za-.9),.12,.12,OU2); bandeira(m,(0,14.1,za-.95),3.2,2.0,0xf4ecd8,sj,sem=6)
    amarra(m,c,-1,8)
# ---------- chalupas de um mastro só: retranca embaixo, carangueja em cima
def panoL(m,A,B,C,D,cores,sem=1,n=10,nv=8,bel=.7,rasg=0):   # vela de quatro pontas no plano do mastro (x = barriga)
    A,B,C,D=map(V,(A,B,C,D)); g=random.Random(sem); P=lambda u,v:(A*(1-u)+B*u)*(1-v)+(D*(1-u)+C*u)*v+V((bel*sin(pi*min(1,u*.95+.05))*sin(pi*min(1,v*.9+.05)),0,0)); T=[1-rasg*g.random() for _ in range(n)]
    for i in range(n):
        for j in range(nv):
            if j/nv>T[i]: continue
            a,b,c,d=P(i/n,j/nv),P((i+1)/n,j/nv),P((i+1)/n,(j+1)/nv),P(i/n,(j+1)/nv); co=cores[(i if len(cores)>1 else 0)%len(cores)]
            if (j+1)/nv>T[i]: pt2(m,a,b,(c+d)/2,co)
            else: pt2(m,a,b,c,co); pt2(m,a,c,d,co)
base('william',B=[(-7.6,1.55),(-5.5,2.05),(-2.5,2.4),(.8,2.5),(3.8,2.15),(6,1.45),(7.6,.72),(8.6,.07)],K=[(-7.6,-.7),(-5,-1.15),(4.2,-1.15),(6.4,-.8),(7.8,.0),(8.6,1.3)],sh=(1.65,.0115,.0085),y1=.95,zq=-4.2,yq=1.9,zf=5.6,yf=1.25,sx=1.35,
   cores=[0xe6dcc2,0xe6dcc2,0x2f6a5a,0x2f6a5a,0x275a4c,0x2f6a5a,0xe6dcc2],cast=0x2f6a5a,cast2=0x3b7d6b,trim=0xe2b45c,porta=0xb5431f,jan=3,lamp=1,gur=(4.9,14.6),mt=[(1.5,16.2,.28)],yb=[2.2],can=[],mcor=0xb07a45,vg=[[]])
def chalupa(m,k): c=CSC[k]; navioP(m,c); return c,c['K'][0][0],c['mt'][0][0]
def william(m):
    c,za,zm=chalupa(m,'william'); canos(m,c,[-1.8,2.6],1.15,.9,c['porta'],0xe2b45c,.7); taboas(m,c,1,[(-.2,.35,1.6)]); taboas(m,c,-1,[(4.0,.5,1.4),(-3.4,.4,1.3)]); [furo(m,c,1,z,y,r) for z,y,r in ((.6,1.2,.16),(-3.3,1.15,.2),(4.4,1.2,.13))]
    for s in (-1,1):   # dois canhõezinhos giratórios na popa
        x=ip(-5.6,c['B'])*.93; m.cil(.05,.05,.5,(s*x,2.95,-5.6),0x3a3a3e,6); m.cil(.09,.07,.75,(s*(x+.15),3.25,-5.6),0x2b2c31,7,(0,0,-s*pi/2)); escadaC(m,c,s,-.4,4)
    escotilha(m,.95,-.6,1.3,1.1); barril_(m,(1.5,.95,4.4),.72); barril_(m,(-1.5,.95,4.3),.72); barril_(m,(-.9,.95,4.7),.66); corda(m,(.6,1.25,6.3),.28); [m.cil(.09,.09,.34,(x,1.1,z),0x2f4a2c,6) for x,z in ((1.3,3.4),(1.45,3.15),(1.1,3.2))]; m.cil(.09,.09,.34,(1.0,1.02,2.9),0x2f4a2c,6,(pi/2,0,.5))   # garrafas: estavam bebendo quando foram pegos
    b=Mod(); casco_bote(b,1.9,.5,.42,0x8a5230,0xe2b45c); junta(m,b,(3.3,-.05,-4.6),.25); tubo(m,pende((1.9,1.7,-6.2),(2.83,.5,-6.3),.12),.03,0xb59a6a,4)   # a canoa do William
    TIMAO(m,c,-5.6,.78); mastros(m,'william',lambda i,z,h:None)
    # retranca arrancada pela bala: metade no lugar, metade caída na água, a vela de chita listrada rasgada até ela
    y=2.95; q=zm-3.6; viga(m,(0,y,zm-.2),(0,y+.12,q),.2,.2,VG); g=random.Random(5); [viga(m,(0,y+.1,q),(g.uniform(-.25,.25),y+.1+g.uniform(-.25,.3),q-g.uniform(.3,.8)),.09,.06,0xd8b27a) for _ in range(6)]
    a,b_=V((.25,y-.35,q-.5)),V((2.7,-.35,q-4.4)); tubo(m,[a,b_],[.11,.08],VG,7); [viga(m,tuple(a),tuple(a+V((g.uniform(-.2,.2),g.uniform(0,.4),g.uniform(.2,.6)))),.08,.05,0xd8b27a) for _ in range(5)]; tubo(m,pende((0,y+.1,q+.2),tuple(a+(b_-a)*.2),.15,5),.03,CB,4); tubo(m,pende((0,2.9,za),tuple(a+(b_-a)*.75),.3,7),.03,CB,4)
    G1=(0,11.2,zm-.25); G2=(0,14.0,zm-6.4); viga(m,G1,G2,.15,.15,VG); tubo(m,[(0,15.6,zm),G2],.03,CB,4); tubo(m,[(0,15.0,zm),(0,12.6,zm-3.3)],.03,CB,4)
    LI=(0xb5431f,0xf3ead6); panoL(m,(0,11.1,zm-.3),(0,13.85,zm-6.2),(.9,1.0,zm-6.0),(0,y+.15,zm-.3),LI,3,12,9,.9,.42)
    viga(m,(0,2.35,7.6),(0,4.8,14.2),.0+.1,.1,VG); ferr=[(0,4.6+.02*i,13.2-i*.62) for i in range(1)]; buj(m,(0,13.6,zm+.3),(0,4.95,14.1),(0,3.1,zm+2.2),0xf3ead6)
    o=0xe6dcc2; D=[osso2(.22,.94,.6,.56,.022,0xc9d0d4),osso2(.66,.94,.28,.56,.022,0xc9d0d4)]+caveira2(.44,.3,.22)   # caveira e duas espadas cruzadas, a bandeira do Rackham
    bandeira(m,(0,16.1,zm-.1),2.9,1.9,0x171417,D,sem=3); limo(m,c,22); amarra(m,c,1,6)
# 5. Mary: a chalupa mercante que elas tomaram na costa da Jamaica e levaram embora; marcas da abordagem
base('mary',B=[(-7.9,1.9),(-6,2.4),(-3,2.75),(.5,2.8),(3.5,2.5),(5.8,1.75),(7.4,.9),(8.4,.08)],K=[(-7.9,-.8),(-5,-1.25),(4,-1.25),(6.2,-.9),(7.6,-.05),(8.4,1.35)],sh=(1.9,.012,.012),y1=1.1,zq=-3.3,yq=2.9,zf=4.9,yf=2.0,sx=1.55,
   cores=[0x33506f,0x33506f,0xc8a45a,0xd8b56a,0xc8a45a,0x33506f,0xf1e7d0],cast=0x33506f,cast2=0x436689,trim=0xf1e7d0,porta=0x8a2a24,jan=4,lamp=1,gur=(5.3,13.6),mt=[(.9,16.8,.3)],yb=[2.5],cs=10.6,can=[],mcor=0x9a6a40,vg=[[(12.6,6.4)]])
def mary(m):
    c,za,zm=chalupa(m,'mary'); canos(m,c,[-1.4],1.2,.85,c['porta'],0xf1e7d0,.65); friso(m,c,-2.8,7.0,-.16,0xf1e7d0,18,.08,'los')
    # casinha com telhado no convés de ré e chaminé do fogão
    zc=-6.15; m.caixa((2.4,1.5,2.2),(0,3.6,zc),0x436689,bis=.02); m.caixa((2.8,.16,2.6),(0,4.42,zc),0xf1e7d0,bis=.02); m.caixa((2.6,.1,2.4),(0,4.3,zc),0xd8c08a,bis=.01); [m.caixa((.14,1.5,.14),(q*1.2,3.6,zc+d*1.1),0xf1e7d0,bis=.01) for q in (-1,1) for d in (-1,1)]
    [junta(m,janelaR(.7,.95,0x33506f,0xd8c08a,1,2,3,4+int(d),1),(q*1.2,3.3,zc+d*.5),q*pi/2,0,0,.72) for q in (-1,1) for d in (-1,1)]; junta(m,portaR(2.0,0x8a2a24,0x33506f,0xd8c08a,'read'),(0,2.9,zc+1.12),0,0,0,.66); m.cil(.14,.14,.9,(.75,4.9,-6.7),0x3a3a3e,7); m.cil(.24,.05,.22,(.75,5.45,-6.7),0x3a3a3e,7)
    # carga de mercador: fardos, rolos de fumo, rede
    g=random.Random(3)
    for x,y,z,l in ((-.8,1.1,2.6,.95),(.25,1.1,2.7,.9),(-.3,1.1,1.75+.1,.0),(-.3,2.0,2.6,.8)):
        if l: caixote(m,(x,y,z),l,g.uniform(-.2,.2))
    for x,z in ((1.45,2.5),(1.5,1.75),(1.45,3.2)): m.cil(.34,.34,.8,(x,1.45,z),0x8a5c38,9,(0,0,pi/2)); [m.cil(.36,.36,.06,(x+d,1.45,z),0xd9bd84,9,(0,0,pi/2)) for d in (-.25,.25)]
    for i in range(7): viga(m,(-1.35+i*.33,1.2,3.3),(-1.0+i*.25,2.85,2.6),.03,.03,0xd9bd84); viga(m,(-1.0+i*.25,2.85,2.6),(-1.35+i*.33,1.2,1.9),.03,.03,0xd9bd84)
    barril_(m,(-1.9,1.1,-2.3),.8); barril_(m,(1.9,1.1,-2.4),.8); corda(m,(.6,2.0,5.9),.28); [m.ico(.16,(x,2.25,z),0xd98a2b,0) for x,z in ((-.9,5.6),(-.7,5.8),(-1.0,5.9),(-.85,5.72))]; m.caixa((.7,.22,.7),(-.87,2.08,5.75),MA2)
    # marcas da abordagem: borda quebrada, ganchos ainda presos com a corda cortada, porta e costado com golpe de machado
    for z in [1.4+i*.3 for i in range(7)]: p_=(-ip(z,c['B'])*.94,c['S'](z)-.05,z); viga(m,p_,(p_[0]+g.uniform(-.3,.15),p_[1]+g.uniform(.1,.5),z+g.uniform(-.2,.2)),.13,.09,0xc39a63)
    for z,l in ((-.8,1.5),(.6,2.1),(3.9,1.2)):
        x=-ip(z,c['B'])*.94; y=c['S'](z); tubo(m,[(x+.25,y-.1,z),(x+.1,y+.25,z),(x-.1,y+.2,z),(x-.18,y-.1,z)],.05,0x3a3a3e,6); [tubo(m,[(x-.1,y+.2,z),(x+.15,y+.25,z+d*.2),(x+.25,y-.05,z+d*.3)],[.045,.04,.01],0x3a3a3e,5) for d in (-1,1)]; tubo(m,[(x-.18,y-.1,z),(x-.25,y-.6,z+.05),(x-.22,y-l,z+.1)],.045,0xb59a6a,5); m.ico(.08,(x-.22,y-l,z+.1),0xd9bd84,0)
    for z,y in ((2.2,1.35),(2.6,1.15),(-2.6,1.3),(5.0,1.5)): a,_=noC(c,-1,z-.28,y+.2,.1); b_,_=noC(c,-1,z+.28,y-.2,.1); viga(m,a,b_,.1,.07,0x1a1416)
    remendo(m,c,1,3.6,.8,1.3,.6,0x8d949b); taboas(m,c,1,[(-3.0,.5,1.7)],0xb98a55); [furo(m,c,-1,z,y,.15) for z,y in ((-.2,.8),(3.2,.7))]
    for s in (-1,1): escadaC(m,c,s,-.5,5)
    TIMAO(m,c,-4.15,.74); mastros(m,'mary',lambda i,z,h:ferrada(m,12.6,z,6.4,0xf1e7d0,0x33506f,.22,4),(0,))
    y=4.55; viga(m,(0,y,zm-.25),(0,y+.35,zm-8.6),.19,.19,VG); tubo(m,[(0,y+.42+.03*i+.05*sin(i*1.7),zm-.6-i*.78) for i in range(10)],[.2,.32,.27,.34,.28,.33,.26,.3,.22,.12],0xf1e7d0,8); viga(m,(0,y+.85,zm-.3),(0,y+1.15,zm-7.4),.13,.13,VG); [m.cil(.36,.36,.07,(0,y+.5+.04*i,zm-1.0-i*1.35),0x33506f,8,(pi/2,0,0),esc=(1,1,1)) for i in range(6)]
    tubo(m,[(0,15.8,zm),(0,y+.35,zm-8.5)],.03,CB,4); tubo(m,[(0,y+.3,zm-8.0),(.5,3.1,za+.3)],.035,CB,4)
    F=[(0,3.92+.185*i,9.0+i*.52) for i in range(9)]; tubo(m,F,[.08,.17,.21,.17,.22,.18,.19,.13,.05],0xf1e7d0,7)   # bujarrona ferrada no pau da proa
    o=0xe6dcc2; bandeira(m,(0,16.7,zm-.1),3.4,1.5,0x171417,caveira2(.3,.34,.24,2.2)+[osso2(.52,.66,.92,.3,.03,0xc9d0d4),osso2(.52,.56,.58,.8,.02,0xd9a441)],rasgo=1,sem=4)
    viga(m,(0,3.9,za+.1),(0,6.6,za-.7),.09,.09,0x9a6a40); bandeira(m,(0,6.5,za-.75),2.0,1.3,0xa8322c,[([(0,0),(.42,0),(.42,.45),(0,.45)],0xf4ecd8),([(.17,0),(.25,0),(.25,.45),(.17,.45)],0xa8322c),([(0,.18),(.42,.18),(.42,.27),(0,.27)],0xa8322c)],rasgo=1,sem=7); limo(m,c,18); amarra(m,c,-1,6)
NL=dict(teach=qar,roberts=fortuna,morgan=satis,bonny=william,read=mary)
if __name__=='__main__':
    import base64,struct
    AQ=RL+'fonte/gente/galeria_lendas/navios.json'; J=json.load(open(AQ)) if os.path.exists(AQ) else {}
    for _nk,_nf in NL.items():
        if _arg and _nk not in _arg: continue
        M.clear(); nome('L_'+_nk,_nf); S_=soltas(M['L_'+_nk]); print(_nk,len(M['L_'+_nk].t),'soltas:',len(S_),S_[:45],flush=True); exec(_exp); J[_nk]=out['L_'+_nk]
    json.dump(J,open(AQ,'w'),separators=(',',':')); print('KB',os.path.getsize(AQ)//1024)
