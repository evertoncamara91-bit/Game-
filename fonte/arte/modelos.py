# Modelos low poly do Lida. Cada modelo vira uma lista de triângulos com cor por face, com sombra (AO) assada por raios.
# Eixos: x direita, y cima, z frente. Unidade: metro.
import bpy, bmesh, math, random, json, base64, sys
import numpy as np
from mathutils import Vector as V, Matrix, Euler, noise
from mathutils.bvhtree import BVHTree
R = random.Random(5)
sin, cos, pi = math.sin, math.cos, math.pi
def hexc(h): return tuple(((h >> s) & 255) / 255 for s in (16, 8, 0))
def mix(a, b, t): return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))
class Mod:
    def __init__(s): s.t = []            # (v0,v1,v2,cor)
    def bm(s, bm, cor, pos=(0,0,0), rot=(0,0,0), esc=(1,1,1), var=.05, grad=None):
        m = Matrix.Translation(pos) @ Euler(rot, 'XYZ').to_matrix().to_4x4() @ Matrix.Diagonal((*esc, 1))
        bm.normal_update(); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
        base = hexc(cor) if isinstance(cor, int) else None
        for f in bm.faces:
            vs = [m @ v.co for v in f.verts]
            n = (vs[1]-vs[0]).cross(vs[2]-vs[0]); n = n.normalized() if n.length > 0 else V((0,1,0)); c = sum(vs, V())/len(vs)
            col = base if base else (hexc(cor(c, n)) if isinstance(cor(c, n), int) else cor(c, n))
            k = 1 + (R.random() - .5) * 2 * var; col = tuple(min(1, x*k) for x in col)
            for i in range(1, len(vs)-1): s.t.append((vs[0], vs[i], vs[i+1], col))
        bm.free(); return s
    def caixa(s, dim, pos, cor, rot=(0,0,0), bis=.03, topo=(1,1), torto=0, var=.05):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
        for v in bm.verts:
            if v.co.y > 0: v.co.x *= topo[0]; v.co.z *= topo[1]
            v.co = V((v.co.x*dim[0], v.co.y*dim[1], v.co.z*dim[2])) + V([(R.random()-.5)*torto for _ in range(3)])
        b = min(bis, min(dim)*.3)
        if b > .004: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=b, segments=1, affect='EDGES')
        return s.bm(bm, cor, pos, rot, var=var)
    def cil(s, r1, r2, h, pos, cor, n=8, rot=(0,0,0), torto=0, var=.05, esc=(1,1,1)):   # r1 embaixo, r2 em cima
        bm = bmesh.new(); a = [bm.verts.new((cos(i/n*2*pi)*r1, -h/2, sin(i/n*2*pi)*r1)) for i in range(n)]
        b = [bm.verts.new((cos(i/n*2*pi)*r2+(R.random()-.5)*torto, h/2, sin(i/n*2*pi)*r2+(R.random()-.5)*torto)) for i in range(n)] if r2 > 0 else [bm.verts.new((0, h/2, 0))]
        for i in range(n):
            j = (i+1) % n
            bm.faces.new((a[i], b[i], b[j], a[j]) if r2 > 0 else (a[i], b[0], a[j]))
        bm.faces.new(a); 
        if r2 > 0: bm.faces.new(b[::-1])
        return s.bm(bm, cor, pos, rot, esc, var)
    def ico(s, r, pos, cor, sub=1, esc=(1,1,1), rui=0, rot=(0,0,0), var=.04, fr=1.3, corte=None):
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub+1, radius=r); sd = V((R.random()*50, R.random()*50, R.random()*50))
        for v in bm.verts:
            if rui: v.co *= 1 + noise.noise(v.co*fr/r + sd)*rui
            if corte is not None and v.co.y < corte*r: v.co.y = corte*r
        return s.bm(bm, cor, pos, rot, esc, var)
    def loft(s, an, cor, n=8, tampa=(1,1), var=.03):   # anéis: (centro, raio x, raio y, inclinação)
        bm = bmesh.new(); L = []
        for (c, rx, ry, inc) in an:
            m = Matrix.Translation(c) @ Euler((inc,0,0)).to_matrix().to_4x4()
            L.append([bm.verts.new(m @ V((cos((i+.5)/n*2*pi)*rx, sin((i+.5)/n*2*pi)*ry, 0))) for i in range(n)])
        for a, b in zip(L, L[1:]):
            for i in range(n): bm.faces.new((a[i], a[(i+1)%n], b[(i+1)%n], b[i]))
        if tampa[0]: bm.faces.new(L[0][::-1])
        if tampa[1]: bm.faces.new(L[-1])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return s.bm(bm, cor, var=var)
    def poli(s, pts, z0, z1, cor, pos=(0,0,0), rot=(0,0,0), var=.04):   # contorno 2D (x,y) extrudado
        bm = bmesh.new(); a = [bm.verts.new((x, y, z0)) for x, y in pts]; b = [bm.verts.new((x, y, z1)) for x, y in pts]
        for i in range(len(pts)): bm.faces.new((a[i], a[(i+1)%len(pts)], b[(i+1)%len(pts)], b[i]))
        bm.faces.new(a[::-1]); bm.faces.new(b); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return s.bm(bm, cor, pos, rot, var=var)
    # --- peças compostas
    def telhado(s, w, prof, yb, yt, cor, cor2, z0=0, fi=5, esp=.13, col=7):   # duas águas, cumeeira ao longo de x, telhas em fiadas
        L = math.hypot(prof, yt-yb); a = math.atan2(yt-yb, prof)
        for sg in (1, -1):
            for i in range(fi):
                t = (i+.5)/fi
                for k in range(col):
                    s.caixa((w/col*1.02, esp, L/fi*1.25), ((k+.5)/col*w-w/2, yb+(yt-yb)*t+esp*.5+(R.random())*.03, z0+sg*prof*(1-t)), cor if (i+k)%2 else cor2, (sg*a+.05*sg, 0, 0), .035, var=.09)
        s.caixa((w*1.02, .2, .32), (0, yt+.16, z0), cor2, bis=.06)
    def tabuas(s, w, h, pos, cor, n, esp=.09, rot=(0,0,0), ax='v', var=.09):
        m = Matrix.Translation(pos) @ Euler(rot).to_matrix().to_4x4()
        for i in range(n):
            q = m @ V((((i+.5)/n-.5)*w, 0, 0) if ax == 'v' else (0, ((i+.5)/n-.5)*h, 0))
            d = (w/n*.97, h*(1-R.random()*.025), esp) if ax == 'v' else (w*(1-R.random()*.02), h/n*.95, esp)
            s.caixa(d, q, cor, rot, .018, var=var)
    def poste(s, x, z, h, cor, g=.2, y0=0): s.caixa((g, h, g), (x, y0+h/2, z), cor, (0, R.random()*.2-.1, 0), .035, (.92,.92), .02)
    def janela(s, x, y, z, w, h, mold, rot=0, luz=0xffdc8f):
        m = Matrix.Translation((x,y,z)) @ Matrix.Rotation(rot, 4, 'Y')
        def c(d, p, k, b=.02): s.caixa(d, m @ V(p), k, (0, rot, 0), b)
        c((w, h, .06), (0,0,0), luz, .01)
        for sx in (-1, 1): c((.12, h+.2, .16), (sx*w/2, 0, .03), mold); c((w*.42, h, .07), (sx*w*.76, 0, .04), 0x2f7f86); [c((w*.36, .05, .03), (sx*w*.76, k*h/5, .09), 0x24666d, 0) for k in (-1.6,-.8,0,.8,1.6)]
        c((w+.3, .13, .22), (0, h/2+.05, .05), mold); c((w+.3, .12, .3), (0, -h/2-.05, .08), mold); c((.07, h, .1), (0,0,.03), mold); c((w, .07, .1), (0,0,.03), mold)

def folha(claro, escuro, y0, y1):
    a, b = hexc(claro), hexc(escuro)
    return lambda c, n: mix(b, a, max(0, min(1, .5*(n.y*.5+.5) + .6*(c.y-y0)/(y1-y0) - .05)))
MD, MD2, MD3 = 0x9d6638, 0x7b4a28, 0xb98350
TL, TL2, CAL, PD, PD2 = 0xc4572f, 0xa94424, 0xf3e6cb, 0x9c8b7b, 0x857465
M = {}
def modelo(f): m = Mod(); f(m); M[f.__name__] = m; return f

# ---------------- plantas ----------------
@modelo
def mangueira(m):
    m.loft([((0,-.2,0),.42,.42,pi/2),((.03,.5,0),.25,.25,pi/2),((-.04,1.5,.04),.2,.2,pi/2),((.02,2.7,0),.15,.15,pi/2)], 0x6d4a2f, 7)
    for a in (.4, 2.6, 4.4): m.cil(.12,.06,1.5,(cos(a)*.5,2.4,sin(a)*.5),0x6d4a2f,5,(sin(a)*.75,0,-cos(a)*.75))
    f = folha(0x9db83f, 0x3f6a2c, 2.3, 5.2)
    for (r,p,e) in ((1.55,(0,4.0,0),(1.1,.8,1.1)),(1.1,(1.25,3.35,.3),(1,.78,1)),(1.1,(-1.05,3.45,.75),(1,.78,1)),(1.0,(-.45,3.3,-1.2),(1.05,.75,1)),(.75,(.8,4.55,-.6),(1,.8,1))): m.ico(r,p,f,1,e,.35)
def _ipe(m, c1, c2):
    m.loft([((0,-.2,0),.32,.32,pi/2),((.05,.7,0),.18,.18,pi/2),((-.08,2,0),.14,.14,pi/2),((.05,3.3,0),.09,.09,pi/2)], 0x77543a, 6)
    for a in (0, 2, 4): m.cil(.08,.04,1.5,(cos(a)*.5,3.0,sin(a)*.5),0x77543a,5,(sin(a)*.8,0,-cos(a)*.8))
    f = folha(c1, c2, 2.8, 5.4)
    for (r,p) in ((1.1,(0,4.5,0)),(.85,(1.05,3.85,.35)),(.85,(-.95,3.95,.4)),(.75,(-.15,3.8,-1.05)),(.5,(.6,5.05,-.4))): m.ico(r,p,f,1,(1.1,.75,1.1),.4)
    for i in range(16): a=R.random()*6.3; d=.4+R.random()*1.6; m.caixa((.16,.02,.12),(cos(a)*d,.05,sin(a)*d),c1,(0,a,0),0)
@modelo
def ipe(m): _ipe(m, 0xffd54a, 0xd98a12)
@modelo
def iperoxo(m): _ipe(m, 0xe88fc4, 0xa03f83)
@modelo
def buriti(m):
    an = []
    for i in range(7): t=i/6; an.append(((sin(t*1.4)*.35, -.2+t*5.6, 0), .23-.07*t+(i%2)*.025, .23-.07*t+(i%2)*.025, pi/2))
    m.loft(an, 0x9a7a57, 7)
    top = V((sin(1.4)*.35, 5.4, 0))
    for k in range(9):
        a = k/9*2*pi + (k%2)*.2; up = .5 if k%2 else .15; d = V((cos(a),0,sin(a))); L = V((-sin(a),0,cos(a)))
        bm = bmesh.new(); ant=None
        for i in range(5):
            t=i/4; c=top+d*(t*2.1)+V((0,up*2.6*t-2.3*t*t,0)); w=(.06,.34,.4,.27,.02)[i]
            r=[bm.verts.new(c+L*w-V((0,w*.45,0))),bm.verts.new(c),bm.verts.new(c-L*w-V((0,w*.45,0)))]
            if ant: [bm.faces.new((ant[j],r[j],r[j+1],ant[j+1])) for j in (0,1)]
            ant=r
        vs=[f.copy() for f in bm.faces[:]]; [f.normal_flip() for f in vs]
        m.bm(bm, folha(0xa4c24a,0x4d7a30,4.6,6), var=.07)
    m.ico(.28,top,0xb5652b,0,(1,.8,1),.2)
@modelo
def nada_(m): pass
del M['nada_']
@modelo
def arbusto(m):
    f=folha(0xa7bb4a,0x4d6e2e,0,1)
    for (r,p) in ((.55,(0,.35,0)),(.42,(.5,.28,.15)),(.38,(-.42,.26,.2))): m.ico(r,p,f,0,(1.1,.85,1),.35)
@modelo
def capim(m):
    for i in range(7):
        a=i*.9+R.random()*.5; h=.35+R.random()*.4; d=V((cos(a),0,sin(a))); L=V((-sin(a),0,cos(a)))*.05; b=d*.07; c=mix(hexc(0x8d9a3c),hexc(0xd9bf5e),R.random())
        for sg in (1,-1): m.t.append((b+L*sg, b-L*sg, d*(.12+h*.35)+V((0,h,0)), c))
@modelo
def flor(m):
    for i in range(5):
        a=i*1.3; d=.1+R.random()*.22; h=.22+R.random()*.2; p=V((cos(a)*d,h,sin(a)*d)); m.cil(.012,.01,h,(p.x,h/2,p.z),0x6f8d35,3)
        m.ico(.06,p,(0xffffff,0xf2b632,0xe4593a)[i%3],-0,(1.2,.7,1.2)) if False else m.cil(.075,.03,.05,p,(0xfff4dd,0xf2b632,0xe4593a)[i%3],5)
@modelo
def toco(m):
    m.cil(.4,.27,.45,(0,.15,0),0x6d4a2f,8,torto=.05); m.cil(.25,.25,.03,(0,.39,0),0xd8a868,8)
@modelo
def pedra(m): m.ico(.9,(0,.3,0),lambda c,n:mix(hexc(0x7d6c5f),hexc(0xb7a795),n.y*.5+.5),1,(1.3,.85,1),.55,fr=.9)
@modelo
def milho(m):
    for (x,z) in ((-1,-.75),(0,-.75),(1,-.75),(-1,.72),(0,.72),(1,.72)):
        x+=(R.random()-.5)*.2; m.cil(.045,.03,2,(x,1,z),0x7f9d38,5)
        for k in range(5):
            a=k*2.4+x; y=.45+k*.33; d=V((cos(a),0,sin(a))); L=V((-sin(a),0,cos(a)))*.08; p=V((x,y,z)); q=p+d*.35+V((0,.28,0)); r=p+d*.62+V((0,.05,0)); c=hexc(0x97b545 if k%2 else 0x7a9b36)
            for t in ((p,q+L,q-L),(q+L,r,q-L),(q-L,q+L,p),(q-L,r,q+L)): m.t.append((*t,c))
        m.cil(.08,.05,.32,(x+.1,1.15,z+.05),0xf6c443,6,(0,0,-.35)); m.cil(.05,0,.35,(x,2.1,z),0xd9b25a,4)
@modelo
def nuvem(m):
    f=lambda c,n:mix(hexc(0xe7d3cf),hexc(0xffffff),max(0,min(1,n.y*.6+.55)))
    for (r,p) in ((3.2,(0,0,0)),(2.4,(3.4,-.4,.4)),(2.3,(-3.2,-.5,-.2)),(1.6,(5.6,-.9,0)),(1.5,(-5.3,-.9,.3)),(1.9,(1.4,1.2,-.6))): m.ico(r,p,f,1,(1.15,.72,1),.2,var=.01,corte=-.45)

# ---------------- construções ----------------
@modelo
def casa(m):
    m.caixa((9.6,.5,7.4),(0,.12,.5),PD,bis=.08); 
    for i in range(12): m.caixa((9.4/12*.96,.1,2.5),(((i+.5)/12-.5)*9.4,.42,3.0),MD3,bis=.015,var=.09)
    m.caixa((8,2.9,5),(0,1.85,-.7),CAL,bis=.04); m.caixa((8.08,.55,5.08),(0,.7,-.7),0x2f7f86,bis=.04)
    m.poli([(-2.55,0),(2.55,0),(0,1.55)],-3.95,3.95,CAL,(0,3.25,-.7),(0,pi/2,0))
    m.telhado(9,3.25,3.0,5.0,TL,TL2,-.7,5,.14,9)
    for k in range(9): m.caixa((9.2/9*1.02,.12,2.5),(((k+.5)/9-.5)*9.2,2.95,3.05),TL if k%2 else TL2,(.17,0,0),.035,var=.08)
    for x in (-4.2,-1.5,1.5,4.2): m.poste(x,4.05,2.35,MD2,.2,.4)
    m.caixa((9,.2,.2),(0,2.72,4.05),MD2)
    for x0,x1 in ((-4.2,-1.5),(1.5,4.2)):
        m.caixa((x1-x0,.1,.1),((x0+x1)/2,1.25,4.05),MD,bis=.02); [m.caixa((.07,.75,.07),(x0+(k+1)*(x1-x0)/6,.85,4.05),MD,bis=0) for k in range(5)]
    m.tabuas(1.15,2.15,(0,1.5,1.85),0x2f7f86,4,.1); m.caixa((1.5,.16,.2),(0,2.65,1.86),MD2); [m.caixa((.15,2.3,.2),(x,1.5,1.86),MD2) for x in (-.68,.68)]; m.ico(.06,(.4,1.45,1.95),0xf2b632,0)
    m.janela(-2.6,1.95,1.84,1.05,1.05,MD2); m.janela(2.6,1.95,1.84,1.05,1.05,MD2); m.janela(4.02,1.95,-.9,1.05,1.05,MD2,pi/2); m.janela(-4.02,1.95,-.9,1.05,1.05,MD2,-pi/2)
    for i in range(7): m.caixa((.95-.02*i,.55,.95-.02*i),(2.9,.2+i*.0+3.2+i*.42,-2.2),PD if i%2 else PD2,(0,i*.2,0),.07,torto=.05) if i>1 else None
    m.caixa((1.15,.2,1.15),(2.9,6.2,-2.2),PD2)
    m.caixa((1.9,.1,.55),(-2.8,.9,3.0),MD); [m.caixa((.1,.45,.45),(x,.68,3.0),MD2) for x in (-3.6,-2)]
    for x in (3.3,3.9): m.cil(.22,.28,.4,(x,.68,3.5),0xb5532d,8); m.ico(.32,(x,1.1,3.5),folha(0xe4593a,0x5f8233,.9,1.4),0,rui=.3)
    for k in range(3): m.caixa((1.8,.16,.45),(0,.3-k*.13,4.45+k*.4),PD2,bis=.03)
@modelo
def pouso(m):
    m.caixa((4.4,.3,3.8),(0,.1,0),PD); m.tabuas(4,2.3,(0,1.4,1.6),MD3,9); m.tabuas(4,2.3,(0,1.4,-1.6),MD3,9); m.tabuas(3.2,2.3,(1.95,1.4,0),MD3,8,rot=(0,pi/2,0)); m.tabuas(3.2,2.3,(-1.95,1.4,0),MD3,8,rot=(0,pi/2,0))
    m.poli([(-1.65,0),(1.65,0),(0,1.15)],-1.95,1.95,MD,(0,2.5,0),(0,pi/2,0)); m.telhado(4.8,2.2,2.3,3.85,TL,TL2,0,4,.13,6)
    m.tabuas(.95,1.85,(-.7,1.2,1.69),0x7b3b22,3,.09); m.janela(1,1.6,1.68,.7,.7,MD2); [m.poste(x,z,2.6,MD2,.2) for x in (-1.98,1.98) for z in (-1.62,1.62)]
def _coberta(m,w,p,h,c1,c2,fi=4,col=6,inc=.6):
    for x in (-w/2+.15,w/2-.15):
        for z in (-p/2+.15,p/2-.15): m.poste(x,z,h,MD2,.2); m.caixa((.09,.75,.09),(x*.9,h-.35,z),MD2,(0,0,.7 if x>0 else -.7),.01)
    m.caixa((w,.16,.16),(0,h,p/2-.15),MD2); m.caixa((w,.16,.16),(0,h,-p/2+.15),MD2); m.telhado(w+.6,p/2+.35,h-.12,h+inc*p/2,c1,c2,0,fi,.12,col)
@modelo
def banca(m):
    _coberta(m,4.8,3.6,2.8,TL,TL2)
    m.tabuas(3,1.2,(0,1,0),MD3,5,.12,(pi/2,0,0),'h'); [m.poste(x,z,.95,MD2,.17) for x in (-1.3,1.3) for z in (-.45,.45)]; m.caixa((2.5,.12,.8),(0,.3,0),MD)
    m.caixa((1.4,.08,.22),(-.4,1.12,.2),0xe0ad6c,(0,.25,0),.01); m.poli([(0,0),(.75,.05),(.75,.2),(0,.28)],0,.03,0xb9c0c4,(.4,1.1,-.1),(-pi/2,0,.3)); m.caixa((.22,.14,.08),(.35,1.14,-.2),MD2)
    m.caixa((.3,.16,.12),(-1,1.16,-.3),0xb5532d,(0,.5,0))
    for i,(x,y) in enumerate(((0,.2),(.42,.2),(.84,.2),(.21,.56),(.63,.56),(.42,.92))): m.cil(.21,.2,2,(2.6+x-.4,y,-.1),0x7a5233,8,(pi/2,0,0),.03); m.cil(.17,.17,.02,(2.6+x-.4,y,.91),0xe0ad6c,8,(pi/2,0,0))
    for i in range(4): m.caixa((.26,.07,2.4),(-2.2,.1+i*.09,(i%2)*.15),0xe0ad6c,(0,(R.random()-.5)*.12,0),.01)
@modelo
def forja(m):
    _coberta(m,5.6,4.6,3.2,0x8d4a30,0x733a25)
    for y in range(3):
        for i in range(5): m.caixa((.52,.38,1.8),((i-2)*.5+(y%2)*.12-.0,.2+y*.38,-.9),PD if (i+y)%2 else PD2,bis=.06,torto=.04,var=.1)
    m.caixa((1.9,.1,1.1),(0,1.2,-.9),0x2a2628); 
    for i in range(14): m.ico(.13,((R.random()-.5)*1.5,1.28,-.9+(R.random()-.5)*.8),(0xff7a22,0xffb53d,0x3a2f2e)[i%3],0,rui=.3)
    for i in range(6): t=i/5; m.caixa((1.7-.8*t,.42,1.3-.55*t),(0,2.3+i*.4,-1.35),PD if i%2 else PD2,(0,i*.05,0),.06,var=.08)
    m.cil(.34,.42,.62,(1.7,.31,.6),MD2,9); m.caixa((.45,.2,.3),(1.7,.72,.6),0x4a4e55); m.caixa((.95,.2,.34),(1.7,.92,.6),0x5c626a,bis=.04); m.cil(.15,0,.45,(2.38,.93,.6),0x5c626a,6,(0,0,-pi/2))
    m.caixa((.09,.09,.55),(1.55,1.08,.6),MD3,(0,.6,0)); m.caixa((.14,.16,.3),(1.4,1.1,.38),0x3f434a,(0,.6,0))
    m.cil(.42,.36,.7,(-1.7,.35,.7),MD,10); m.cil(.44,.44,.06,(-1.7,.6,.7),0x4a4e55,10); m.cil(.36,.36,.02,(-1.7,.7,.7),0x4aa0a5,10)
    for i in range(4): m.cil(.03,.03,.9,(-2.4+i*.2,1.55,-1.9),0x3f434a,4); m.caixa((.16,.14,.08),(-2.4+i*.2,1.1,-1.9),0x5c626a)
    m.caixa((1.1,.1,.08),(-2.1,2,-1.95),MD2)
@modelo
def poco(m):
    for y in range(3):
        for i in range(10): a=(i+y*.5)/10*2*pi; m.caixa((.66,.36,.34),(cos(a)*1,.16+y*.34,sin(a)*1),PD if (i+y)%3 else PD2,(0,-a+pi/2,0),.07,torto=.04,var=.1)
    m.cil(.86,.86,.03,(0,.72,0),0x3d9298,10); [m.poste(x,0,2.5,MD2,.18) for x in (-1.05,1.05)]; m.cil(.1,.1,2,(0,2.1,0),MD,7,(0,0,pi/2)); m.cil(.015,.015,.6,(0,1.8,0),0xe0c08a,4); m.cil(.17,.21,.32,(0,1.4,0),MD3,8); m.telhado(2.9,1.05,2.4,3.25,TL,TL2,0,3,.1,5)
@modelo
def fogo(m):
    for i in range(9): a=i/9*2*pi; m.ico(.2,(cos(a)*.72,.08,sin(a)*.72),PD if i%2 else PD2,0,(1.1,.8,1),.4)
    for a in (0,1.05,2.1): m.cil(.09,.08,1.15,(0,.22,0),0x5b3a24,6,(.25,a,pi/2-.2))
    for (x,z,r) in ((2.1,.4,.35),(-1.7,1.3,-.9)): m.cil(.25,.25,1.9,(x,.24,z),0x7a5233,8,(pi/2,r,0)); 
    m.poste(-1,-0.05,1.5,MD2,.08); m.poste(1,-.05,1.5,MD2,.08); m.cil(.03,.03,2.2,(0,1.45,-.05),MD2,5,(0,0,pi/2)); m.cil(.2,.24,.32,(0,1.0,-.05),0x33302f,8); m.cil(.012,.012,.35,(0,1.3,-.05),0x33302f,3)
@modelo
def armazem(m):
    m.caixa((10.4,.5,8),(0,.12,.6),PD,bis=.08); 
    for i in range(13): m.caixa((10.2/13*.96,.1,2.4),(((i+.5)/13-.5)*10.2,.42,3.3),MD3,bis=.015,var=.09)
    m.tabuas(9,3.5,(0,2.1,2),0xd39a58,16); m.tabuas(9,3.5,(0,2.1,-3.2),0xd39a58,16); [m.tabuas(5.2,3.5,(x,2.1,-.6),0xc78d4c,10,rot=(0,pi/2,0)) for x in (-4.45,4.45)]
    m.poli([(-4.75,0),(4.75,0),(4.75,1.5),(3.3,1.5),(2.9,2.35),(-2.9,2.35),(-3.3,1.5),(-4.75,1.5)],0,.2,0xd39a58,(0,3.75,2)); m.caixa((6,.18,.4),(0,6.15,2.1),MD2); m.caixa((6.8,1.15,.1),(0,4.95,2.24),0x4a2614); m.caixa((6.4,.85,.12),(0,4.95,2.27),CAL)
    m.telhado(9.4,2.9,3.6,4.9,TL,TL2,-.7,4,.13,8)
    for k in range(9): m.caixa((9.8/9*1.02,.12,2.5),(((k+.5)/9-.5)*9.8,3.2,3.35),0xe6d3ab if k%2 else TL,(.15,0,0),.03,var=.03)
    [m.poste(x,4.35,2.6,MD2,.2,.4) for x in (-4.6,-1.6,1.6,4.6)]; m.caixa((9.4,.18,.18),(0,2.95,4.35),MD2)
    m.tabuas(1.5,2.3,(0,1.6,2.08),0x7b3b22,4,.1); m.janela(-3,2.1,2.08,1.2,1.2,MD2); m.janela(3,2.1,2.08,1.2,1.2,MD2)
    for (x,z) in ((-3.9,3.9),(-3.1,3.7)): m.cil(.36,.36,.95,(x,.95,z),MD,10); [m.cil(.385,.385,.07,(x,.95+d,z),0x4a4e55,10) for d in (-.28,.28)]
    m.caixa((.8,.7,.7),(3.4,.82,3.6),MD3); m.caixa((.65,.55,.6),(3.5,1.45,3.6),MD3,(0,.35,0)); 
    for i in range(3): m.ico(.33,(2.3+i*.35,.72,3.8),0xe2cda0,0,(1,1.05,.8),.2)
@modelo
def mina(m):
    f=lambda c,n:mix(hexc(0x7e5140),hexc(0xc58a63),max(0,min(1,n.y*.45+.35+c.y*.05)))
    for (r,p,e) in ((6.5,(0,.5,-5),(1.5,1,1)),(4,(-6,-.4,-3),(1.2,1,1)),(4.2,(6.3,-.5,-3.4),(1.2,1.1,1)),(3.4,(1,5,-6),(1.4,1,1))): m.ico(r,p,f,1,e,.45,fr=1.1)
    m.caixa((4,3.7,1.4),(0,1.8,1.6),0x130d0b,bis=0)
    for x in (-2.1,2.1): m.caixa((.5,4,.6),(x,2,2.5),MD2,(0,0,-.04 if x>0 else .04),.06)
    m.caixa((5.4,.6,.75),(0,4.1,2.5),MD,bis=.07); m.caixa((1.9,.6,.08),(0,4.12,2.93),CAL,(0,0,.04))
    for x in (-.55,.55): m.caixa((.1,.12,13),(x,.16,8.5),0x6a6f77,bis=0)
    for i in range(13): m.caixa((1.7,.1,.28),(0,.08,2.8+i),MD2,(0,(R.random()-.5)*.15,0),.02)
    m.caixa((1.4,.75,1.9),(0,.95,8),0x7d5637,topo=(1.2,1.12)); [m.cil(.24,.24,.12,(x,.34,8+z),0x4a4e55,8,(0,0,pi/2)) for x in (-.6,.6) for z in (-.55,.55)]
    for i in range(8): m.ico(.3,((R.random()-.5)*1,1.42,8+(R.random()-.5)*1.4),(0x2c2a30,0xc76a3a,0x8d8178)[i%3],0,rui=.3)
@modelo
def paiol(m):
    m.caixa((5.4,.4,4.6),(0,.12,0),PD); V1=0xb5432a
    m.tabuas(5,3,(0,1.8,2.05),V1,12); m.tabuas(5,3,(0,1.8,-2.05),V1,12); [m.tabuas(4.1,3,(x,1.8,0),V1,10,rot=(0,pi/2,0)) for x in (-2.45,2.45)]
    m.poli([(-2.5,0),(-1.7,1.35),(0,2.1),(1.7,1.35),(2.5,0)],-2.08,2.08,V1,(0,3.25,0))
    for a,b in (((-2.85,-.2),(-1.75,1.45)),((-1.75,1.45),(0,2.25)),((0,2.25),(1.75,1.45)),((1.75,1.45),(2.85,-.2))):
        L=math.hypot(b[0]-a[0],b[1]-a[1]); an=math.atan2(b[1]-a[1],b[0]-a[0])
        for k in range(6): m.caixa((L*1.05,.13,4.9/6*1.02),((a[0]+b[0])/2,3.3+(a[1]+b[1])/2,((k+.5)/6-.5)*4.9),0x6f5a50 if k%2 else 0x5f4c44,(0,0,an),.03)
    for z in (2.15,): 
        m.caixa((2,.14,.1),(0,2.75,z),CAL); [m.caixa((.14,2.4,.1),(x,1.55,z),CAL) for x in (-1,1)]; [m.caixa((2.9,.13,.08),(0,1.55,z),CAL,(0,0,s*.88),.01) for s in (1,-1)]; m.caixa((.9,.9,.1),(0,4.15,z-.03),0x3a231a); m.ico(.4,(0,4.05,z),0xf2c44e,0,(1,.7,.6),.3)
    for (x,z,k) in ((-3.2,1.1,.8),(-3.3,-.1,.8),(-3.2,.5,1.5)): m.cil(.5,.5,.9,(x,k-.3,z),0xf0c355,9,(pi/2,0,0),.05)
@modelo
def cocho(m):
    m.tabuas(3.6,.9,(0,.42,0),MD,3,.1,(pi/2,0,0),'h'); [m.tabuas(3.7,.5,(0,.65,z),MD3,2,.09,ax='h') for z in (-.48,.48)]; [m.caixa((.1,.5,1),(x,.65,0),MD3) for x in (-1.8,1.8)]; [m.caixa((.14,.95,.14),(x,.4,z),MD2,(0,0,0),.02) for x in (-1.4,1.4) for z in (-.55,.55)]
@modelo
def mourao(m): m.cil(.15,.12,1.65,(0,.62,0),MD2,7,torto=.05); m.cil(.13,.05,.08,(0,1.48,0),MD3,7)
@modelo
def ripas(m):   # vão de 2,5 m
    for i,y in enumerate((.4,.82,1.24)): m.caixa((2.6,.15,.07),(0,y,.02 if i%2 else -.02),MD3 if i%2 else MD,(0,0,(R.random()-.5)*.035),.02)
@modelo
def porteira(m):  # folha de 4,8 m, gira em x=0
    for y in (.35,.66,.97,1.32): m.caixa((4.7,.13,.07),(2.45,y,0),CAL,bis=.02)
    for x in (.15,2.45,4.72): m.caixa((.14,1.25,.11),(x,.84,0),CAL,bis=.02)
    m.caixa((2.5,.1,.06),(1.3,.84,.07),CAL,(0,0,.4),.01); m.caixa((2.5,.1,.06),(3.58,.84,.07),CAL,(0,0,-.4),.01)
@modelo
def porteirinha(m):  # construível, 2,5 m
    for y in (.38,.72,1.06,1.36): m.caixa((2.3,.13,.07),(1.2,y,0),0xe9d4a6,bis=.02)
    for x in (.12,2.28): m.caixa((.13,1.2,.11),(x,.86,0),0xe9d4a6,bis=.02)
    m.caixa((2.35,.1,.06),(1.2,.86,.07),0xe9d4a6,(0,0,.42),.01)
@modelo
def baia(m):
    m.caixa((3.6,.12,3.4),(0,.02,0),0xd9b765,bis=.03,torto=.03); m.tabuas(3.4,2.3,(0,1.2,-1.6),MD3,9); [m.tabuas(3.1,1.4,(x,.75,0),MD3,4,rot=(0,pi/2,0),ax='h') for x in (-1.65,1.65)]
    for x in (-1.65,1.65): m.poste(x,1.55,2.75,MD2,.2); m.poste(x,-1.6,2.35,MD2,.2)
    for k in range(6): m.caixa((4.2/6*1.02,.12,4.3),(((k+.5)/6-.5)*4.2,2.68,.1),TL if k%2 else TL2,(-.13,0,0),.035,var=.08)
    m.caixa((1.1,.5,.5),(-.95,.75,-1.2),MD2); m.ico(.42,(-.95,1.0,-1.2),0xe8cd72,0,(1.1,.6,.6),.3); m.cil(.24,.28,.45,(1.1,.25,-1.15),0x4a4e55,9); m.cil(.25,.25,.02,(1.1,.44,-1.15),0x4aa0a5,9)
@modelo
def estabulo(m):
    V1=0x9c5a34; m.caixa((9.4,.3,6.2),(0,.08,0),PD); m.tabuas(9,3,(0,1.7,-2.8),V1,20); [m.tabuas(5.6,3,(x,1.7,0),V1,12,rot=(0,pi/2,0)) for x in (-4.45,4.45)]
    m.poli([(-2.85,0),(2.85,0),(0,1.9)],-4.42,4.42,V1,(0,3.15,0),(0,pi/2,0)); m.telhado(9.8,3.35,3.0,5.35,0x7c4a38,0x693c2d,0,6,.14,10)
    m.tabuas(9,1.0,(0,2.75,2.8),V1,20)
    for i in range(3):
        x=(i-1)*3; m.tabuas(2.5,1.25,(x,.85,2.8),MD3,6,.09); m.caixa((2.5,.12,.08),(x,1.42,2.87),CAL); m.caixa((2.5,.12,.08),(x,.32,2.87),CAL); m.caixa((2.7,.11,.07),(x,.87,2.88),CAL,(0,0,.42),.01); m.caixa((2.5,1,.05),(x,1.95,2.55),0x2a1a13,bis=0)
        m.caixa((2.3,.5,1),(x,.5,1.8),0xe0be68,bis=.1)
    for x in (-4.4,-1.5,1.5,4.4): m.poste(x,2.85,3.1,MD2,.22)
    m.caixa((1.5,1.2,1.5),(0,5.9,0),CAL,bis=.04); m.cil(1.35,0,.9,(0,6.9,0),TL,4,(0,pi/4,0)); m.cil(.03,.03,.7,(0,7.5,0),0x4a4e55,4); m.caixa((.6,.16,.03),(.1,7.7,0),0x4a4e55,bis=0)
    for i in range(3): m.cil(.55,.55,1,(5.4,.5+(i==2)*.95,(-1,.15,-.4)[i]),0xf0c355,9,(pi/2,0,0),.05)
@modelo
def lampiao(m):
    m.poste(0,0,2.6,MD2,.16); m.caixa((.8,.1,.1),(.3,2.5,0),MD2); m.cil(.012,.012,.2,(.6,2.38,0),0x33302f,3); m.cil(.14,.14,.08,(.6,2.25,0),0x33302f,6); m.cil(.1,.12,.24,(.6,2.1,0),0xffd070,6); m.cil(.15,.15,.05,(.6,1.96,0),0x33302f,6)
@modelo
def bancoj(m):
    m.tabuas(1.8,.5,(0,.5,0),MD3,3,.08,(pi/2,0,0),'h'); m.tabuas(1.8,.5,(0,.85,-.25),MD3,2,.07,(.18,0,0),'h'); [m.caixa((.1,.5,.5),(x,.25,0),MD2) for x in (-.75,.75)]; [m.caixa((.1,.7,.08),(x,.8,-.24),MD2,(.18,0,0)) for x in (-.75,.75)]
@modelo
def placa(m): m.poste(0,0,1.9,MD2,.15); m.tabuas(1.5,.75,(0,1.5,.09),CAL,3,.07,ax='h'); m.caixa((1.6,.09,.12),(0,1.92,.08),0xb4451f)
@modelo
def estaca(m): m.poste(0,0,1.1,0xe9d4a6,.12); m.caixa((.3,.2,.03),(.16,.95,0),0xb4451f,bis=0)

# ---------------- bicho e gente ----------------
@modelo
def boi(m):
    c=lambda p,n: hexc(0xf4ece0) if p.y>.98 or abs(p.z)<.7 and p.y>.85 else hexc(0xd9cbbb)
    m.loft([((0,1.12,-.98),.2,.26,0),((0,1.17,-.86),.4,.42,0),((0,1.13,-.45),.47,.47,0),((0,1.08,.05),.5,.5,0),((0,1.13,.5),.45,.5,0),((0,1.24,.85),.3,.4,-.25),((0,1.45,1.16),.2,.25,-.5)],c,9)
    m.ico(.33,(0,1.63,.5),0xeadfd0,0,(.75,.75,1.05),.1)
    m.loft([((0,1.62,1.1),.17,.2,-.2),((0,1.63,1.28),.2,.21,.1),((0,1.52,1.5),.15,.16,.25),((0,1.41,1.68),.13,.12,.25),((0,1.38,1.74),.1,.09,.25)],lambda p,n:hexc(0x5a4a44) if p.z>1.6 else hexc(0xf0e6d8),7)
    for s in (-1,1):
        m.cil(.055,.04,.2,(s*.2,1.82,1.2),0x5a4a40,5,(0,0,-s*.7)); m.cil(.04,0,.24,(s*.31,1.97,1.2),0x3b3029,5,(0,0,-s*.25)); m.caixa((.32,.07,.17),(s*.33,1.66,1.16),0xd9c5b2,(0,s*.2,-s*.45),.02); m.ico(.035,(s*.165,1.63,1.42),0x120c08,0)
    m.caixa((.05,.42,.55),(0,1.0,.98),0xe2d5c5,(-.4,0,0),.015); m.cil(.03,.035,.85,(0,.95,-1.05),0xd9cbbb,5,(.1,0,0)); m.ico(.09,(0,.5,-1.1),0x3b2e28,0,(1,1.5,1)); m.ico(.17,(0,.66,-.4),0xe8a994,0,(1,.7,1.2))
@modelo
def boiperna(m): m.loft([((0,.1,0),.15,.2,pi/2),((0,-.25,0),.1,.12,pi/2),((0,-.42,.01),.085,.09,pi/2),((0,-.72,0),.06,.065,pi/2)],0xe4d8c9,6); m.loft([((0,-.7,0),.07,.075,pi/2),((0,-.86,.02),.095,.1,pi/2)],0x3b2e28,6)
@modelo
def corpo(m):
    CM,CL,PL=0xc0472a,0x5b321b,0xc28a5e
    m.loft([((0,.88,0),.2,.14,pi/2),((0,1.02,0),.19,.13,pi/2),((0,1.25,.01),.235,.155,pi/2),((0,1.42,0),.26,.15,pi/2),((0,1.52,0),.13,.1,pi/2)],CM,8)
    m.loft([((0,.98,0),.21,.15,pi/2),((0,1.25,0),.25,.17,pi/2),((0,1.44,-.01),.255,.16,pi/2)],lambda p,n:hexc(CM) if n.z>.8 and abs(p.x)<.1 else hexc(0x74492a),8,(0,0))
    m.cil(.215,.215,.08,(0,.93,0),0x33190b,8,esc=(1,1,.72)); m.caixa((.09,.07,.03),(0,.93,.155),0xf2b632,bis=.01); m.cil(.12,.16,.1,(0,1.52,.02),0xf2c04a,7); m.cil(.1,0,.18,(0,1.44,.13),0xf2c04a,4,(pi+.2,0,0))
    m.ico(.155,(0,1.69,.01),PL,0,(.92,1.08,.98)); m.caixa((.05,.06,.06),(0,1.67,.165),0xb27a50,bis=.015); m.caixa((.17,.05,.04),(0,1.62,.145),0x4a2f1f,bis=.015); [m.ico(.018,(s*.06,1.72,.148),0x1d120c,0) for s in (-1,1)]; m.ico(.155,(0,1.71,-.03),0x4a2f1f,0,(1,1,.9))
    # chapéu de aba curva
    bm=bmesh.new(); n=14; A=[]
    for rr,y in ((.15,0),(.26,-.012),(.36,-.01)):
        A.append([bm.verts.new((cos(i/n*2*pi)*rr, y+(abs(cos(i/n*2*pi))**2)*(rr-.15)*.3, sin(i/n*2*pi)*rr*1.08)) for i in range(n)])
    for a,b in zip(A,A[1:]):
        for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    r=bmesh.ops.solidify(bm,geom=bm.faces[:],thickness=.02); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); m.bm(bm,0xd9b06a,(0,1.8,0))
    m.loft([((0,1.79,0),.165,.18,pi/2),((0,1.9,0),.15,.165,pi/2),((0,1.98,.0),.11,.14,pi/2)],0xdfb873,9); m.cil(.172,.168,.05,(0,1.825,0),0x5a2d14,9,esc=(1,1,1.09))
def _membro(m,an,c,n=7): m.loft([((0,y,z),r,r*k,pi/2) for (y,z,r,k) in an],c,n)
@modelo
def coxa(m): _membro(m,[(.04,0,.105,1.05),(-.2,.005,.095,1.05),(-.42,.01,.075,1.1)],0x44678f)
@modelo
def canela(m): _membro(m,[(.02,.01,.075,1.1),(-.12,0,.075,1.05)],0x3d5c80); _membro(m,[(-.08,0,.09,1.05),(-.3,0,.07,1.1),(-.38,.01,.07,1.1)],0x5a2d14); m.caixa((.13,.1,.28),(0,-.42,.05),0x4a2411,bis=.035); m.caixa((.12,.05,.08),(0,-.47,-.05),0x2a140a)
@modelo
def braco(m): _membro(m,[(.03,0,.075,1),(-.15,0,.066,1),(-.29,0,.055,1)],0xc0472a,6)
@modelo
def antebraco(m): _membro(m,[(.01,0,.056,1),(-.2,.01,.05,1),(-.24,.01,.054,1)],0xb43f24,6); m.ico(.058,(0,-.3,.015),0xb98355,0,(.85,1.15,1))
FE=0xb9c0c4
@modelo
def machado(m): m.cil(.022,.026,.8,(0,0,0),MD3,5); m.poli([(-.05,-.06),(.05,-.05),(.2,-.13),(.22,.13),(.05,.05),(-.05,.06)],-.02,.02,FE,(0,.34,0),(0,-pi/2,0))
@modelo
def picareta(m): m.cil(.022,.026,.85,(0,0,0),MD3,5); m.loft([((0,.3,-.42),.012,.012,0),((0,.39,-.18),.03,.035,.2),((0,.41,0),.04,.045,0),((0,.39,.18),.03,.035,-.2),((0,.3,.42),.012,.012,0)],FE,5)
@modelo
def enxada(m): m.cil(.02,.024,1.1,(0,0,0),MD3,5); m.caixa((.24,.22,.025),(0,.46,.13),FE,(1.2,0,0),.008)
@modelo
def balde(m): m.cil(.12,.17,.26,(0,-.14,.08),MD3,9); m.cil(.155,.155,.02,(0,-.03,.08),0x4aa0a5,9)
@modelo
def martelo(m): m.cil(.02,.022,.5,(0,0,0),MD3,5); m.caixa((.11,.12,.26),(0,.24,0),0x5c626a)
@modelo
def sela(m):
    m.caixa((.66,.07,.82),(0,1.545,.03),0xc0472a,bis=.02,topo=(.8,1)); [m.caixa((.05,.42,.7),(s*.345,1.36,.03),0xc0472a,(0,0,s*.12),.015) for s in (-1,1)]; [m.caixa((.052,.06,.7),(s*.37,1.2,.03),0xf2c04a,(0,0,s*.12),.01) for s in (-1,1)]
    m.caixa((.4,.12,.56),(0,1.62,0),0x6d3a1c,bis=.045); m.caixa((.36,.24,.09),(0,1.72,-.27),0x6d3a1c,(-.25,0,0),.035); m.cil(.05,.035,.16,(0,1.74,.26),0x4a2411,6); m.cil(.07,.07,.03,(0,1.83,.26),0x4a2411,7)
    for s in (-1,1): m.caixa((.09,.36,.3),(s*.36,1.33,-.42),0x7a4b2b,(0,0,s*.1),.03); m.caixa((.03,.45,.06),(s*.4,1.2,.05),0x4a2411,bis=.005); m.caixa((.1,.03,.14),(s*.42,.96,.05),0x4a4e55,bis=.005)
    m.cil(.13,.13,.55,(0,1.75,-.45),0x3f7c86,8,(0,0,pi/2))

# ---------------- sombra assada (AO) e saída ----------------
def dirs(n=26):
    o=[]
    for i in range(n): y=1-(i+.5)/n; r=math.sqrt(max(0,1-y*y)); a=i*2.399963; o.append(V((cos(a)*r,y,sin(a)*r)))
    return o
D=dirs()
SEM={'capim','flor','nuvem','milho','estaca'}; SOLO={'boi','boiperna','corpo','coxa','canela','braco','antebraco','machado','picareta','enxada','balde','martelo','sela','nuvem','porteira','porteirinha'}
out={}
tot=0
for k,m in M.items():
    vs=[];fs=[]
    for a,b,c,_ in m.t: i=len(vs); vs+=[a,b,c]; fs.append((i,i+1,i+2))
    if k not in SOLO: i=len(vs); vs+=[V((-40,-.02,-40)),V((40,-.02,-40)),V((40,-.02,40)),V((-40,-.02,40))]; fs+=[(i,i+1,i+2),(i,i+2,i+3)]
    bvh=BVHTree.FromPolygons(vs,fs); P=[];C=[]
    for a,b,c,col in m.t:
        n=(b-a).cross(c-a)
        if n.length<1e-7: continue
        n.normalize(); ce=(a+b+c)/3; ao=1
        if k not in SEM:
            q=n.to_track_quat('Y','X') if abs(n.y)<.999 else None; hit=0
            for d in D:
                dd=(q@d) if q else (d if n.y>0 else -d)
                h=bvh.ray_cast(ce+n*.012,dd,2.2)
                if h[0] is not None: hit+=1-h[3]/2.2*.7
            ao=1-min(.72,hit/len(D)*.95)*(.35 if k in ('corpo','boi') else 1)
        cc=[x*ao for x in col]; cc=[cc[0]*(1+.06*(1-ao)),cc[1],min(1,cc[2]*(1+.14*(1-ao)))]   # sombra levemente azulada
        for p in (a,b,c): P+=[p.x,p.y,p.z]
        C+=[max(0,min(255,round(x*255))) for x in cc]
    P=np.array(P,dtype=np.float32); e=float(np.abs(P).max())/32767; Q=np.round(P/e).astype(np.int16)
    out[k]={'e':e,'p':base64.b64encode(Q.tobytes()).decode(),'c':base64.b64encode(np.array(C,dtype=np.uint8).tobytes()).decode()}
    n=len(C)//3; tot+=n; print(k,n,end=' | ')
print('\nTOTAL',tot)

# ---------------- cavalo: reduz a malha com ossos e pinta por face ----------------
if '--semcavalo' not in sys.argv:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath='/home/claude/blender/glb/cavalo_qm.glb')
    for o in list(bpy.data.objects):
        if o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
    for nome,rat in (('cavalo_malha',.105),('crina',.4)):
        o=bpy.data.objects[nome]; bpy.context.view_layer.objects.active=o; [x.select_set(x==o) for x in bpy.data.objects]
        o.shape_key_clear() if o.data.shape_keys else None
        bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0005); bm.to_mesh(o.data); bm.free()
        arm=[x for x in o.modifiers if x.type=='ARMATURE'][0]; ob=arm.object; o.modifiers.remove(arm); md=o.modifiers.new('d','DECIMATE'); md.ratio=rat
        dg=bpy.context.evaluated_depsgraph_get(); dg.update(); novo=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg); o.modifiers.clear(); o.data=novo; x=o.modifiers.new('a','ARMATURE'); x.object=ob
        me=o.data
        for a in list(me.color_attributes): me.color_attributes.remove(a)
        while me.uv_layers: me.uv_layers.remove(me.uv_layers[0])
        me.materials.clear(); mt=bpy.data.materials.new('pelo'); me.materials.append(mt)
        at=me.color_attributes.new('Col','BYTE_COLOR','CORNER'); mw=o.matrix_world
        for f in me.polygons:
            c=mw@f.center; n=f.normal
            if nome=='crina': col=mix(hexc(0x3a2116),hexc(0x5a3523),R.random())
            else:
                col=mix(hexc(0x8a4623),hexc(0xc47a42),max(0,min(1,n.z*.5+.5)))
                if c.z<.42: col=hexc(0xf2e8d8)
                if c.z<.12: col=hexc(0x3a2a22)
                if c.x>1.05 and c.z>1.2 and abs(c.y)<.045 and n.x>.2: col=hexc(0xf2e8d8)
                if c.x>1.36: col=hexc(0x5b3427)
                k=.95+R.random()*.1; col=tuple(min(1,x*k) for x in col)
            for li in f.loop_indices: at.data[li].color_srgb=(*col,1)
        print(nome,len(me.polygons),[round(v,2) for v in o.dimensions])
    bpy.ops.export_scene.gltf(filepath='/home/claude/lida/arte/cavalo_lp.glb',export_format='GLB',export_animations=False,export_vertex_color='ACTIVE',export_all_vertex_colors=True,export_normals=False)
    out['_cavalo']=base64.b64encode(open('/home/claude/lida/arte/cavalo_lp.glb','rb').read()).decode()
json.dump(out,open('/home/claude/lida/arte.json','w'),separators=(',',':'))
import os; print(os.path.getsize('/home/claude/lida/arte.json')//1024,'KB')
