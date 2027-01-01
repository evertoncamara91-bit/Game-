# Peças ricas dos navios (01/01/2027, pedido do dono): porta, janela, gávea, timão e ponta da proa de ataque. Desenho nosso: madeira gasta, ferragem e entalhe.
# Entra por exec dentro de lendas_navios.py (usa Mod, viga, quad, tri, tubo, junta...). Toda peça olha para +z, com a base em y=0. Nada pode ficar solto: conferir com `soltas`.
FE,FE2,FEC=0x3f4248,0x2a2c31,0x6a6e76
VID=(0xffdc96,0xf7c877,0xffe3a8,0xeab866,0xd99c4e)
def clar(h,k): return sum(min(255,max(0,int(((h>>d)&255)*k)))<<d for d in (16,8,0))
def arco(w,y0,alt,n=8): return [(-w/2*cos(pi*i/n),y0+alt*sin(pi*i/n)) for i in range(n+1)]   # da esquerda para a direita
def chapa(m,pts,z0,z1,cor,var=.05):   # recorte convexo no plano xy, com espessura
    a=sum(pts[i][0]*pts[(i+1)%len(pts)][1]-pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts))); P=pts if a>0 else pts[::-1]; n=len(P)
    for i in range(1,n-1): tri(m,(*P[0],z1),(*P[i],z1),(*P[i+1],z1),cor,var); tri(m,(*P[0],z0),(*P[i+1],z0),(*P[i],z0),cor,var)
    for i in range(n): a,b=P[i],P[(i+1)%n]; quad(m,(*a,z0),(*b,z0),(*b,z1),(*a,z1),cor,var)
def moldura(m,pts,t,z0,z1,cor,var=.04):   # friso contínuo de largura t em volta de uma linha aberta no plano xy, com canto em meia-esquadria
    N=len(pts); D=[]
    for i,(x,y) in enumerate(pts):
        a=pts[max(0,i-1)]; b=pts[min(N-1,i+1)]; u=V((x-a[0],y-a[1],0)); w=V((b[0]-x,b[1]-y,0)); u=u.normalized() if u.length>1e-6 else w.normalized(); w=w.normalized() if w.length>1e-6 else u; n=V((-u.y-w.y,u.x+w.x,0)).normalized(); k=t/2/max(.5,n.dot(V((-u.y,u.x,0)))); D.append(((x+n.x*k,y+n.y*k),(x-n.x*k,y-n.y*k)))
    for (a,b),(c,d) in zip(D,D[1:]): quad(m,(*b,z1),(*d,z1),(*c,z1),(*a,z1),cor,var); quad(m,(*a,z0),(*a,z1),(*c,z1),(*c,z0),cor,var); quad(m,(*b,z1),(*b,z0),(*d,z0),(*d,z1),cor,var)
    for (a,b),e in ((D[0],1),(D[-1],-1)): q=((*a,z0),(*b,z0),(*b,z1),(*a,z1)); quad(m,*(q if e>0 else q[::-1]),cor,var)
def voluta(m,x,y,z,r,cor,s=1,gi=1,g=.05,v=1.35,a0=0,n=14):   # arabesco enrolado, no plano xy
    tubo(m,[(x+s*cos(a0+gi*t/n*v*2*pi)*r*(1-.86*t/n),y+sin(a0+gi*t/n*v*2*pi)*r*(1-.86*t/n),z) for t in range(n+1)],[g*(1-.45*t/n) for t in range(n+1)],cor,5)
def coluna(m,x,y,z,h,r,c1,c2,torcida=1):   # colunete torneado: base, fuste torcido, capitel
    m.caixa((r*3.1,h*.09,r*3.1),(x,y+h*.045,z),c1,bis=0); m.cil(r*1.35,r*1.5,h*.06,(x,y+h*.12,z),c2,8)
    if torcida:
        N=9; tubo(m,[(x+cos(i*1.5)*r*.3,y+h*(.15+.7*i/(N-1)),z+sin(i*1.5)*r*.3) for i in range(N)],[r*(1.15 if i%2 else .8) for i in range(N)],c1,5)
    else: m.cil(r*.8,r*1.0,h*.72,(x,y+h*.5,z),c1,8); m.cil(r*1.12,r*1.12,h*.05,(x,y+h*.5,z),c2,8)
    m.cil(r*1.6,r*1.1,h*.07,(x,y+h*.89,z),c2,8); m.caixa((r*3.2,h*.08,r*3.2),(x,y+h*.96,z),c1,bis=0)
def janelaR(w,h,mol,ouro,arc=1,nx=3,ny=4,sem=1,peit=1,fundo=0x2a1a14,quebra=0):   # vidro em quadrinhos de chumbo, batente em dois degraus, peitoril e arco entalhado
    m=Mod(); g=random.Random(sem); ah=w*.34*arc; y1=h-ah; A=arco(w,y1,ah,6) if arc else [(-w/2,h),(w/2,h)]
    chapa(m,[(-w/2,-.06),(w/2,-.06)]+A[::-1],-.1,.0,fundo,.0); topo=lambda x:y1+(ah*max(0,1-(x/(w/2))**2)**.5 if arc else ah)
    for i in range(nx):
        x0,x1=-w/2+w*i/nx,-w/2+w*(i+1)/nx
        for j in range(ny):
            a,b=h*j/ny,h*(j+1)/ny; P=[(x0,min(a,topo(x0*.999))),(x1,min(a,topo(x1*.999))),(x1,min(b,topo(x1*.999))),((x0+x1)/2,min(b,topo((x0+x1)/2))),(x0,min(b,topo(x0*.999)))]
            if max(p[1] for p in P)-min(p[1] for p in P)<.03: continue
            co=0x191316 if quebra and g.random()<quebra else g.choice(VID) if g.random()<.86 else 0x7d8f86; c0=((x0+x1)/2,sum(p[1] for p in P)/5); L=[V((c0[0]+(p[0]-c0[0]),c0[1]+(p[1]-c0[1]),.012)) for p in P]
            for k in range(5):
                t=(V((*c0,.022)),L[k],L[(k+1)%5])
                if (t[1]-t[0]).cross(t[2]-t[0]).length>1e-6: m.t.append((*t,hexc(co)))
    for i in range(1,nx): x=-w/2+w*i/nx; viga(m,(x,0,.02),(x,topo(x),.02),.035,.05,FE2,0,(0,0,1))
    for j in range(1,ny):
        y=h*j/ny
        if y<topo(w*.3): X=w/2*(1-max(0,(y-y1)/max(ah,.01))**2)**.5 if y>y1 and arc else w/2; viga(m,(-X,y,.02),(X,y,.02),.05,.035,FE2,0,(0,1,0))
    for d,z,t,co in ((.05,.05,.13,mol),(.155,.1,.11,ouro)):   # batente em dois degraus
        K_=w/2+d; B_2=arco(2*K_,y1,ah+d,6) if arc else [(-K_,h+d),(K_,h+d)]; P=[(-K_,-.02)]+B_2+[(K_,-.02)]
        moldura(m,P,t,-.06,z+.06,co)
    if arc: m.caixa((.16,.24,.26),(0,h+.12,.09),ouro,bis=.02); m.ico(.07,(0,h+.14,.23),clar(ouro,1.15),0)
    if peit: m.caixa((w+.5,.1,.32),(0,-.07,.1),mol,bis=0); m.caixa((w+.38,.07,.24),(0,-.15,.07),ouro,bis=0); [(m.caixa((.1,.2,.16),(s*w*.42,-.27,.05),mol,bis=.02),m.ico(.055,(s*w*.42,-.36,.1),ouro,0)) for s in (-1,1)]
    return m
def portaR(H,fo,mol,ouro,est='',w=1.0,sem=1):   # porta em arco: tábuas, dobradiça forjada, argola, vigia com grade, batente entalhado, soleira
    m=Mod(); g=random.Random(sem); ah=.3; y1=H-ah; A=arco(w,y1,ah,8); topo=lambda x:y1+ah*max(0,1-(x/(w/2))**2)**.5
    chapa(m,[(-w/2,0),(w/2,0)]+A[::-1],-.12,.0,0x1c1210,0); n=6
    for i in range(n):
        x0,x1=-w/2+w*i/n+.006,-w/2+w*(i+1)/n-.006; k=(.86,1.06,.94,1.12,.9,1.02)[i]; chapa(m,[(x0,.03),(x1,.03),(x1,topo(x1)),(x0,topo(x0))],-.02,.05+.012*(i%2),clar(fo,k),.05)
    for y in (H*.2,H*.66):   # dobradiças com ponta de lança
        m.caixa((w*.74,.085,.04),(-w*.1,y,.075),FE,bis=0); chapa(m,[(w*.25,y-.085),(w*.44,y),(w*.25,y+.085)],.05,.1,FE); [m.ico(.032,(-w*.42+w*.2*i,y,.1),FEC,0) for i in range(4)]; m.cil(.05,.05,.18,(-w*.47,y,.08),FE2,6)
    yv=H*.44+.22; m.caixa((.3,.3,.03),(0,yv,.065),FE2,bis=.02)   # vigia com grade
    for x0,x1 in ((-.11,0),(0,.11)): m.caixa((.095,.22,.012),((x0+x1)/2,yv,.085),g.choice(VID[:3]),bis=0,var=0)
    for a in (-.11,0,.11): viga(m,(a,yv-.13,.095),(a,yv+.13,.095),.028,.03,FE); 
    viga(m,(-.13,yv,.1),(.13,yv,.1),.03,.028,FE); tubo(m,[(w*.33+cos(a)*.085,H*.42+sin(a)*.085-.07,.1) for a in [i/9*2*pi for i in range(10)]],.018,ouro,5); m.caixa((.11,.24,.035),(w*.33,H*.42,.065),FE,bis=.02); m.ico(.045,(w*.33,H*.42+.02,.1),ouro,0)
    for s in (-1,1):   # pilares do batente
        x=s*(w/2+.13); m.caixa((.24,H-.1,.24),(x,(H-.1)/2,.05),mol,bis=.02); m.caixa((.32,.2,.32),(x,.1,.07),clar(mol,.85),bis=.02); m.caixa((.14,H*.52,.05),(x,H*.47,.175),ouro,bis=0); m.caixa((.09,H*.45,.03),(x,H*.47,.2),clar(mol,1.15),bis=0); [m.ico(.045,(x,H*k,.21),ouro,0) for k in (.24,.47,.7)]; m.caixa((.33,.13,.32),(x,y1+.02,.07),ouro,bis=.02); voluta(m,x,y1+.2,.1,.13,ouro,s,1,.045,1.2,-pi/2)
    B_2=arco(w+.2,y1+.02,ah+.12,8)
    moldura(m,B_2,.24,-.07,.18,mol,.09); moldura(m,B_2,.09,.1,.225,ouro)
    m.caixa((w+.56,.1,.36),(0,.03,.1),clar(mol,.8),bis=.02)
    emblema(m,(0,H+.2,.24),.19,est,ouro); return m
def emblema(m,p,r,est,ouro):   # a marca de cada dono, usada na porta, na popa e no cubo do timão
    x,y,z=p; q=Mod()
    q.cil(r,r*1.08,.1,(0,0,-.05),clar(ouro,.8),10,(pi/2,0,0)); tubo(q,[(cos(a)*r,sin(a)*r,.0) for a in [i/12*2*pi for i in range(13)]],r*.14,ouro,5); o=0xe6dcc2
    if est=='teach': q.ico(r*.55,(0,r*.14,.04),o,1,(1,1,.7)); q.caixa((r*.6,r*.4,r*.45),(0,-r*.42,.04),o,bis=0); [q.ico(r*.17,(s*r*.23,r*.1,r*.4),0x120f11,0) for s in (-1,1)]; [tubo(q,[(s*r*.35,r*.5,.04),(s*r*.75,r*.85,.06),(s*r*.7,r*1.3,.1)],[r*.13,r*.1,r*.02],0x4a3a30,5) for s in (-1,1)]
    elif est=='roberts': [q.cil(a,b,r*.5,(0,d,.07),0xf1e6cf,7) for d,a,b in ((-r*.27,r*.34,r*.06),(r*.27,r*.06,r*.34))]; [q.cil(r*.44,r*.44,r*.1,(0,d,.07),0xa8322c,8) for d in (-r*.56,r*.56)]; [q.cil(r*.13,0,r*.42,(cos(a)*r*1.25,sin(a)*r*1.25,0),0xf0c65a,4,(0,0,a-pi/2)) for a in [i/10*2*pi for i in range(10)]]
    elif est=='morgan': q.caixa((r*1.5,r*.34,.05),(0,0,.04),0xa8322c,bis=0); q.caixa((r*.34,r*1.5,.056),(0,0,.04),0xa8322c,bis=0); q.cil(r*.62,r*.5,r*.3,(0,r*1.28,.0),0xf0c65a,8); [q.cil(0.0+r*.02,r*.12,r*.4,(x*r,r*1.6,.0),0xf0c65a,4) for x in (-.5,0,.5)]; [q.ico(r*.1,(x*r,r*1.83,.0),0xa8322c,0) for x in (-.5,0,.5)]
    elif est=='bonny': [(viga(q,(-s*r*.95,-r*.95,.05),(s*r*.95,r*.95,.05),r*.05,r*.16,0xc9d0d4,0,(0,0,1)),viga(q,(-s*r*.85,-r*.5,.06),(-s*r*.5,-r*.85,.06),r*.1,r*.1,0x8a5230),q.ico(r*.11,(-s*r*1.0,-r*1.0,.05),ouro,0)) for s in (-1,1)]; q.ico(r*.3,(0,0,.08),0xb5431f,0,(1,1,.6))
    elif est=='read':
        for i in range(8): a=i/8*2*pi; l=r*(.95 if i%2==0 else .6); b=r*.17; u=V((cos(a),sin(a),0)); w=V((-sin(a),cos(a),0)); c0=V((0,0,.09)); t=u*l+V((0,0,.03)); e,f=u*b*1.2+w*b+V((0,0,.03)),u*b*1.2-w*b+V((0,0,.03)); tri(q,c0,t,e,0xf1e7d0,0); tri(q,c0,f,t,0x8a2a24 if i%2==0 else 0xc8a45a,0)
    elif est=='corvo': q.ico(r*.5,(0,0,.05),0xb3261e,1,(1,1,.6)); q.caixa((r*.16,r*.8,r*.3),(0,0,r*.26),0x0e0c0e,bis=0); [viga(q,(s*r*.1,r*.25,r*.4),(s*r*.95,r*.75,r*.2),r*.12,r*.28,0x141316) for s in (-1,1)]
    elif est=='carrasco': q.ico(r*.52,(0,0,.05),0xf2b92e,1,(1,1,.6)); q.caixa((r*.72,r*.17,r*.2),(0,0,r*.32),0x0e0c0e,bis=0); [q.ico(r*.16,(cos(a)*r*.86,sin(a)*r*.86,.06),0xd9bf9a,0) for a in [i/9*2*pi for i in range(9)]]
    else: q.ico(r*.5,(0,0,.05),ouro,1,(1,1,.6))
    junta(m,q,p)
def faixaJan(w,n,mol,ouro,est='',h=1.25,sem=1,arc=1,quebra=0):   # correnteza de janelas da popa: colunas, peitoril com balaústre, cornija de dentinhos e brasão. Largura w, centro em x=0
    m=Mod(); e=w/n; m.caixa((w+.12,h+.4,.14),(0,h/2+.2,-.02),clar(mol,.7),bis=0); m.caixa((w+.3,.12,.34),(0,0,.1),mol,bis=.02); m.caixa((w+.4,.08,.42),(0,.1,.13),ouro,bis=0)
    for i in range(n): junta(m,janelaR(e*.66,h-.12,mol,ouro,arc,3 if e>.62 else 2,4,sem+i,0,quebra=quebra),(-w/2+e*(i+.5),.27,.07))
    for i in range(n+1): coluna(m,-w/2+e*i,.12,.16,h+.22,.06,ouro if i%2==0 else mol,clar(ouro,.8),i%2==0)
    y=h+.4; m.caixa((w+.34,.14,.36),(0,y,.11),mol,bis=.02); m.caixa((w+.46,.07,.46),(0,y+.1,.14),ouro,bis=0); k=int(w/.24); [m.caixa((.09,.08,.1),(-w/2+w*(i+.5)/k,y-.03,.31),ouro,bis=0) for i in range(k)]
    k=int(w/.3)   # almofadas entalhadas embaixo
    m.caixa((w+.1,.34,.16),(0,-.2,.04),clar(mol,.82),bis=0); [(m.caixa((.2,.2,.05),(-w/2+w*(i+.5)/k,-.2,.13),mol,(0,0,pi/4),.01),m.ico(.05,(-w/2+w*(i+.5)/k,-.2,.17),ouro,0)) for i in range(k)]; m.caixa((w+.24,.07,.26),(0,-.38,.06),ouro,bis=0)
    for s in (-1,1): voluta(m,s*(w/2+.02),-.55,.1,.17,ouro,s,-1,.05,1.3,pi/2)
    return m
def gaveaR(r,mol,ouro,cor,est='',pan=0x8a2a24):   # gávea: centro no mastro, piso em y=0. r = raio do mastro ali
    m=Mod(); Rg=1.28; N=16; C_=lambda a,q,y:(cos(a)*q,y,sin(a)*q)
    for i in range(N):   # piso de tábuas em leque, com a abertura por onde se sobe
        a,b=i/N*2*pi,(i+1)/N*2*pi
        co=FAIXA[i%3]; q=[C_(a,r*.8,0),C_(a,Rg,0),C_(b,Rg,0),C_(b,r*.8,0)]; quad(m,*q[::-1],co,.06); p=[(x,y-.1,z) for x,y,z in q]; quad(m,*p,clar(co,.7),.05); 
    anel=lambda q,y,g,co:tubo(m,[C_(i/N*2*pi,q,y) for i in range(N+1)],g,co,6); anel(Rg,-.05,.085,mol); anel(Rg+.03,-.16,.055,ouro)
    for dx in (-1,1): m.caixa((.16,.2,2.3),(dx*(r+.1),-.2,0),mol,bis=.02); m.caixa((2.3,.18,.15),(0,-.38,dx*(r+.1)),clar(mol,.85),bis=.02)   # travessões do mastro
    for i in range(8):   # mísulas curvas que seguram o piso, da cinta do mastro até a borda
        a=i/8*2*pi+.2; tubo(m,[C_(a,r*.85,-1.05),C_(a,r+.2,-.78),C_(a,r+.55,-.38),C_(a,Rg-.06,-.13)],[.07,.085,.08,.06],mol if i%2 else clar(mol,1.15),5); m.ico(.075,C_(a,r+.03,-1.05),ouro,0)
    m.cil(r*1.14,r*1.14,.2,(0,-1.05,0),FE,10); m.cil(r*1.18,r*1.18,.06,(0,-.9,0),ouro,10)
    for i in range(N):   # mureta de aduelas barrigudas até a cintura, com cintas
        a,b=i/N*2*pi,(i+1)/N*2*pi; co=clar(cor,(1,.86,1.1,.93)[i%4]); ys=((-.02,Rg-.05),(.3,Rg+.07),(.62,Rg+.05))
        for (y0,q0),(y1,q1) in zip(ys,ys[1:]):
            quad(m,C_(b,q0,y0),C_(a,q0,y0),C_(a,q1,y1),C_(b,q1,y1),co,.05); quad(m,C_(a,q0-.09,y0),C_(b,q0-.09,y0),C_(b,q1-.09,y1),C_(a,q1-.09,y1),clar(co,.75),.05)
    anel(Rg+.065,.14,.035,FE); anel(Rg+.085,.45,.035,FE); anel(Rg+.01,.65,.075,mol)
    for i in range(N//2): a=(i+.5)/(N/2)*2*pi; m.cil(.04,.06,.4,C_(a,Rg,.86),ouro if i%2 else mol,6); m.ico(.06,C_(a,Rg,.86),mol if i%2 else ouro,0)
    anel(Rg,1.07,.06,mol); [m.ico(.1,C_(a,Rg,1.17),ouro,0) for a in (pi/4,3*pi/4,5*pi/4,7*pi/4)]
    q=Mod(); emblema(q,(0,0,0),.2,est,ouro); junta(m,q,(0,.36,Rg+.15))
    for s in (-1,1):   # pano da cor do dono pendurado dos lados da marca
        A=[C_(pi/2+s*t,Rg+.1,0) for t in (.3,.42,.54,.66)]; [pt2(m,(a[0],.62,a[2]),(b[0],.62,b[2]),((a[0]+b[0])/2,.12-.1*(i%2),(a[2]+b[2])/2+.04),pan) for i,(a,b) in enumerate(zip(A,A[1:]))]; tubo(m,[(x,.63,z) for x,_,z in A],.035,pan,5)
    viga(m,(Rg*.7,1.07,-Rg*.7),(Rg*.95,1.45,-Rg*.95),.05,.05,FE); viga(m,(Rg*.95,1.45,-Rg*.95),(Rg*1.12,1.42,-Rg*1.12),.04,.04,FE); lanterna(m,(Rg*1.12,1.18,-Rg*1.12),.8)
    m.cil(.13,.1,.22,(-.75,.11,-.55),0x8a5c38,8); tubo(m,[(-.55+cos(a)*.17,.04+.012*i,.62+sin(a)*.17) for i,a in enumerate([k/8*2*pi for k in range(17)])],.03,0xb59a6a,5)   # balde e corda
    return m
TIM={'teach':(0x2b2124,0xd9d0ba,0x6e1f1c),'roberts':(0xa8322c,0xd9a441,0xf0c65a),'morgan':(0x27406a,0xd9a441,0x6b4a30),'bonny':(0x8a5230,0xe2b45c,0x2f6a5a),'read':(0xc8a45a,0xf1e7d0,0x33506f),'corvo':(0x1b1a1c,0x3a3840,0x5a4a3a),'carrasco':(0x241f22,0x6e1d1a,0x3a3036)}
def rodaT(est):   # só a roda (gira no jogo): eixo em z, centro na origem
    m=Mod(); c1,c2,c3=TIM[est]; n=10 if est in('roberts','morgan') else 8; C_=lambda a,q,z=0:(cos(a)*q,sin(a)*q,z); K=24
    for q,z,g,co in ((.62,0,.085,c1),(.7,.0,.04,c2),(.53,.0,.035,c2)): tubo(m,[C_(i/K*2*pi,q,z) for i in range(K+1)],g,co,6)
    for z in (-.075,.075): tubo(m,[C_(i/K*2*pi,.62,z) for i in range(K+1)],.03,c2,5)
    for i in range(n):
        a=i/n*2*pi; q=Mod(); L=[(0,.14,0),(0,.24,0),(0,.3,0),(0,.36,0),(0,.48,0),(0,.62,0),(0,.74,0),(0,.8,0),(0,.9,0),(0,1.02,0)]
        if est=='teach': tubo(q,L[:6],[.05,.05,.075,.05,.045,.05],c1,6); tubo(q,L[5:],[.05,.05,.045,.045,.06],c2,6); [q.ico(.065,(s*.045,1.04,0),c2,0) for s in (-1,1)]   # punho de osso
        elif est=='corvo': tubo(q,L[:7],[.05,.045,.06,.045,.04,.045,.05],c1,6); chapa(q,[(-.05,.72),(.05,.72),(.085,.86),(.03,1.08),(-.04,1.0),(-.07,.84)],-.02,.02,c1); viga(q,(0,.7,0),(.02,1.04,0),.03,.06,c2)   # pena
        elif est=='carrasco': tubo(q,L,[.055,.05,.07,.05,.045,.05,.055,.06,.05,.03],c1,6)
        else: tubo(q,L,[.05,.045,.075,.045,.04,.05,.04,.055,.062,.035],c1 if i or est!='read' else 0x8a2a24,6); q.ico(.05,(0,1.03,0),c2,0)
        junta(m,q,(0,0,0),0,0,a); m.ico(.045,C_(a,.62,.11),c2,0)
    m.cil(.17,.17,.26,(0,0,0),c1,10,(pi/2,0,0)); [m.cil(.2,.2,.05,(0,0,z),c2,10,(pi/2,0,0)) for z in (-.1,.1)]; q=Mod(); emblema(q,(0,0,0),.17,est,c2); junta(m,q,(0,0,.17)); q=Mod(); emblema(q,(0,0,0),.17,est,c2); junta(m,q,(0,0,-.17),pi)
    if est=='carrasco':   # tentáculo enrolado no aro, com ventosas
        P=[]; 
        for i in range(53): t=i/52; a=-.4+t*4.6; b=t*26; q=.62+cos(b)*.12; P.append((cos(a)*q,sin(a)*q,sin(b)*.13))
        tubo(m,P,[.075*(1-.8*(i/52)**2) for i in range(53)],c2,6); [m.ico(.032*(1-.6*i/52),tuple(V(P[i])*1.0+V((0,0,.06))),0xd9bf9a,0) for i in range(2,46,3)]
    if est=='bonny': [tubo(m,[C_(a+.06*k,.62+.1*cos(k*2.1),.1*sin(k*2.1)) for k in range(8)],.032,c3,5) for a in (.5,2.6)]; pt2(m,C_(.95,.6,.08),C_(1.1,.66,.08),C_(1.0,.2,.14),c3); pt2(m,C_(.95,.6,.08),C_(1.02,.25,.1),C_(.8,.28,.13),c3)   # lenço amarrado
    if est=='read': [tubo(m,[C_(a+.035*k,.62+.1*cos(k*1.57),.1*sin(k*1.57)) for k in range(11)],.026,0xb59a6a,5) for a in (.25,1.8,3.4,4.95)]   # empunhadura de corda
    if est=='teach': tubo(m,[C_(-2.4+.12*k,.64+.05*(k%2),.1) for k in range(14)],.03,FE,5)   # corrente
    return m
def timaoR(est,fe=1):   # roda com pé entalhado, tambor de corda e estrado. Base em y=0, quem pilota fica atrás (-z)
    m=Mod(); c1,c2,c3=TIM[est]; m.caixa((1.7,.08,1.25),(0,.04,-.25),MD,bis=.02); [m.caixa((1.62,.03,.1),(0,.09,-.78+.18*i),FAIXA[i%3],bis=0) for i in range(7)]
    for z in (.2,-.42):
        for s in (-1,1): tubo(m,[(s*.42,.06,z),(s*.34,.3,z),(s*.17,.55,z),(s*.19,.85,z),(s*.1,1.1,z)],[.095,.08,.085,.07,.09],c3 if c3!=c2 else c1,6); m.caixa((.24,.1,.24),(s*.44,.1,z),c1,bis=.02)
        m.caixa((.36,.2,.14),(0,1.18,z),c1,bis=.03); m.caixa((.5,.09,.11),(0,.55,z),c1,bis=.02); m.ico(.075,(0,1.33,z),c2,0); voluta(m,.0,.78,z+(.06 if z>0 else -.06),.12,c2,1,1,.035,1.3)
    viga(m,(0,.5,-.42),(0,.5,.2),.1,.12,c1); m.cil(.07,.07,.98,(0,1.18,.0),FE2,8,(pi/2,0,0)); m.cil(.17,.17,.44,(0,1.18,-.1),0x8a5c38,10,(pi/2,0,0)); [tubo(m,[(cos(a)*.19,1.18+sin(a)*.19,-.27+.075*i) for a in [k/10*2*pi for k in range(11)]],.028,0xb59a6a,5) for i in range(5)]; [tubo(m,[(s*.19,1.18,-.1),(s*.24,.6,-.1),(s*.26,.05,-.1)],.025,0xb59a6a,5) for s in (-1,1)]
    junta(m,rodaT(est),(0,1.18,.42)); return m
PTA={'teach':(0x3a3c42,0x5a5d64,0x6b4f3a,'serra'),'roberts':(0x8d6a2c,0xd9a441,0xf0c65a,'sol'),'morgan':(0x4b4f56,0x787d85,0xd9a441,'coroa'),'corvo':(0x232328,0x3c3c44,0x5a5d64,'bico'),'carrasco':(0x2c2b30,0x4a4950,0x7a2420,'tridente')}
def pontaR(est):   # ponta forjada: lâmina de gomos torcidos, colar de folhas, farpas e arabescos. Nasce em z=0 e aponta para +z
    m=Mod(); a1,a2,ou,tp=PTA[est]; N=16; tw={'serra':.0,'sol':1.1,'coroa':.7,'bico':.0,'tridente':.4}[tp]; desce=.34 if tp=='bico' else 0
    L=[(-.35,.46),(.0,.47),(.12,.4),(.3,.36),(.55,.42),(.8,.39),(1.1,.3),(1.45,.19),(1.8,.09),(2.05,.012)]; A=[]
    for z,r in L:
        t=max(0,z)/2.05; c0=V((0,-desce*t*t*1.4,z)); gomo=.0 if z<.2 else .3; A.append([c0+V((cos(i/N*2*pi+tw*t)*r*(1-gomo*(i%2)),sin(i/N*2*pi+tw*t)*r*(1-gomo*(i%2))*1.1,0)) for i in range(N)])
    for j,(P,Q) in enumerate(zip(A,A[1:])):
        for i in range(N): quad(m,P[i],P[(i+1)%N],Q[(i+1)%N],Q[i],(a1,a2)[i%2] if j>2 else a1,.07)
    for i in range(1,N-1): tri(m,A[0][0],A[0][i+1],A[0][i],a1,.03)
    aro_=lambda z,q,g,co:tubo(m,[(cos(i/N*2*pi)*q,sin(i/N*2*pi)*q*1.1,z) for i in range(N+1)],g,co,6); aro_(.0,.47,.075,ou); aro_(.17,.38,.055,ou); aro_(-.28,.47,.055,ou)
    for i in range(N//2):   # colar de folhas abertas para fora
        a=(i+.5)/(N/2)*2*pi; u=V((cos(a),sin(a)*1.1,0)); w=V((-sin(a),cos(a),0)); b,c_,d=u*.44+V((0,0,.06)),u*.62+V((0,0,.3)),u*.56+V((0,0,.52))
        for k in (1,-1): pt2(m,b,c_+w*.13*k,c_+u*.05,ou if k>0 else clar(ou,.8)); pt2(m,c_+w*.13*k,d,c_+u*.05,ou if k>0 else clar(ou,.8)); pt2(m,b-u*.06,b+w*.08*k,c_+w*.13*k,clar(ou,.7))
        m.ico(.05,tuple(u*.5+V((0,0,-.14))),clar(ou,1.15),0)
    lam=lambda a,P,co:(lambda u,w:[pt2(m,*t,co) for d in (-.035,.035) for t in [[u*p[0]+V((0,0,p[1]))+w*d for p in (P[0],P[i],P[i+1])] for i in range(1,len(P)-1)]]+[pt2(m,*[u*p[0]+V((0,0,p[1]))+w*d for p,d in t],clar(co,.8)) for p,q in zip(P,P[1:]+P[:1]) for t in (((p,-.035),(q,-.035),(q,.035)),((p,-.035),(q,.035),(p,.035)))])(V((cos(a),sin(a),0)),V((-sin(a),cos(a),0)))
    if tp=='serra':   # serra dos dois lados e em cima
        for a in (0,pi,pi/2):
            for i in range(4): z=.42+.33*i; r=.3-.06*i; lam(a,[(r*.6,z),(r+.3-.05*i,z-.12),(r*.55,z+.3)],a2)
        for s in (-1,1): tubo(m,[(s*(.5+.08*sin(k*pi)),.34-.1*k,-.2-.16*k) for k in range(6)],[.055 if k%2 else .035 for k in range(6)],FEC,5)
    if tp=='sol': [lam(a,[(.34,.1),(.95 if i%2==0 else .72,.16),(.34,.34)],ou if i%2==0 else 0xf0c65a) for i,a in enumerate([k/10*2*pi+.1 for k in range(10)])]
    if tp=='coroa':
        for i in range(8): a=i/8*2*pi; u=V((cos(a),sin(a)*1.05,0)); tubo(m,[tuple(u*.45+V((0,0,.1))),tuple(u*.66+V((0,0,.34))),tuple(u*.6+V((0,0,.62)))],[.06,.055,.02],ou,5); m.ico(.07,tuple(u*.61+V((0,0,.66))),0xa8322c if i%2 else ou,0)
        [lam(a,[(.2,.75),(.5,.62),(.12,1.25)],a2) for a in (0,pi)]
    if tp=='bico': [lam(a,[(.25,.3),(.62,.0),(.7,-.3),(.3,-.1)],a2) for a in (.5,pi-.5,0,pi)]; viga(m,(0,-.43,.2),(0,-.55,1.5),.07,.16,ou)
    if tp=='tridente':
        for s in (-1,1): tubo(m,[(s*.3,0,.1),(s*.72,0,.35),(s*.74,0,.95),(s*.62,0,1.5)],[.1,.1,.08,.012],a2,7); lam(0 if s>0 else pi,[(.72,.95),(1.02,.72),(.7,1.25)],a2); m.ico(.1,(s*.72,0,.35),ou,0)
        tubo(m,[(cos(t*1.25)*(.46-.012*t),sin(t*1.25)*(.46-.012*t),-.25+.09*t) for t in range(15)],[.085*(1-.055*t) for t in range(15)],ou,6)
    return m
def soltas(m,tol=.035):   # acha pedaço que não encosta em nada preso ao casco: devolve [(centro, tamanho, nº de faces)]
    from mathutils.bvhtree import BVHTree
    from mathutils import Vector
    id_={}; pai=[]; ach=lambda a:a if pai[a]==a else ach2(a)
    def ach2(a):
        while pai[a]!=a: pai[a]=pai[pai[a]]; a=pai[a]
        return a
    F=[]; X=[]
    for a,b,c,_ in m.t:
        t=[]
        for p in (a,b,c):
            k=(round(p[0],3),round(p[1],3),round(p[2],3)); i=id_.get(k)
            if i is None: i=id_[k]=len(pai); pai.append(i); X.append(Vector(p))
            t.append(i)
        F.append(t); r=ach2(t[0])
        for i in t[1:]: pai[ach2(i)]=r
    G={}
    for k,t in enumerate(F): G.setdefault(ach2(t[0]),[]).append(k)
    R_=list(G); cf={k:r for r,ks in G.items() for k in ks}; A=BVHTree.FromPolygons(X,F,epsilon=tol); liga={r:set() for r in R_}
    for i,j in A.overlap(A):
        a,b=cf[i],cf[j]
        if a!=b: liga[a].add(b); liga[b].add(a)
    ini=max(R_,key=lambda r:len(G[r])); vis={ini}|{r for r in R_ if any(X[i].y<-.6 for k in G[r][:400] for i in F[k])}
    def anda(pil):
        while pil:
            r=pil.pop()
            for q in liga[r]:
                if q not in vis: vis.add(q); pil.append(q)
    anda(list(vis))
    for _ in range(8):   # peça enfiada ou encostada sem cruzar: vale a distância até o que já está preso
        B=BVHTree.FromPolygons(X,[F[k] for r in vis for k in G[r]]); nov=[]
        for r in R_:
            if r in vis: continue
            I={i for k in G[r] for i in F[k]}
            if any(B.find_nearest(X[i],.05)[0] is not None for i in I): nov.append(r)
        if not nov: break
        vis|=set(nov); anda(nov)
    S_=[]
    for r in R_:
        if r in vis: continue
        P=[X[i] for k in G[r] for i in F[k]]; lo=[min(p[n] for p in P) for n in range(3)]; hi=[max(p[n] for p in P) for n in range(3)]; S_.append((tuple(round((a+b)/2,2) for a,b in zip(lo,hi)),tuple(round(b-a,2) for a,b in zip(lo,hi)),len(G[r])))
    return S_

ESTN=dict(qar=('teach',0x3a2a2a,0x8a8478,0x4a3a30,0x171417),fortuna=('roberts',0x7d1a1c,0xd9a441,0x9c2420,0xf1e6cf),satis=('morgan',0x27406a,0xd9a441,0x6b4a30,0xf4ecd8),william=('bonny',0x2f6a5a,0xe2b45c,0x8a5230,0xb5431f),mary=('read',0x33506f,0xd8c08a,0xc8a45a,0x8a2a24),corvo=('corvo',0x1e1b1d,0x5a5d64,0x2a2528,0x6e1d1a),carrasco=('carrasco',0x2a2326,0x7a2420,0x33292a,0x171417))   # quem é, moldura, enfeite, gávea, pano
def popaR(m,c,yj,z,w,n,e=.85,quebra=0): _,mo,ou,_,_=c['est']; junta(m,faixaJan(w/e,n,mo,ou,'',1.06,n,1,quebra),(0,yj-.56*e-.1,z),pi,0,0,e)
def portaC(m,c,y,z,vao,x=0):   # porta do tamanho do vão, com um lampião de cada lado quando cabe
    est,mo,ou,_,_=c['est']; e=min(1,vao/2.42); junta(m,portaR(2.0,c['porta'] if c['porta']!=mo else clar(mo,1.4),mo,ou,est),(x,y,z),0,0,0,e)
    for s in (-1,1): X=x+s*1.12*e; viga(m,(X,y+1.72*e,z-.05),(X,y+1.72*e,z+.34),.06,.06,FE); lanterna(m,(X,y+1.5*e,z+.3),.75*e)
def arab(m,c,s,z,y,r,cor,gi=1,g=.06,v=1.3,a0=0,cauda=1.2):   # arabesco pregado no costado, com cauda: segue a curva do casco
    n=16; P=[noC(c,s,z-gi*cauda*(1-t/4),y-.16*sin(t/4*pi),.03)[0] for t in range(4)] if cauda else []; r1=lambda t:r*(1-.85*t/n); b=pi/2 if not a0 else a0
    for t in range(n+1): a=b-gi*t/n*v*2*pi; P.append(noC(c,s,z+cos(a)*r1(t),y-r+sin(a)*r1(t),.03)[0])
    N=len(P); tubo(m,P,[g*(.55+.45*min(1,i/4))*(1-.4*i/N) for i in range(N)],cor,5); m.ico(g*1.5,tuple(P[-1]),clar(cor,1.15),0)

def ancoraR(mad=0x6b4a30):   # âncora de almirantado: argola em y=0, desce até -2.7. Braços no plano xy
    m=Mod(); F,F2=0x33363c,0x4a4e56
    tubo(m,[(cos(a)*.24,-.2+sin(a)*.24,0) for a in [i/10*2*pi for i in range(11)]],.05,F2,6)
    for a in range(0,10,2): a=a/10*2*pi; m.ico(.075,(cos(a)*.24,-.2+sin(a)*.24,0),0x9a8258,0)   # corda enrolada na argola
    tubo(m,[(0,-.3,0),(0,-.55,0),(0,-1.3,0),(0,-2.25,0),(0,-2.55,0)],[.12,.1,.09,.13,.17],F,6)
    L=[(x,-.72+.03*(1-abs(x)),0) for x in (-1,-.55,-.16,.16,.55,1)]; tubo(m,L,[.06,.11,.15,.15,.11,.06],mad,6); [m.caixa((.07,.27 if abs(x)<.5 else .2,.27 if abs(x)<.5 else .2),(x,-.71,0),F2,bis=0) for x in (-.68,-.3,.3,.68)]
    for s in (-1,1):   # braços curvos, afinando, com pata em escudo
        P=[(s*x,y,0) for x,y in ((0,-2.52),(.32,-2.46),(.62,-2.27),(.86,-1.98),(1.0,-1.62))]; tubo(m,P,[.17,.14,.11,.085,.03],F,6); d=V((s*-.9,.42,0)).normalized(); u=V((s*.36,.93,0)).normalized(); c0=V((s*.86,-1.95,0))+d*.07
        Q=[c0+u*a+V((0,0,b)) for a,b in ((-.28,0),(-.08,.24),(.16,.2),(.36,0),(.16,-.2),(-.08,-.24))]
        for i in range(1,5):
            for g,co in ((d*.05,F2),(d*-.05,F)):
                t=[Q[0]+g,Q[i]+g,Q[i+1]+g]; t=t if (t[1]-t[0]).cross(t[2]-t[0]).dot(g)>0 else t[::-1]; tri(m,*t,co,.05)
        for i in range(6):
            a,b=Q[i],Q[(i+1)%6]; g=d*.05; q=[a-g,b-g,b+g,a+g]; o=(a+b)/2-sum(Q,V((0,0,0)))/6; q=q if (q[1]-q[0]).cross(q[3]-q[0]).dot(o)>0 else q[::-1]; quad(m,*q,F2,.04)
    m.ico(.13,(0,-2.62,0),F2,0); return m
def raioX(m):   # devolve f(s,z,y): até onde vai o costado de verdade naquele ponto
    from mathutils.bvhtree import BVHTree
    B=BVHTree.FromPolygons([V(q) for t in m.t for q in t[:3]],[(3*i,3*i+1,3*i+2) for i in range(len(m.t))])
    def f(s,z,y): h=B.ray_cast(V((s*9,y,z)),V((-s,0,0)))[0]; return abs(h.x) if h is not None else 0
    return f
