# Peças do v8: natureza, plantação e bichos do rio. Usa as mesmas ferramentas de modelos.py e soma ao arte.json.
import sys
src=open('/home/claude/lida/arte/modelos.py').read()
exec(src.split('# ---------------- plantas')[0].replace('if isinstance(cor, int) else None','if isinstance(cor, int) else (cor if isinstance(cor, tuple) else None)'))
i=src.index('def _coberta');exec(src[i:src.index('@modelo',i)])
R.seed(21)
def ramo(m,o,a,L,sobe,cai,ws,cor,quil=.45,var=.07):   # folha comprida em V, saindo de o na direção a
    d=V((cos(a),0,sin(a)));s=V((-sin(a),0,cos(a)));n=len(ws)-1;ant=None;o=V(o)
    for i,w in enumerate(ws):
        t=i/n;c=o+d*(t*L)+V((0,sobe*t-cai*t*t,0));r=(c+s*w-V((0,w*quil,0)),c,c-s*w-V((0,w*quil,0)))
        if ant:
            for j in (0,1):
                k=1+(R.random()-.5)*2*var;q=tuple(min(1,x*k*(1 if j else .9)) for x in (hexc(cor) if isinstance(cor,int) else cor(c,V((0,1,0)))))
                m.t.append((ant[j],ant[j+1],r[j+1],q)) if ant[j]!=ant[j+1] else 0
                m.t.append((ant[j],r[j+1],r[j],q))
        ant=r
def tri(m,a,b,c,cor): m.t.append((V(a),V(b),V(c),hexc(cor) if isinstance(cor,int) else cor))
VE,VC=0x4d7a30,0x9dbb45
# --- árvores
@modelo
def angico(m):
    m.loft([((0,-.2,0),.4,.4,pi/2),((.1,.6,0),.24,.24,pi/2),((.3,1.7,.1),.2,.2,pi/2),((.15,2.9,.1),.15,.15,pi/2)],0x5f4634,7)
    for a,l in ((.3,2.1),(1.9,1.8),(3.5,2),(5,1.7)): m.cil(.11,.05,l,(.15+cos(a)*.75,3.3,.1+sin(a)*.75),0x5f4634,5,(sin(a)*1.0,0,-cos(a)*1.0))
    f=folha(0xb4c24a,0x55762c,3.1,5)
    for r,p in ((1.35,(.1,4.5,.1)),(1.15,(1.7,4.05,.4)),(1.1,(-1.5,4.1,.6)),(1.1,(.5,4.1,-1.55)),(1.0,(-.4,4.0,1.65)),(.8,(1.2,4.75,-.6))): m.ico(r,p,f,1,(1.2,.5,1.2),.35)
@modelo
def eucalipto(m):
    m.loft([((0,-.2,0),.3,.3,pi/2),((.05,1.5,0),.19,.19,pi/2),((-.05,4,.05),.14,.14,pi/2),((.05,6.6,0),.07,.07,pi/2)],lambda c,n:hexc(0xd8c7ab) if int(c.y*2.3+c.x*5)%3 else hexc(0x9c8468),7)
    f=folha(0x9fba62,0x46703a,3.6,8)
    for r,p in ((.95,(.1,7.0,0)),(.85,(.7,5.9,.3)),(.8,(-.65,5.4,-.3)),(.65,(.4,4.6,-.6)),(.6,(-.45,6.3,.55))): m.ico(r,p,f,1,(1,1.05,1),.42)
@modelo
def bananeira(m):
    for x,z,h in ((0,0,2.1),(.75,.4,1.5),(-.5,.65,1.2)):
        m.cil(.17,.11,h,(x,h/2-.1,z),0x9aa84f,7,torto=.03)
        for k in range(6): a=k*2.4+x*3; ramo(m,(x,h-.15,z),a,1.5*h/2.1+.3,1.1,1.25,(.04,.25,.3,.24,.03),folha(0xb6cf52,0x5b8a33,h-.3,h+.9),.3)
    m.cil(.13,.09,.5,(.28,1.75,.1),0xe7c23e,7,(0,0,.5)); m.ico(.1,(.42,1.42,.1),0x8a2f4f,0,(.8,1.4,.8))
@modelo
def taquara(m):
    for i in range(11):
        a=i*2.4; d=.12+i*.045; h=3+R.random()*1.8; x,z=cos(a)*d,sin(a)*d; m.cil(.045,.03,h,(x*1.6,h/2-.1,z*1.6),0xa8b354 if i%3 else 0xc9b65a,5,(sin(a)*.13,0,-cos(a)*.13))
        for k in range(5): b=a+k*1.9; y=h*(.45+k*.13); ramo(m,(x*(1.6+y*.5),y,z*(1.6+y*.5)),b,.75,.25,.55,(.01,.09,.02),0x86ab3c if k%2 else 0x6c9434,.2)
@modelo
def seco(m):
    c=0x8d7a68; m.loft([((0,-.2,0),.34,.34,pi/2),((.1,.8,0),.2,.2,pi/2),((-.05,2.2,.1),.14,.14,pi/2),((.2,3.6,0),.05,.05,pi/2)],c,6)
    for a,y,l in ((.5,2,1.7),(2.7,2.5,1.5),(4.4,1.7,1.3),(1.6,3,1)): m.cil(.075,.015,l,(cos(a)*l*.4,y+l*.28,sin(a)*l*.4),c,5,(sin(a)*.95,0,-cos(a)*.95))
# --- mato, margem e água
@modelo
def samambaia(m):
    for k in range(8): ramo(m,(0,.03,0),k*.8+R.random()*.3,.75+R.random()*.25,.75,.8,(.02,.13,.11,.02),0x5d8f35 if k%2 else 0x7dac40,.25)
@modelo
def junco(m):
    for k in range(9):
        a=k*2.4;d=.05+k*.035;h=.9+R.random()*.7;x,z=cos(a)*d,sin(a)*d;ramo(m,(x,0,z),a,.25+R.random()*.2,h,.05,(.035,.03,.005),0x8fae48 if k%2 else 0xa9b95a,.1)
        if k%3==0: m.cil(.012,.012,h*1.15,(x*.7,h*.57,z*.7),0x9aa24a,3); m.cil(.045,.045,.24,(x*.7,h*1.12,z*.7),0x7a4526,6)
@modelo
def vitoria(m):
    for x,z,r in ((0,0,.55),(.95,.35,.4),(-.6,.75,.36),(.25,-.9,.45)):
        n=9; [tri(m,(x,.03,z),(x+cos((i+1)/n*5.8+x)*r,.05,z+sin((i+1)/n*5.8+x)*r),(x+cos(i/n*5.8+x)*r,.05,z+sin(i/n*5.8+x)*r),mix(hexc(0x5f9b45),hexc(0x86b84e),R.random())) for i in range(n)]
    for k in range(7): a=k*.9; tri(m,(.05,.06,0),(.05+cos(a+.4)*.17,.2,sin(a+.4)*.17),(.05+cos(a)*.17,.2,sin(a)*.17),0xf6b9cf if k%2 else 0xffe6ee)
    m.ico(.06,(.05,.12,0),0xf2c23e,0)
@modelo
def seixos(m):
    for k in range(6): a=k*1.7;d=.1+k*.11;r=.07+R.random()*.11; m.ico(r,(cos(a)*d,r*.35,sin(a)*d),mix(hexc(0x8d7d6e),hexc(0xcbbba5),R.random()),0,(1.2,.7,1),.3)
@modelo
def florzinha(m):   # moita florida
    for k in range(7):
        a=k*2.4;d=.08+k*.05;h=.25+R.random()*.25;x,z=cos(a)*d,sin(a)*d;tri(m,(x-.012,0,z),(x+.012,0,z),(x*1.3,h,z*1.3),0x6c9434)
        for j in range(5): b=j*1.257; tri(m,(x*1.3,h,z*1.3),(x*1.3+cos(b+.5)*.085,h+.03,z*1.3+sin(b+.5)*.085),(x*1.3+cos(b-.5)*.085,h+.03,z*1.3+sin(b-.5)*.085),(0xf7f0ff,0xc58be0,0xff9fb6)[k%3])
        m.cil(.028,.02,.03,(x*1.3,h+.02,z*1.3),0xf5c033,5)
@modelo
def mato(m):   # mato que invade a cova
    for k in range(9):
        x,z=(R.random()-.5)*2.9,(R.random()-.5)*2.9
        for j in range(5): ramo(m,(x,.05,z),j*1.26+k,.22+R.random()*.15,.4,.18,(.03,.06,.005),0x7c9a34 if j%2 else 0xb0a845,.1)
# --- plantação: 6 pés por cova (3,2 m), nas quatro leiras
PES=[(x+(R.random()-.5)*.15,z) for z in (-.76,.76) for x in (-1,0,1)]
@modelo
def broto(m):
    for x,z in PES:
        m.cil(.02,.015,.2,(x,.3,z),0x9cc24d,4)
        for s in (0,pi): ramo(m,(x,.38,z),s+x,.2,.12,.08,(.01,.075,.01),0x9fd04f,.2)
@modelo
def p_feijao(m):
    for x,z in PES:
        for k in range(7): a=k*2.4; ramo(m,(x,.2+k*.05,z),a,.36,.22+k*.03,.15,(.02,.15,.12,.01),0x6f9f3a if k%2 else 0x8dbb46,.15)
        for k in range(3): m.cil(.022,.01,.05,(x+cos(k*2)*.2,.62,z+sin(k*2)*.2),0xf4e9ff,5)
@modelo
def f_feijao(m):
    for x,z in PES:
        for k in range(5): a=k*1.3; m.cil(.032,.02,.3,(x+cos(a)*.27,.36,z+sin(a)*.27),0xd8c25a if k%2 else 0xb6c556,5,(.2,0,.25))
@modelo
def p_abobora(m):
    for x,z in PES[::2]+[(.5,0)]:
        for k in range(6):
            a=k*1.05+x; ramo(m,(x,.18,z),a,.55,.42,.2,(.01,.03,.24,.2,.02),0x5f9238 if k%2 else 0x7eae42,.12)
        m.cil(.05,.03,.03,(x+.1,.5,z+.1),0xf7b52c,6)
@modelo
def f_abobora(m):
    for x,z,r in ((-.95,-.1,.33),(.15,.75,.36),(.95,-.35,.3)):
        for k in range(7): a=k/7*2*pi; m.ico(r*.62,(x+cos(a)*r*.45,.2+r*.55,z+sin(a)*r*.45),0xe8792a if k%2 else 0xf08d36,0,(.75,1,.75),0)
        m.cil(.04,.025,.16,(x,.2+r*1.25,z),0x7a8a3a,5,(.2,0,.2))
@modelo
def p_mandioca(m):
    for x,z in PES:
        m.cil(.05,.035,1.2,(x,.7,z),0xa8765a,5,(.05,0,.06))
        for k in range(8): a=k*2.4; y=.75+k*.085; ramo(m,(x,y,z),a,.42,.3,.1,(.008,.01,.01),0xc0705a,.0); [ramo(m,(x+cos(a)*.42,y+.2,z+sin(a)*.42),a+j*.62,.26,.02,.12,(.01,.055,.005),0x5f9a45 if k%2 else 0x79b04c,.1) for j in (-1.5,-.5,.5,1.5)]
@modelo
def p_tomate(m):
    for x,z in PES:
        m.cil(.03,.025,1.5,(x,.8,z),0xb98350,4)
        for k in range(9): a=k*2.4; ramo(m,(x,.35+k*.12,z),a,.38-k*.015,.16,.24,(.02,.13,.1,.01),0x558a36 if k%2 else 0x6fa540,.15)
@modelo
def f_tomate(m):
    for x,z in PES:
        for k in range(5): a=k*2.1+x; m.ico(.085,(x+cos(a)*.2,.45+k*.17,z+sin(a)*.2),0xd8331f if k%3 else 0xee6a2a,0,(1,.88,1))
@modelo
def p_cafe(m):
    for x,z in PES:
        m.cil(.04,.03,.7,(x,.4,z),0x7a5a40,5)
        for r,y in ((.36,.55),(.34,.88),(.24,1.18)): m.ico(r,(x,y,z),folha(0x5f9a48,0x2f5f34,.3,1.4),1 if r>.35 else 0,(1,.72,1),.4)
@modelo
def f_cafe(m):
    for x,z in PES:
        for k in range(9): a=k*2.4; y=.5+k*.075; r=.37-max(0,y-.8)*.35; m.ico(.045,(x+cos(a)*r,y,z+sin(a)*r),0xc62a20 if k%4 else 0xe0a02c,0)
# --- construções
@modelo
def viveiro(m):
    W,P=5.6,3.8
    for x in (-W/2,0,W/2):
        for z in (-P/2,P/2): m.poste(x,z,2.5 if z>0 else 2.9,MD2,.17)
    for z,y in ((-P/2,2.9),(P/2,2.5)): m.caixa((W+.3,.14,.14),(0,y,z),MD2)
    for k in range(7):   # sombrite listrado
        x=-W/2-.3+(k+.5)*(W+.6)/7; m.caixa((W+.6)/7*.98 if 0 else ((W+.6)/7*.98,.05,P+.9),(x,2.78,0),0x6fae5a if k%2 else 0xeef0d2,(.105,0,0),.01)
    for k in range(7): x=-W/2-.3+(k+.5)*(W+.6)/7; m.caixa(((W+.6)/7*.96,.28,.04),(x,2.38,P/2+.43),0x6fae5a if k%2 else 0xeef0d2,(0,0,0),.01)
    for z,y in ((.85,.85),(-.55,1.15),(-1.45,1.45)):
        m.tabuas(4.8,.7,(0,y,z),MD3,3,.07,(pi/2,0,0),'h'); [m.poste(x,z,y-.02,MD,.11) for x in (-2.2,2.2)]
        for i in range(8):
            x=-2.1+i*.6; c=0xb8562f if i%3 else 0x9a4526; m.cil(.1,.15,.24,(x,y+.16,z),c,7); q=int(i+z*3)%4
            if q==0: m.ico(.19,(x,y+.45,z),folha(0x7fb04a,0x3f7035,y+.3,y+.6),0,(1,1,1),.3)
            elif q==1: [ramo(m,(x,y+.28,z),k*1.05,.24,.3,.2,(.02,.06,.01),0x8cc04c) for k in range(6)]
            elif q==2: m.cil(.015,.015,.4,(x,y+.45,z),0x7a9a3a,3); [ramo(m,(x,y+.38+k*.05,z),k*2.4,.2,.08,.1,(.01,.07,.01),0x5f9a40) for k in range(5)]
            else: [ramo(m,(x,y+.28,z),k*1.25,.2,.22,.2,(.02,.07,.01),0x6fa540) for k in range(5)]; [m.ico(.045,(x+cos(k*2)*.1,y+.5,z+sin(k*2)*.1),0xf0a9c4,0) for k in range(3)]
    for x,h,c in ((-2.0,.42,0xdcc596),(-1.35,.36,0xcdb27e)): m.ico(.42,(x,h*.7,1.75),c,1,(.95,.75,.75),.18)
    m.tabuas(1.7,.6,(1.65,1.95,P/2+.12),CAL,2,.07,ax='h'); m.cil(.012,.012,.3,(1.65,1.9,P/2+.2),0x4d7a30,4); [ramo(m,(1.65,1.95,P/2+.2),s,.24,.18,.06,(.02,.1,.01),0x5f9a40,.0) for s in (0,pi)]
@modelo
def catavento(m):
    H=6
    for sx in (-1,1):
        for sz in (-1,1): m.cil(.09,.06,H*1.02,(sx*.55,H/2,sz*.55),MD2,5,(-sz*.095,0,sx*.095))
    for k in range(5):
        y=.5+k*1.1; w=1.0-y*.095
        for s in (-1,1): m.caixa((w*2,.08,.05),(0,y,s*w),MD3,bis=0); m.caixa((.05,.08,w*2),(s*w,y,0),MD3,bis=0)
    m.cil(.75,.75,.09,(0,H-.05,0),MD,8); m.caixa((.3,.3,.9),(0,H+.35,.1),0x9aa0a4); m.poli([(-.05,-.35),(.95,-.55),(.95,.55),(-.05,.35)],-.02,.02,0xb4451f,(0,H+.35,-.35),(0,pi/2,0)); m.cil(.03,.03,H,(0,H/2,0),0xaab0b4,4)
    m.cil(.95,.95,.6,(1.7,.3,.3),MD,12); m.cil(.85,.85,.03,(1.7,.55,.3),0x4fb3b0,12); m.caixa((.9,.07,.07),(.6,.75,.15),0xaab0b4,(0,.2,-.1),0)
@modelo
def cvroda(m):   # centro na origem, gira em z
    for k in range(14): a=k/14*2*pi; bm=bmesh.new(); vs=[bm.verts.new(p) for p in ((-.07,.35,0),(.07,.35,0),(.24,1.45,.09),(-.2,1.45,-.09))]; bm.faces.new(vs); g=bm.faces[:][0].copy(); g.normal_flip(); m.bm(bm,0xd6dadb if k%2 else 0xbfc6c9,(0,0,0),(0,0,a))
    m.cil(.12,.12,.2,(0,0,0),0x6f7579,7,(pi/2,0,0))
@modelo
def esterco(m):
    m.ico(.85,(0,.1,0),lambda c,n:mix(hexc(0x4a3220),hexc(0x7b5a38),n.y*.5+.4),1,(1.2,.75,1),.35,corte=-.1); m.ico(.5,(.75,.05,.35),0x6a4a2c,1,(1.1,.7,1),.35,corte=-.1)
    for k in range(14): a=k*2.4;d=.3+k*.05; m.caixa((.3,.02,.03),(cos(a)*d,.72-d*.5,sin(a)*d),0xe2bd5c,(.2,a,.3),0)
@modelo
def quadro(m):
    for x in (-.75,.75): m.poste(x,0,1.9,MD2,.14)
    m.tabuas(1.7,1.0,(0,1.25,.05),MD3,4,.07,ax='h'); m.caixa((1.95,.1,.4),(0,1.95,.05),TL,(.12,0,0)); 
    for x,y,r in ((-.42,1.35,.05),(.1,1.3,-.06),(.5,1.18,.04)): m.caixa((.38,.46,.015),(x,y,.1),0xf6ecd0,(0,0,r),0); [m.caixa((.26,.03,.01),(x,y+.12-j*.09,.112),0x8a6a4a,(0,0,r),0) for j in range(3)]
# --- bichos do rio
@modelo
def capivara(m):
    c=lambda p,n: mix(hexc(0x6e4526),hexc(0xa8713f),max(0,min(1,n.y*.5+.5)))
    m.loft([((0,.52,-.56),.1,.13,0),((0,.54,-.48),.23,.26,0),((0,.53,-.15),.29,.3,0),((0,.53,.2),.27,.28,0),((0,.6,.45),.18,.2,-.3)],c,8)
    m.loft([((0,.7,.42),.13,.15,-.3),((0,.76,.6),.15,.16,0),((0,.74,.8),.13,.14,.05),((0,.71,.93),.105,.115,.05)],lambda p,n:hexc(0x4b2f1c) if p.z>.86 else c(p,n),7)
    for s in (-1,1): m.ico(.05,(s*.1,.895,.55),0x4b2f1c,0,(1,1,.6)); m.ico(.026,(s*.125,.81,.68),0x120c08,0)
@modelo
def capiperna(m): m.loft([((0,.05,0),.085,.1,pi/2),((0,-.16,0),.055,.06,pi/2),((0,-.3,.03),.06,.08,pi/2)],0x5f3c22,6)
@modelo
def pato(m):
    m.loft([((0,.16,-.34),.02,.02,-.4),((0,.13,-.22),.09,.07,-.2),((0,.1,0),.14,.12,0),((0,.12,.17),.1,.1,.2),((0,.16,.24),.04,.05,.3)],lambda p,n:hexc(0xefe6d2) if p.y<.08 else hexc(0x8a6a4a),7)
    m.cil(.05,.04,.2,(0,.27,.2),0x2d6a4c,6,(.15,0,0)); m.ico(.075,(0,.39,.23),0x2d7a54,0,(.9,1,1.15)); m.caixa((.055,.025,.12),(0,.375,.35),0xe9a22c,bis=.008); m.cil(.055,.055,.03,(0,.24,.19),0xf4efe2,6,(.15,0,0))
    for s in (-1,1): m.poli([(-.2,.0),(.13,-.02),(.1,.09),(-.12,.09)],-.012,.012,0x6d5138,(s*.135,.1,-.03),(0,-pi/2,s*.15))
@modelo
def garca(m):
    c=0xfaf6ec
    m.loft([((0,.92,-.34),.02,.02,-.2),((0,.95,-.2),.1,.09,-.1),((0,1.0,.02),.14,.14,-.2),((0,1.08,.18),.07,.08,-.6)],c,7)
    m.loft([((0,1.08,.18),.045,.05,-1),((0,1.3,.3),.03,.03,-1.3),((0,1.48,.2),.028,.028,-1.8),((0,1.66,.24),.035,.035,-1)],c,6); m.ico(.06,(0,1.71,.27),c,0,(.8,.9,1.3)); m.cil(.022,0,.26,(0,1.7,.46),0xf0b02c,5,(pi/2,0,0))
    for s in (-1,1): m.cil(.014,.012,.9,(s*.05,.45,0),0x3a332c,4); m.caixa((.06,.015,.14),(s*.05,.01,.04),0x3a332c,bis=0)
@modelo
def asa(m):   # asa direita, dobra em x=0
    for a,b,c in (((0,0,.12),(.42,.03,.1),(0,0,-.12)),((.42,.03,.1),(.38,.03,-.16),(0,0,-.12)),((.42,.03,.1),(.85,0,-.06),(.38,.03,-.16))): tri(m,a,b,c,0xf3ecdc); tri(m,a,c,b,0xe2d8c4)
@modelo
def peixe(m): m.loft([((0,0,.24),.015,.02,0),((0,0,.12),.045,.075,0),((0,0,-.05),.045,.08,0),((0,0,-.2),.015,.025,0)],lambda p,n:hexc(0xe9efe9) if n.y<0 else hexc(0x7fa3a0),6); m.poli([(0,0),(-.12,.09),(-.09,0),(-.12,-.09)],-.006,.006,0x6d908e,(0,0,-.19),(0,-pi/2,0))

i=src.index('D=dirs()');k=src.rindex('\ndef dirs',0,i) if '\ndef dirs' in src[:i] else i
b=src[k:src.index('# ---------------- cavalo: reduz')]
b=b.replace("SEM={","SEM={'p_feijao','p_abobora','p_tomate','bananeira','samambaia','junco','vitoria','seixos','florzinha','mato','broto','f_feijao','f_tomate','f_cafe','pato','asa','peixe','cvroda','p_mandioca',").replace("SOLO={","SOLO={'capivara','capiperna','garca',")
exec(b)
j=json.load(open('/home/claude/lida/arte_v7.json'));j.update(out);json.dump(j,open('/home/claude/lida/arte.json','w'),separators=(',',':'));import os;print('KB',os.path.getsize('/home/claude/lida/arte.json')//1024)
