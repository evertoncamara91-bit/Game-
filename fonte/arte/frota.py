# Frota: mastros separados, caravela, nau, exploração e combate. Desenho próprio.
# Roda depois de porto.py (que grava arte.json) ou sozinho: só troca as peças da frota no arte.json e escreve fonte/cascos.js.
import os,re;RA=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
_p=open(RA+'fonte/arte/porto.py').read();_i=_p.index('# ---------- exporta com sombra assada')
__file__=RA+'fonte/arte/porto.py';exec(_p[:_i]);_exp=_p[_i:_p.index("if __name__=='__main__'")]
FICA={k:M[k] for k in ('navio','barco1')};ANC=M['ancora'];M.clear();M.update(FICA);R=random.Random(77)
PIR=('corvo','carrasco')
CB,VG,MD,FR=0x4a3a2c,0xb98147,0xa9713d,0x3f3b40
# ---------- mastro: pivô no ponto onde ele quebra (yb). mastreação em volta dele
def mastro(m,h,r,yb,vergas,lados,esteio=(),cesto=None,cor=MD):
    Y=lambda y:y-yb
    m.cil(r*.97,r*.8,h*.62-yb,(0,(h*.62-yb)/2,0),cor,8); m.cil(r*.72,r*.4,h*.42,(0,Y(h*.79),0),VG,8); [m.cil(r*1.12,r*1.12,.14,(0,Y(y),0),FR,8) for y in (yb+.35,yb+1.9,h*.6)]
    if cesto: m.cil(.62,.95,.8,(0,Y(cesto-.4),0),MD,8); m.cil(1.0,1.0,.12,(0,Y(cesto),0),VG,8); m.cil(.8,.8,.05,(0,Y(cesto+.02),0),0x6b3a22,8)
    for y,l in vergas: viga(m,(-l/2,Y(y),.3),(l/2,Y(y),.3),.2,.2,VG); [viga(m,(s*l*.48,Y(y),.3),(0,Y(y+1.3),0),.035,.035,CB) for s in (-1,1)]
    for s in (-1,1):   # enxárcias: pés em lados = [(x,y,z)] do bordo direito
        if not lados: continue
        b=[(s*x,Y(y),z) for x,y,z in lados]; t=(s*.25,Y((vergas[0][0] if vergas else h*.8)+.3),0); [viga(m,q,t,.045,.045,CB) for q in b]
        if len(b)>2:
            for k in range(1,9): f=k/9.5; a_,c_=[tuple(q[i]+(t[i]-q[i])*f for i in range(3)) for q in (b[0],b[-1])]; viga(m,a_,c_,.035,.035,0xc9a86c)
    for (y0,q) in esteio: viga(m,(0,Y(y0),0),(q[0],Y(q[1]),q[2]),.04,.04,CB)
def nome(k,f): m=Mod(); f(m); M[k]=m
LD=lambda z,B,S:[(B(z+d)+.06,S(z+d)+.05,d-.5) for d in (-1.0,0,1.0)]
nome('mt_medio0',lambda m:mastro(m,17.2,.3,2.9,[(10.3,8.6),(15.6,6.0)],LD(-1.6,B_,SH),[(16.6,(2.1,4.3,-9.0)),(16.6,(-2.1,4.3,-9.0))],11.45))
nome('mt_medio1',lambda m:mastro(m,14.4,.26,2.9,[(9.1,7.2),(13.4,5.0)],LD(5.2,B_,SH),[(14.0,(0,5.3,11.9))]))
def _mb(m):
    m.cil(.135,.1,4.4,(0,2.2,0),MD,8); [m.cil(.16,.16,.09,(0,y,0),FR,8) for y in (.25,1.95)]; m.cil(.16,.13,.3,(0,4.35,0),0x2f6f86,8); m.ico(.12,(0,4.61,0),0xe9b93f,0)
    for s in (-1,1): [viga(m,(s*(BV(z)-.02),SV(z)-1.25,z-.9),(s*.08,3.85,0),.03,.03,CB) for z in (.1,1.5)]
    viga(m,(0,4.15,.05),(0,.7,3.25),.03,.03,CB)
nome('mt_barco0',_mb)
# ---------- casco paramétrico
FAIXA=(0xc08d56,0xb27f49,0xcc9a62)
def navioP(m,c):
    B=lambda z:ip(z,c['B']); K=lambda z:ip(z,c['K']); y0,cf,cb=c['sh']; S=lambda z:y0+(cf if z>0 else cb)*z*z
    HH=lambda z,s:(B(z)*ip(s,FS),K(z)+(S(z)-K(z))*s,z); lx=lambda z,y:B(z)*ip(max(0,min(1,(y-K(z))/(S(z)-K(z)))),FS)
    y1,zq,yq,zf,yf=c['y1'],c['zq'],c['yq'],c['zf'],c['yf']; za,zb=c['K'][0][0],c['K'][-1][0]; H1,H2,TR=c['cast'],c['cast2'],c['trim']
    fc=yf-y1>.5; TOP=lambda z,l:(yq+.85+.012*(z-zq)**2 if l=='q' else max(S(z),yf+.8) if l=='f' and fc else S(z)); FU=.955
    n=int((zb-za)/1.25); Z=sorted(set([round(za+(zb-za)*i/n,2) for i in range(n+1)]+[zq,zf]+[p[0] for p in c['K'][-3:]])); Z=[z for i,z in enumerate(Z) if i==0 or z-Z[i-1]>.22 or z in (zq,zf,zb)]
    lad=lambda a,b:'q' if b<=zq else 'f' if a>=zf else 'm'; DK=dict(q=yq,m=y1,f=yf); c.update(Z=Z,S=S,lx=lx,TOP=TOP,lad=lad)
    for a,b in zip(Z,Z[1:]):
        L=lad(a,b); yd=DK[L]
        for (s0,_),(s1,_),co in zip(FS,FS[1:],c['cores']):
            p=[HH(a,s0),HH(b,s0),HH(b,s1),HH(a,s1)]; quad(m,*[(-x,y,z) for x,y,z in p],co,.06); quad(m,*p[::-1],co,.06)
        for s in (-1,1):
            for f,g,co in ((.72,.2,MD),(1.0,.16,TR)): xa,ya,_=HH(a,f); xb,yb,_=HH(b,f); viga(m,(s*(xa+.03),ya,a),(s*(xb+.03),yb,b),.26 if f==1 else .18,g,co)
            ta,tb=TOP(a,L),TOP(b,L); alto=ta-S(a)>.12 or tb-S(b)>.12
            if alto:   # castelo: costado acima da borda
                q=[(s*B(a)*.94,S(a),a),(s*B(b)*.94,S(b),b),(s*B(b)*.94*FU,tb,b),(s*B(a)*.94*FU,ta,a)]; md=lambda i,j,f=.5:tuple(q[i][k]+(q[j][k]-q[i][k])*f for k in range(3)); u,v=md(0,3),md(1,2)
                for w,co in (([q[0],q[1],v,u],H1),([u,v,q[2],q[3]],H2)): quad(m,*(w if s<0 else w[::-1]),co)
                viga(m,(q[3][0],q[3][1]+.04,a),(q[2][0],q[2][1]+.04,b),.28,.15,TR)
            I=lambda z,y,t:(s*((lx(z,y) if y<=S(z) else B(z)*.94*(1-(1-FU)*min(1,(y-S(z))/max(.2,t-S(z)))))-.14),y,z)
            w=[I(a,yd,ta),I(b,yd,tb),I(b,tb,tb),I(a,ta,ta)]; quad(m,*(w[::-1] if s<0 else w),MD,.08)
    # quilha, roda de proa, leme e popa
    P=[(0,K(z)-.12,z) for z in [za+.2]+[z for z in Z if za+1<z<zb]+[zb]]; [viga(m,a,b,.3,.34,0x5e3524) for a,b in zip(P,P[1:])]; viga(m,(0,K(zb)-.2,zb),(0,TOP(zb,'f')+.75,zb+.4),.34,.42,MD); viga(m,(0,K(za)-.05,za-.35),(0,S(za)-.5,za-.25),.16,.8,0x5e3524,cima=(0,0,1))
    ty=TOP(za,'q'); w=B(za); C=[(w*ip(s,FS),K(za)+(S(za)-K(za))*s,za) for s,_ in FS]+[(w*.94*FU,ty,za)]; C=[(-x,y,z) for x,y,z in C]+C[::-1]
    for i in range(1,len(C)-1): tri(m,C[0],C[i+1],C[i],MD,.03); tri(m,C[0],C[i],C[i+1],H1,.03)
    yj=(max(y1,S(za)-1.2)+yq)/2+.25; nj=c['jan']; wj=w*1.72; [m.caixa((wj+.5,.18,.46),(0,yj+d,za-.2),TR) for d in (-.86,.8)]; [m.caixa((.17,1.5,.36),(-wj/2+wj*i/nj,yj,za-.14),TR) for i in range(nj+1)]
    for i in range(nj): x=-wj/2+wj*(i+.5)/nj; e=wj/nj; m.caixa((e*.72,1.2,.12),(x,yj,za-.06),0xffd98a,bis=0,var=0); m.caixa((.06,1.2,.16),(x,yj,za-.1),MA2,bis=0); m.caixa((e*.72,.06,.16),(x,yj+.1,za-.1),MA2,bis=0)
    m.caixa((w*1.86,.2,.28),(0,ty+.04,za),TR); [m.ico(.2,(s*w*.92,ty+.28,za),0xe9b93f,0) for s in (-1,1)]
    for x in ((0,) if c['lamp']<2 else (-w*.55,w*.55)): viga(m,(x,ty,za-.1),(x,ty+.75,za-.35),.12,.12,0x2a2326); lanterna(m,(x,ty+1.05,za-.35),1.9)
    # conveses
    def piso(z0,z1,y):
        n=int((z1-z0)/1.4)+1; Q=[z0+(z1-z0)*i/n for i in range(n+1)]; g=lambda x,w:max(-w,min(w,x)); lg=lambda z:(lx(z,y) if y<=S(z) else B(z)*.92)-.1; W=int(max(lg(z) for z in Q)/.46)+1
        for i in range(-W,W):
            for a,b in zip(Q,Q[1:]):
                wa,wb=lg(a),lg(b); x0,x1=i*.46,(i+1)*.46
                if wa<=0 or wb<=0 or (g(x0,wa)==g(x1,wa) and g(x0,wb)==g(x1,wb)): continue
                quad(m,(g(x0,wa),y,a),(g(x0,wb),y,b),(g(x1,wb),y,b),(g(x1,wa),y,a),FAIXA[i%3],.05)
    piso(zq,zf,y1); piso(za+.05,zq,yq); piso(zf,zb-.35,yf)
    # anteparas, porta e escadas
    wq=min(lx(zq,y1),B(zq)*.94)*2-.2; m.tabuas(wq,yq-y1,(0,(y1+yq)/2,zq-.02),MD,12,.1); m.caixa((wq+.2,.2,.3),(0,yq+.02,zq+.05),TR)
    if yq-y1>1.4: p=Mod(); p.tabuas(1.0,1.4,(0,.7,.02),c['porta'],4,.1); [p.caixa((.14,1.5,.2),(s*.56,.75,.03),MA2) for s in (-1,1)]; p.caixa((1.3,.16,.2),(0,1.5,.03),MA2); p.ico(.06,(.32,.7,.12),0xe9b93f,0); junta(m,p,(0,y1,zq+.05))
    sx,run=c['sx'],(yq-y1)*1.05; c['run']=run
    for s in (-1,1):
        n=max(4,int((yq-y1)/.28)); [m.caixa((1.05,.1,.34),(s*sx,y1+(yq-y1)*(i+.5)/n+.1,zq+run-run*(i+.5)/n),0xcc9a62,bis=.02) for i in range(n)]
        for x in (sx-.55,sx+.55): viga(m,(s*x,y1+.05,zq+run+.1),(s*x,yq+.08,zq+.05),.1,.26,MA3)
        viga(m,(s*(sx-.55),y1+.9,zq+run),(s*(sx-.55),yq+.85,zq+.1),.09,.1,MA)
    viga(m,(-(sx-.55),yq+.85,zq+.1),(sx-.55,yq+.85,zq+.1),.14,.12,TR); k=int((sx-.55)*2/.5); [m.caixa((.09,.8,.09),(-(sx-.55)+(sx-.55)*2*i/k,yq+.43,zq+.1),MA3,bis=.01) for i in range(k+1)]
    if yf-y1>.3:
        wf=lx(zf,y1)*2-.2; m.tabuas(wf,yf-y1,(0,(y1+yf)/2,zf),MD,10,.1); r2=(yf-y1)*1.1; c['run2']=r2; n=max(2,int((yf-y1)/.3)); [m.caixa((1.5,.1,.36),(0,y1+(yf-y1)*(i+.5)/n+.08,zf-r2+r2*(i+.5)/n),0xcc9a62,bis=.02) for i in range(n)]; [viga(m,(s*.78,y1+.05,zf-r2),(s*.78,yf+.06,zf),.1,.24,MA3) for s in (-1,1)]
        if fc: [viga(m,(s*.78,yf+.8,zf),(s*(wf/2-.1),yf+.8,zf),.12,.11,TR) for s in (-1,1)]; [m.caixa((.09,.8,.09),(s*x,yf+.4,zf),MA3,bis=.01) for s in (-1,1) for x in (.78,wf/4+.35,wf/2-.12)]
    # gurupés, pés dos mastros
    gx=c['gur']; viga(m,(0,TOP(zb-2.2,'f')+.25,zb-2.4),(0,gx[0],gx[1]),.28,.28,MD)
    for i,(z,h,r,*_) in enumerate(c['mt']): yb=c['yb'][i]; d=yq if z<zq else yf if z>zf else y1; m.cil(r,r*.97,yb-d+.6,(0,(yb+d-.6)/2+.02,z),MD,8); m.cil(r*1.35,r*1.35,.36,(0,d+.18,z),0x6b3a22,8)
    # portinholas dos canhões
    for s in (-1,1):
        for z in c['can']: y=y1+.5; x=lx(z,y); m.caixa((.14,.66,.78),(s*(x+.02),y,z),TR,bis=.02); m.caixa((.2,.44,.54),(s*(x+.02),y,z),0x201a1c,bis=0); m.caixa((.06,.46,.7),(s*(x+.24),y+.38,z),c['porta'],(0,0,s*1.15),.02)
    for s in (-1,1): junta(m,ANC,(s*(B(zb-2.2)+.45),S(zb-2.2)-1.9,zb-2.2),s*.75,0,0,.72)
def escotilha(m,y,z,w=2.2,l=1.9): m.caixa((w,.24,l),(0,y+.1,z),MA2); [viga(m,(-w/2+.2+i*(w-.4)/5,y+.25,z-l/2+.12),(-w/2+.2+i*(w-.4)/5,y+.25,z+l/2-.12),.12,.08,VG) for i in range(6)]; [viga(m,(-w/2+.1,y+.27,z-l/2+.25+i*(l-.5)/4),(w/2-.1,y+.27,z-l/2+.25+i*(l-.5)/4),.12,.08,MD) for i in range(5)]
CSC={
 'caravela':dict(B=[(-7.8,1.6),(-6,2.0),(-3,2.35),(1,2.4),(4,2.0),(6,1.3),(7.4,.65),(8.3,.07)],K=[(-7.8,-.55),(-5,-1.1),(4,-1.15),(6.2,-.8),(7.5,0),(8.3,1.25)],sh=(1.75,.0125,.007),y1=1.0,zq=-3.7,yq=2.5,zf=5.4,yf=1.35,sx=1.35,
   cores=[0x3b2a24,0x3b2a24,0x3b2a24,0xd8a24a,0xe2b45c,0xd8a24a,0x2f5a4a],cast=0x2f5a4a,cast2=0x3a6b58,trim=0xe8d3a4,porta=0x2f5a4a,jan=3,lamp=1,gur=(4.3,11.4),mt=[(.9,11.6,.24),(-6.7,8.8,.19)],yb=[2.4,3.7],can=[-1.2,2.7]),
 'nau':dict(B=[(-13,2.6),(-10,3.3),(-6,4.0),(-1,4.3),(4,4.2),(7.5,3.6),(10,2.6),(12,1.35),(13.4,.09)],K=[(-13,-1.3),(-9.5,-1.9),(6,-1.9),(9.5,-1.6),(11.8,-.6),(12.8,.6),(13.4,2.0)],sh=(2.95,.0075,.0075),y1=1.75,zq=-5.2,yq=4.1,zf=8.3,yf=3.35,sx=2.75,
   cores=[0x54352a,0x54352a,0x7a4a30,0x7a4a30,0x8a5636,0x8a3428,0x6b2a22],cast=0x8a3428,cast2=0xa4483a,trim=0xe9b93f,porta=0x2f4a5a,jan=5,lamp=2,gur=(7.6,19.6),mt=[(-.6,20.5,.38),(9.4,17.0,.32),(-8.6,14.2,.26)],yb=[3.4,4.9,5.6],can=[-.9,1.4,3.7,6.0]),
 'explora':dict(B=[(-11.4,2.3),(-9,2.8),(-5,3.2),(0,3.35),(4,3.2),(7,2.6),(9.2,1.75),(11,.8),(12.1,.08)],K=[(-11.4,-1.0),(-8.5,-1.65),(5,-1.65),(8.6,-1.35),(10.6,-.5),(11.5,.5),(12.1,1.7)],sh=(2.4,.0082,.0055),y1=1.45,zq=-4.8,yq=3.4,zf=7.4,yf=2.05,sx=2.15,
   cores=[0x3f7f8a,0x3f7f8a,0x4b8f9a,0xf1ead8,0xf1ead8,0xf1ead8,0x35566b],cast=0x35566b,cast2=0x43697f,trim=0xd9a441,porta=0xc4503a,jan=4,lamp=1,gur=(6.0,17.6),mt=[(-.8,18.4,.31),(6.2,15.6,.27),(-7.6,12.6,.22)],yb=[3.0,3.0,4.8],can=[-1.2,2.6]),
 'combate':dict(B=[(-12.6,2.35),(-10,2.9),(-5,3.45),(1,3.6),(6,3.35),(9.4,2.35),(11.6,1.2),(13.3,.08)],K=[(-12.6,-1.2),(-9.5,-1.75),(6,-1.75),(9.6,-1.4),(11.8,-.4),(12.7,.6),(13.3,1.7)],sh=(2.3,.0062,.0048),y1=1.4,zq=-6.6,yq=3.0,zf=9.2,yf=1.95,sx=2.3,
   cores=[0x6e2a22,0x6e2a22,0x24222a,0x24222a,0xd9a441,0x24222a,0x1c1a20],cast=0x24222a,cast2=0x312d38,trim=0xb8452f,porta=0xb8452f,jan=4,lamp=2,gur=(5.6,19.4),mt=[(-.9,19.4,.34),(6.9,17.0,.3),(-8.6,13.4,.24)],yb=[3.0,3.0,4.4],can=[-3.0,-1.4,.4,2.2,4.0,5.8,7.6])}
# ---------- os dois piratas: Corvo (exploração: comprido, raso, convés quase corrido) e Carrasco (combate). Pretos por inteiro
CSC['corvo']=dict(B=[(-11.2,2.1),(-9,2.6),(-5,3.0),(0,3.15),(4,3.0),(7,2.4),(9.4,1.55),(11.4,.65),(12.6,.07)],K=[(-11.2,-.85),(-8.5,-1.4),(5,-1.4),(8.6,-1.1),(10.8,-.3),(11.9,.6),(12.6,1.7)],sh=(2.2,.0085,.006),y1=1.3,zq=-5.6,yq=2.75,zf=7.8,yf=1.75,sx=1.95,
   cores=[0x151416,0x151416,0x1b1a1c,0x131214,0x1b1a1c,0x151416,0x121113],cast=0x151416,cast2=0x1b1a1c,trim=0x1b1a1c,porta=0x5a4a3a,jan=4,lamp=1,gur=(5.8,18.6),mt=[(-.6,18.2,.3),(6.6,15.4,.26),(-6.7,12.4,.21)],yb=[2.9,2.9,4.2],can=[-1.9,1.9,4.2])
CSC['carrasco']=dict(B=[(-13.2,2.5),(-10.5,3.1),(-5,3.7),(1,3.85),(6,3.6),(9.8,2.5),(12,1.3),(13.8,.08)],K=[(-13.2,-1.3),(-10,-1.85),(6.2,-1.85),(10,-1.5),(12.2,-.5),(13.2,.6),(13.8,1.8)],sh=(2.5,.0066,.0055),y1=1.5,zq=-7.0,yq=3.3,zf=9.4,yf=2.25,sx=2.45,
   cores=[0x151416,0x151416,0x1b1a1c,0x131214,0x1b1a1c,0x151416,0x121113],cast=0x151416,cast2=0x1b1a1c,trim=0x1b1a1c,porta=0x6e1d1a,jan=5,lamp=2,gur=(6.4,20.4),mt=[(-.9,20.2,.36),(7.0,17.8,.31),(-9.0,14.0,.25)],yb=[3.1,3.1,4.7],can=[-3.2,-1.4,.4,2.2,4.0,5.8,7.6])
OSSO,NEG=0xd9d0ba,(0x121113,0x171618,0x1b1a1c)
def preto(m,ys=(),de=0):   # tudo vira carvão; piso fica cinza-madeira para se enxergar quem anda nele; janela acesa, osso e tampa das portinholas ficam
    porta=[hexc(0x6e1d1a),hexc(0x5a4a3a)]; P=hexc(0x6a5f54)
    for i in range(de,len(m.t)):
        a,b,c,k=m.t[i]; k3=k[:3]; mx,mn=max(k3),min(k3); lum=k3[0]*.3+k3[1]*.59+k3[2]*.11; n=(V(b)-V(a)).cross(V(c)-V(a)); up=n.y/(n.length or 1)
        if k3[0]>.92 and k3[1]>.74 and k3[2]>.4 and k3[2]<.75: q=hexc(0xffb545)
        elif any(max(abs(k3[j]-p[j]) for j in range(3))<.05 for p in porta) and mx-mn>.1 and lum<.33: q=k3
        elif up>.8 and lum>.42 and mx-mn>.2 and any(abs((a[1]+b[1]+c[1])/3-y)<.06 for y in ys): v=.86+.28*lum; q=tuple(x*v for x in P)
        elif up>.8 and lum>.5 and mx-mn>.2 and ys: q=hexc(0x4c443d)
        else: h=hexc(NEG[2] if lum>.45 else NEG[1] if lum>.25 else NEG[0]); q=h
        m.t[i]=(a,b,c,(*q,*k[3:]) if len(k)>3 else q)
def espinhos(m,k,n,passo=1.0):   # ferros na borda, para ninguém abordar
    c=CSC[k]; B=lambda z:ip(z,c['B'])
    for i in range(n): z=c['zq']+.8+i*passo; [m.cil(.05,0,.55,(s*(B(z)+.3),c['S'](z)+.06,z),0x3a393c,4,(0,0,-s*(pi/2-.35)),0) for s in (-1,1)]
def curva(m,pts,r0,r1,cor):
    n=len(pts)-1
    for i in range(n): a,b=r0+(r1-r0)*i/n,r0+(r1-r0)*(i+1)/n; viga(m,pts[i],pts[i+1],a*2,a*2,cor)
def polvoP(m,c):   # pedido do dono (01/01/2027): polvo raivoso na proa, com os tentáculos para trás abraçando o casco
    CO,ES,CL,VE,PR,AM=0x5c1a1a,0x3a1012,0x7d2a24,0xd9bf9a,0x0e0c0e,0xf2b92e; p=Mod(); LX=c['lx']; SS=c['S']; cr=lambda P,t:(lambda i,f:tuple(.5*((2*P[i][j])+(-P[max(0,i-1)][j]+P[i+1][j])*f+(2*P[max(0,i-1)][j]-5*P[i][j]+4*P[i+1][j]-P[min(len(P)-1,i+2)][j])*f*f+(-P[max(0,i-1)][j]+3*P[i][j]-3*P[i+1][j]+P[min(len(P)-1,i+2)][j])*f**3) for j in range(3)))(min(len(P)-2,int(t*(len(P)-1))),t*(len(P)-1)-min(len(P)-2,int(t*(len(P)-1))))
    zb=13.8; y0=c['TOP'](zb-2.2,'f')+.25; PY=lambda z:y0+(c['gur'][0]-y0)*(z-zb+2.4)/(c['gur'][1]-zb+2.4)
    def tri(a,b,d,k): p.t.append((a,b,d,hexc(k)))
    def tent(s,P,r0,N=22,M=7):   # P em (fora do casco ou None+x, y, z); ventosas do lado de fora, embaixo
        W=[]
        for o,y,z in P: W.append((s*o[0] if isinstance(o,tuple) else s*(LX(z,min(y,SS(z)))+o),y,z))
        C=[V(cr(W,i/N)) for i in range(N+1)]; R=[max(.035,r0*(1-(i/N)**1.25*.93)) for i in range(N+1)]; A=[]
        for i,q in enumerate(C):
            d=(C[min(N,i+1)]-C[max(0,i-1)]).normalized(); o=V((s,0,0)); o=(o-d*o.dot(d)); o=o.normalized() if o.length>.15 else V((0,0,1)).cross(d).normalized(); u=d.cross(o)*-s; A.append(([q+(o*cos(k*2*pi/M)+u*sin(k*2*pi/M))*R[i] for k in range(M)],o,u,d))
        for i in range(N):
            for k in range(M):
                a,b,e,f=A[i][0][k],A[i][0][(k+1)%M],A[i+1][0][(k+1)%M],A[i+1][0][k]; h=CL if k in (4,5) else ES if (i*3+k)%7==0 else CO; n=(b-a).cross(f-a); g=n.dot((a+b+e+f)/4-C[i])>0
                for t in (((a,b,e),(a,e,f)) if g else ((a,e,b),(a,f,e))): tri(*t,h)
        for i in range(2,N):   # ventosas
            q,(_,o,u,d),r=C[i],A[i],R[i]
            for w in ((-.62,.0),) if r<.16 else ((-.95,.0),(-.25,.5)):
                v=(o*cos(w[0])+u*sin(w[0])); c0=q+(C[min(N,i+1)]-q)*w[1]+v*r*.93; a1=d; b1=d.cross(v); z=r*.34; L=[c0+(a1*cos(k*2*pi/6)+b1*sin(k*2*pi/6))*z+v*.02 for k in range(6)]; J=[c0+(a1*cos(k*2*pi/6)+b1*sin(k*2*pi/6))*z*.55+v*.055 for k in range(6)]
                for k in range(6):
                    k2=(k+1)%6; g=(L[k2]-L[k]).cross(J[k]-L[k]).dot(v)+(L[k2]-L[k]).cross(J[k]-L[k]).dot(L[k]-c0)>0
                    for t in (((L[k],L[k2],J[k2]),(L[k],J[k2],J[k])) if g else ((L[k],J[k2],L[k2]),(L[k],J[k],J[k2]))): tri(*t,VE)
                    t=(J[k],J[k2],c0+v*.03); tri(*(t if (t[1]-t[0]).cross(t[2]-t[0]).dot(v)>0 else (t[0],t[2],t[1])),0xa8745a)
    # ponta enrolada: espiral encostada no costado; gi = sentido, v = voltas
    def esp(z,y,r,gi=1,v=1.5,o=.13,a0=0): return [(o,y+sin(a0+gi*t*v*2*pi)*r*(1-t*.82),z-cos(a0+gi*t*v*2*pi)*r*(1-t*.82)) for t in [k/(v*6) for k in range(int(v*6)+1)]]
    for s in (1,-1):
        g=.0 if s>0 else .5
        # curtos, só na proa: um agarra a borda, dois enrolam no costado
        tent(s,[((.3,),3.0,14.1),((1.2,),3.45,13.7),(.32,3.2,12.5),(.24,3.3,11.5-g),(.2,SS(10.7)+.02,10.7-g),(-.05,SS(10.2)+.32,10.1-g),(-.38,SS(9.7)+.1,9.7-g),(-.45,SS(9.5)-.4,9.7-g)],.36,24)
        tent(s,[((.35,),2.6,14.2),((1.4,),2.4,13.8),(.36,2.2,12.4),(.28,1.5,11.3),(.22,1.75,10.2-g)]+esp(9.0-g,1.4,.66,1,1.45,.16,pi*.5),.42,34)
        tent(s,[((.3,),2.2,14.2),((1.1,),1.45,13.8),(.42,.85,12.3),(.3,.25,11.0+g),(.22,.5,10.0+g)]+esp(8.9+g,.15,.5,-1,1.35,.16,-pi*.5),.38,32)
    # um enrola no pau da proa, o outro enrola no ar, pronto para pegar
    tent(1,[((.3,),3.1,14.9),((.95,),3.7,15.0)]+[((.0+cos(a)*(.36-.012*a),),PY(z)+sin(a)*(.36-.012*a),z) for a,z in [(-.6+k*.8,15.0+k*.24) for k in range(19)]],.3,46)
    tent(-1,[((.25,),2.0,14.5),((.8,),1.2,15.0),((1.15,),.95,15.9),((1.2,),1.5,16.7),((1.1,),2.3,16.8),((1.0,),2.65,16.2),((.95,),2.3,15.75),((.95,),1.95,15.95),((.95,),2.0,16.25)],.3,30)
    # cabeça: manto gordo jogado para trás, testa franzida, olhos de raiva e bico aberto
    p.loft([((0,1.95,14.35),.45,.42,pi/2),((0,2.3,14.4),.8,.72,pi/2),((0,2.75,14.45),.98,.9,pi/2),((0,3.15,14.4),1.0,.95,pi/2-.1),((0,3.55,14.25),1.06,1.0,pi/2-.22),((0,3.95,14.0),.98,.92,pi/2-.45),((0,4.25,13.7),.72,.68,pi/2-.7),((0,4.4,13.4),.34,.34,pi/2-.9)],CO,12,var=.1)
    for x,y,z,rr in ((.5,3.95,14.75,.14),(-.35,4.1,14.7,.12),(.08,3.72,15.2,.11),(-.68,3.7,14.85,.15),(.82,3.55,14.75,.12),(0,4.3,14.2,.12),(-.15,3.95,14.95,.08)): p.ico(rr,(x,y,z),CL,0,(1,.7,1))
    for s in (1,-1):
        p.ico(.37,(s*.55,2.98,15.02),ES,1,(1,.95,.85)); p.ico(.31,(s*.55,2.93,15.24),AM,1,(1,.95,.7)); p.caixa((.36,.09,.07),(s*.56,2.92,15.465),PR,(0,s*.2,s*.3),.01)
        viga(p,(s*.08,3.1,15.48),(s*.98,3.56,15.1),.17,.24,ES); viga(p,(s*.12,2.72,15.38),(s*.62,2.66,15.38),.12,.12,ES)   # sobrancelha caída para o meio, bolsa do olho
    p.ico(.34,(0,2.3,15.0),PR,1,(1.1,1,.7)); p.cil(.27,.02,.62,(0,2.42,15.28),0x2c2628,6,(1.95,0,0)); p.cil(.2,.02,.46,(0,2.12,15.16),0x3a3234,6,(1.15,0,0))   # boca escura e bico
    for k in range(9): a=2*pi*k/9; p.ico(.1,(sin(a)*.44,2.28+cos(a)*.4,14.98),CL,0)
    junta(m,p)
def corvoP(m,x,y,z,e):   # ave de asas para trás na roda de proa
    p=Mod(); p.loft([((0,-.75,-.75),.1,.1,.2),((0,-.35,-.2),.34,.4,.2),((0,.1,.25),.3,.32,.2),((0,.42,.55),.22,.22,.2),((0,.5,.85),.12,.12,.2)],0x1b1a1c,7); p.loft([((0,.48,.82),.11,.1,.2),((0,.38,1.2),.06,.06,.2),((0,.22,1.38),.01,.01,.2)],OSSO,5)
    for s in (-1,1):
        p.ico(.055,(s*.17,.52,.68),0xc23a2a,0)
        for k in range(5): a=(s*.25,.15-.12*k,.1-.12*k); b=(s*(1.0-.1*k),.75-.32*k,-1.5+.05*k); viga(p,a,b,.05,.24,0x1b1a1c if k%2 else 0x232224)
    junta(m,p,(x,y,z),0,0,0,e)
def corvo(m):
    c=CSC['corvo']; navioP(m,c); escotilha(m,1.3,1.6,1.9,1.5); barril_(m,(2.0,1.3,6.4),.8); barril_(m,(-2.05,1.3,6.3),.85); corda(m,(.7,1.75,9.0)); b=Mod(); casco_bote(b,1.6,.66,.58,0x1b1a1c,0x1b1a1c); junta(m,b,(0,1.42,4.3)); [m.caixa((1.4,.18,.2),(0,1.36,4.3+d),MA2) for d in (-.8,.8)]
    preto(m,(1.3,2.75,1.75)); corvoP(m,0,3.2,13.0,1.45)
def carrasco(m):
    c=CSC['carrasco']; navioP(m,c); escotilha(m,1.5,2.8,2.2,1.8); [m.ico(.15,(x*.32-.6,1.5+.15+.24*(y),1.1+.28*(z)),0x2a2a30,0) for y in (0,1) for x in range(5-y) for z in range(2-y)]; corda(m,(-1.0,2.25,10.6)); barril_(m,(.95,1.5,8.6),.8)
    preto(m,(1.5,3.3,2.25)); espinhos(m,'carrasco',15); polvoP(m,c)
    for s in (-1,1): junta(m,(lambda p:(p.ico(.3,(0,0,0),OSSO,1),p.caixa((.3,.2,.26),(0,-.28,.06),OSSO,bis=.03),[p.ico(.09,(q*.12,.02,.25),0x121113,0) for q in (-1,1)],p)[-1])(Mod()),(s*(ip(-7,c['B'])*.94),4.75,-7.0),0,0,0,1)
def caravela(m): navioP(m,CSC['caravela']); escotilha(m,1.0,-1.6,1.7,1.4); barril_(m,(1.35,1.0,4.6),.75); barril_(m,(-1.4,1.0,4.5),.7); corda(m,(.6,1.35,6.4)); m.ico(.34,(0,3.55,8.85),0xe9b93f,0)
def nau(m):
    navioP(m,CSC['nau']); escotilha(m,1.75,2.6,2.6,2.2); [barril_(m,(x,1.75,z),.95) for x,z in ((-3.0,7.2),(3.0,7.1),(2.9,-1.9))]; caixote(m,(-2.9,1.75,-2.1),.9,.2); caixote(m,(-2.95,1.75,5.0),.75,.5); corda(m,(1.5,3.35,9.6)); [m.cil(.62+.0*i,.62,.14,(0,5.35,13.95),0xe9b93f,10,(pi/2,0,0)) for i in (0,)]
    for i in range(10): a=i/10*2*pi; m.cil(.09,0,.42,(cos(a)*.82,5.35+sin(a)*.82,13.95),0xe9b93f,4,(0,0,a-pi/2))   # sol dourado na proa
def explora(m):
    navioP(m,CSC['explora']); escotilha(m,1.45,-2.9,1.9,1.4); b=Mod(); casco_bote(b,1.7,.7,.62,0xc4503a,0xf1ead8); junta(m,b,(0,1.62,2.6)); [m.caixa((1.5,.2,.2),(0,1.55,2.6+d),MA2) for d in (-.9,.9)]   # bote de serviço
    barril_(m,(2.3,1.45,.75),.85); barril_(m,(-2.3,1.45,.7),.85); caixote(m,(2.25,1.45,5.0),.7,.2); m.caixa((1.5,.75,1.0),(0,3.78,-6.0),0x35566b); m.caixa((1.6,.08,1.1),(0,4.18,-6.0),0xd9a441); m.ico(.22,(.35,4.36,-6.0),0x4b8f9a,1); m.caixa((.6,.02,.7),(-.3,4.23,-6.0),0xf1e4c8,(0,.3,0),0)   # mesa de cartas e globo
    m.ico(.3,(0,4.3,12.7),0xf1ead8,0); m.loft([((0,3.5,12.45),.26,.3,.3),((0,4.0,12.8),.2,.24,.5),((0,4.35,13.3),.1,.12,.9),((0,4.4,13.7),.03,.04,1.2)],0xf1ead8,6)
def combate(m):
    navioP(m,CSC['combate']); escotilha(m,1.4,2.6,2.0,1.6); [m.ico(.15,(x*.32-.6,1.4+.15+.24*(y),1.0+.28*(z)),0x2a2a30,0) for y in (0,1) for x in range(5-y) for z in range(2-y)]; corda(m,(-1.0,1.95,10.2)); barril_(m,(0,1.4,-4.6),.8); viga(m,(0,2.2,13.1),(0,2.5,15.0),.42,.5,0x3f3b40); m.cil(.3,0,1.1,(0,2.55,15.4),0x5a5f66,6,(pi/2-.1,0,0)); [viga(m,(0,2.3,13.6),(s*.5,2.35,14.4),.1,.1,0x3f3b40) for s in (-1,1)]
for f in (caravela,nau,explora,combate,corvo,carrasco): nome(f.__name__,f)
for k,c in CSC.items():
    B=(lambda c:lambda z:ip(z,c['B'])*.98)(c)
    VS={'caravela':[[],[]],'nau':[[(11.6,11.2),(18.2,7.6)],[(10.4,9.4),(15.2,6.4)],[]],'explora':[[(10.6,9.0),(16.4,6.3)],[(9.4,7.8),(14.0,5.4)],[]],'combate':[[(11.0,9.8),(17.2,6.8)],[(9.9,8.4),(15.2,5.8)],[]],'corvo':[[(10.4,9.2),(16.2,6.4)],[(9.2,7.9),(13.8,5.4)],[]],'carrasco':[[(11.5,10.6),(18.0,7.4)],[(10.4,9.0),(15.9,6.2)],[]]}[k]; c['vg']=VS
    for i,(z,h,r) in enumerate(c['mt']):
        L='q' if z<c['zq'] else 'f' if z>c['zf'] else 'm'; T=c['TOP']; yb=c['yb'][i]; e=[]
        if i==1 and k!='caravela': e=[(h*.95,(0,c['gur'][0]-.15,c['gur'][1]-.4-z))]
        if k=='caravela' and i==0: e=[(h*.9,(0,c['gur'][0]-.1,c['gur'][1]-.4-z))]
        ld=[(B(z+d)*(.9 if L!='m' else 1),T(z+d,L)+.05,d-.4) for d in ((-1,0,1) if h>11 else (-.7,.5))]
        nome(f'mt_{k}{i}',lambda m:mastro(m,h,r,yb,VS[i],ld,e,h*.66 if i==0 and k!='caravela' else None)); k in PIR and preto(M[f'mt_{k}{i}'])
# ---------- velas de cada um
def sol(m,wt,wb,h,bel,cor):   # emblemas simples pintados na vela
    P=lambda x,y,d:(x,-h*.5+y,bel*sin(min(1,(.5-y/h)*1.02)*pi*.86)*(1-((x/((wt+wb)/4)))**2*.55)+d)
    return P
def velaE(m,wt,wb,h,c1,c2,bel,emb=None):
    vela(m,wt,wb,h,c1,c2,bel=bel); P=sol(m,wt,wb,h,bel,c1)
    def pol(pts,cor):
        for d in (.1,-.1):
            q=[V(P(x,y,d)) for x,y in pts]
            for i in range(1,len(q)-1): m.t.append((q[0],q[i],q[i+1],hexc(cor)) if d>0 else (q[0],q[i+1],q[i],hexc(cor)))
    ci=lambda r,x=0,y=0,n=12:[(x+cos(a)*r,y+sin(a)*r) for a in [i/n*2*pi for i in range(n)]]
    if emb=='sol': pol(ci(1.15),0xe9b93f); [pol([(cos(a+.12)*1.3,sin(a+.12)*1.3),(cos(a-.12)*1.3,sin(a-.12)*1.3),(cos(a)*1.95,sin(a)*1.95)][::-1],0xe9b93f) for a in [i/12*2*pi for i in range(12)]]
    if emb=='rosa':
        for i in range(8): a=i/8*2*pi; r=2.0 if i%2==0 else 1.2; pol([(cos(a)*r,sin(a)*r),(cos(a+.5)*.42,sin(a+.5)*.42),(0,0),(cos(a-.5)*.42,sin(a-.5)*.42)],0x35566b if i%2==0 else 0xd9a441)
    if emb=='garra': [pol([(x-.45+.9*t-w0,1.5-3*t),(x-.45+.9*u-w1,1.5-3*u),(x-.45+.9*u+w1,1.5-3*u),(x-.45+.9*t+w0,1.5-3*t)],0xe8d3a4) for x in (-1.1,0,1.1) for t,u,w0,w1 in [(i/6,(i+1)/6,.05+.2*sin(pi*i/6),.05+.2*sin(pi*(i+1)/6)) for i in range(6)]]
# vela de pirata: preta, com a barra rasgada e o emblema nosso: a cabeça salva e o risco vermelho da degola
def velaP(m,wt,wb,h,bel,emb,sem):
    G=random.Random(sem); nu,nv=8,7; tira=[G.uniform(.25,1) for _ in range(nu)]
    def P(u,v): w=(wt+(wb-wt)*v)/2; return V(((u*2-1)*w,-h*v+.55*(1-(u*2-1)**2)*v**3,bel*sin(min(1,v*1.02)*pi*.86)*(1-(u*2-1)**2*.55)))
    for i in range(nu):
        for j in range(nv):
            co=(0x151416,0x181719,0x121113)[(i*3+j*2+sem)%3] if G.random()>.07 else 0x3a322c; a,b,v0,v1=i/nu,(i+1)/nu,j/nv,(j+1)/nv
            if j<nv-1: quad(m,P(a,v1),P(b,v1),P(b,v0),P(a,v0),co,.05)
            else: t=v0+(v1-v0)*tira[i]; c_=(a+b)/2+(.5-tira[i])*.06; m.t.append((P(a,v0),P(c_,t),P(b,v0),hexc(co)))
    if emb:
        S_=sol(m,wt,wb,h,bel,0)
        def pol(pts,cor,d0=.1):
            for d in (d0,-d0):
                q=[V(S_(x,y,d)) for x,y in pts]
                for i in range(1,len(q)-1): m.t.append((q[0],q[i],q[i+1],hexc(cor)) if d>0 else (q[0],q[i+1],q[i],hexc(cor)))
        ci=lambda r,x,y,n=12,e=1:[(x+cos(i/n*2*pi)*r,y+sin(i/n*2*pi)*r*e) for i in range(n)]
        pol(ci(1.18,0,.75,14,.98),OSSO); pol([(-.72,.1),(.72,.1),(.6,-.62),(-.6,-.62)],OSSO)
        for s in (-1,1): pol(ci(.34,s*.46,.62,8,1.05),0x121113,.14); pol([(s*.98-.2,.25),(s*.98+.2,.25),(s*.78,-.1)],OSSO)
        pol([(-.15,.12),(.15,.12),(0,.42)],0x121113,.14); [pol([(x-.035,-.6),(x+.035,-.6),(x+.035,-.22),(x-.035,-.22)],0x121113,.14) for x in (-.36,-.12,.12,.36)]
        pol([(-1.75,-1.02),(-.6,-1.12),(.7,-1.04),(1.8,-.86),(.7,-1.24),(-.6,-1.34)],0xb3261e)
for k in PIR:
    n=0
    for i,L in enumerate(CSC[k]['vg']):
        for j,(y,l) in enumerate(L): base=(CSC[k]['yf']+1.9 if CSC[k]['mt'][i][0]>5 else CSC[k]['y1']+2.6) if j==0 else L[0][0]+.55; h=y-base; wb=l*.94 if j==0 else L[0][1]*.86; nome(f'v_{k}{n}',lambda m:velaP(m,l*.9,wb,h,1.25*l/9,i==0 and j==0,n+3)); VJ_=globals().setdefault('VJ',{}); VJ_.setdefault(k,[]).append([f'v_{k}{n}',y,CSC[k]['mt'][i][0]+.3,i]); n+=1
VC={'nau':(0xf1e2c0,0x8a3428,'sol'),'explora':(0xf4efe2,0x43697f,'rosa'),'combate':(0x7a2a24,0x24222a,'garra')}
VJ=globals().get('VJ',{})
for k,(c1,c2,em) in VC.items():
    n=0
    for i,L in enumerate(CSC[k]['vg']):
        for j,(y,l) in enumerate(L):
            base=(CSC[k]['mt'][i][1]*.0+ (CSC[k]['yf']+1.9 if CSC[k]['mt'][i][0]>5 else CSC[k]['y1']+2.6)) if j==0 else L[0][0]+.55; h=y-base; wb=l*.94 if j==0 else L[0][1]*.86; nome(f'v_{k}{n}',lambda m:velaE(m,l*.9,wb,h,c1 if (j==0 or k!='nau') else 0xe2cfa0,c2,1.25*l/9,em if (i==0 and j==0) else None)); VJ.setdefault(k,[]).append([f'v_{k}{n}',y,CSC[k]['mt'][i][0]+.3,i]); n+=1
def latina(m,c1,c2):   # latina grande, na mesma medida da vela5
    A,B,C=V((-2.5,0,0)),V((3.45,0,0)),V((-.25,-3.95,0)); n=7
    def P(i,j): a,b=i/n,j/n; p=A*(1-a-b)+B*a+C*b; return p+V((0,0,3.4*a*b*(1-a-b)*2.6+a*b*.9))
    for i in range(n):
        for j in range(n-i):
            cor=lambda i,j:c2 if i+j>=n-2 else c1
            tri(m,P(i,j),P(i,j+1),P(i+1,j),cor(i,j),.045)
            if i+j<n-1: tri(m,P(i+1,j),P(i,j+1),P(i+1,j+1),cor(i,j),.045)
for k,a in (('caravela',(0xf1e2c0,0x2f7f6a)),('nau',(0xe2cfa0,0x8a3428)),('explora',(0xf4efe2,0x43697f)),('combate',(0x7a2a24,0x24222a)),('corvo',(0x171618,0x121113)),('carrasco',(0x171618,0x121113))): nome('l_'+k,lambda m:latina(m,*a))
def buj(m,A,B,C,cor):
    A,B,C=V(A),V(B),V(C); n=5; P=lambda i,j:(lambda a,b:A*(1-a-b)+B*a+C*b+V((4.2*a*b*1.1+(1-a-b)*b*1.6,0,0)))(i/n,j/n)
    for i in range(n):
        for j in range(n-i):
            tri(m,P(i,j),P(i+1,j),P(i,j+1),cor,.04)
            if i+j<n-1: tri(m,P(i+1,j),P(i+1,j+1),P(i,j+1),cor,.04)
for k,co in (('nau',0xe2cfa0),('explora',0xf4efe2),('combate',0x8a3a30),('corvo',0x19181a),('carrasco',0x19181a)): c=CSC[k]; g=c['gur']; z,h,_=c['mt'][1]; nome('b_'+k,lambda m:buj(m,(0,h*.84,z+.9),(0,g[0]+.1,g[1]-1.2),(0,c['yf']+2.4,z+1.9),co))
def bandP(m):   # bandeira de pirata
    n=6; P=lambda i,y:V((0,y,-i*.42)) + V((.16*sin(i*1.25),.05*sin(i*1.1),0))
    for i in range(n): quad(m,P(i,-.62+.04*i),P(i+1,-.62+.04*(i+1)),P(i+1,.62-.05*(i+1)),P(i,.62-.05*i),0x171618,.03)
    for d in (.05,-.05):
        def pol(pts,cor,e=1):
            q=[P(-z/.42,y)+V((d*e,0,0)) for z,y in pts]
            for i in range(1,len(q)-1): m.t.append((q[0],q[i],q[i+1],hexc(cor)) if d>0 else (q[0],q[i+1],q[i],hexc(cor)))
        ci=lambda r,x,y:[(x+cos(i/9*2*pi)*r,y+sin(i/9*2*pi)*r) for i in range(9)]
        pol(ci(.27,-1.1,.12),OSSO); pol([(-1.26,-.05),(-.94,-.05),(-.98,-.24),(-1.22,-.24)],OSSO); [pol(ci(.075,-1.1+s*.11,.11),0x121113,1.5) for s in (-1,1)]; pol([(-1.6,-.34),(-.6,-.3),(-.6,-.38),(-1.6,-.42)],0xb3261e)
nome('_bandp',bandP)
# ---------- medidas para o jogo: uma fonte só, para o desenho e a física não discordarem
r2=lambda x:round(float(x),2); OUT={}
for k,c in CSC.items():
    Z=c['Z']; dk=lambda z:c['yq'] if z<c['zq'] else c['yf'] if z>c['zf'] else c['y1']
    hw=[[r2(z),r2(max(.2,(c['lx'](z,dk(z)) if dk(z)<=c['S'](z) else ip(z,c['B'])*.92)))] for z in Z]
    OUT[k]=dict(hw=hw,bd=[[r2(z),r2(ip(z,c['B'])),r2(c['S'](z)),r2(ip(z,c['K']))] for z in Z],y1=c['y1'],zq=c['zq'],yq=c['yq'],zf=c['zf'],yf=c['yf'],sx=c['sx'],run=r2(c['run']),run2=r2(c.get('run2',0)),za=Z[0],zb=Z[-1],mt=[[r2(z),h,yb] for (z,h,r),yb in zip(c['mt'],c['yb'])],can=c['can'],velas=VJ.get(k,[]),gur=c['gur'])
OUT['medio']=dict(bd=[[z,r2(B_(z)),r2(SH(z)),r2(KE(z))] for z in STZ],mt=[[-1.6,17.2,2.9],[5.2,14.4,2.9]])
OUT['barco']=dict(bd=[[z,r2(BV(z)),r2(SV(z)),r2(KV(z))] for z in ZV],mt=[[.9,5.9,1.25]])
fB=lambda t:.86*(max(0,1-abs(t)**2.6))**.55*(1 if t>-.6 else 1.0+.35*(-.6-t))
OUT['bote']=dict(bd=[[r2(t*2.15),r2(max(.05,fB(t))),r2(.54+(abs(t)**2.4)*.74*(.42 if t>0 else .2)),-.2] for t in [-1+i/6 for i in range(13)]],mt=[])
exec(_exp)
if __name__=='__main__':
    j=json.load(open(RA+'arte.json')); j.update(out); json.dump(j,open(RA+'arte.json','w'),separators=(',',':')); open(RA+'fonte/cascos.js','w').write('// GERADO por fonte/arte/frota.py: medidas dos cascos. bd = [z, meia boca, borda, quilha]\nconst CSC='+json.dumps(OUT,separators=(',',':'))+';\n'); print('KB',os.path.getsize(RA+'arte.json')//1024)
