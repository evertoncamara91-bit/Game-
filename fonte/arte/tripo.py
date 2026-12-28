"""Traz um modelo pronto (GLB do Tripo3D ou de outro lugar) para o jogo, no jeito low poly daqui.
Uso: python3 fonte/arte/tripo.py modelo.glb nome --altura 1.2 [--tri 2500] [--giro 0] [--cores 20] [--passa]
  --altura  tamanho em metros do chão ao topo (--largura mede pelo lado maior)
  --giro    graus para virar a frente   --passa  o personagem atravessa (sem isso, é sólido)
Grava fonte/arte/externos/x_nome.json. Depois: pôr no fonte/objetos.json, rodar dieta.mjs e gera.py."""
import bpy,sys,json,base64,argparse,math,os,random
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
A=argparse.ArgumentParser();A.add_argument('glb');A.add_argument('nome');A.add_argument('--altura',type=float);A.add_argument('--largura',type=float);A.add_argument('--tri',type=int,default=2500);A.add_argument('--giro',type=float,default=0);A.add_argument('--cores',type=int,default=20);A.add_argument('--passa',action='store_true')
a=A.parse_args();assert a.altura or a.largura,'diga --altura ou --largura em metros';random.seed(3)
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=os.path.abspath(a.glb))
dg=bpy.context.evaluated_depsgraph_get();V=[];F=[];UV=[];MT=[];VC=[];mats=[]
def srgb(c):c=np.clip(c,0,1);return np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
def material(m):
    base=np.array([.7,.7,.7]);img=None
    if m and m.node_tree:
        b=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
        if b:
            s=b.inputs['Base Color'];base=srgb(np.array(s.default_value[:3]));fila=[l.from_node for l in s.links];visto=set()
            while fila:
                n=fila.pop(0)
                if n in visto:continue
                visto.add(n)
                if n.type=='TEX_IMAGE' and n.image:
                    w,h=n.image.size;img=np.empty(w*h*4,np.float32);n.image.pixels.foreach_get(img);img=img.reshape(h,w,4)[:,:,:3].copy();break
                fila+=[l.from_node for i in n.inputs for l in i.links]
    return base,img
for o in [o for o in bpy.context.scene.objects if o.type=='MESH' and not o.hide_get()]:
    if o.name.startswith('Icosphere') and any(x.type=='ARMATURE' for x in bpy.data.objects):continue
    me=o.evaluated_get(dg).to_mesh();me.calc_loop_triangles();M=o.matrix_world;v0=len(V);m0=len(mats);V+=[M@v.co for v in me.vertices];mats+=[material(s.material) for s in o.material_slots] or [material(None)]
    uv=me.uv_layers.active;vc=me.color_attributes.active_color
    for t in me.loop_triangles:
        F.append([v0+i for i in t.vertices]);UV.append([tuple(uv.data[l].uv) for l in t.loops] if uv else None);MT.append(m0+min(t.material_index,max(0,len(o.material_slots)-1)))
        VC.append(np.mean([srgb(np.array((vc.data[l] if vc.domain=='CORNER' else vc.data[t.vertices[i]]).color[:3])) for i,l in enumerate(t.loops)],0) if vc else None)
assert F,'esse arquivo não tem modelo dentro'
P=np.array(V);lo,hi=P.min(0),P.max(0);e=a.altura/(hi[2]-lo[2]) if a.altura else a.largura/max(hi[0]-lo[0],hi[1]-lo[1])
g=math.radians(a.giro);P=(P-[(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]])*e;P=np.stack([P[:,0]*math.cos(g)-P[:,1]*math.sin(g),P[:,0]*math.sin(g)+P[:,1]*math.cos(g),P[:,2]],1);V=[Vector(p) for p in P];orig=BVHTree.FromPolygons(V,F)
# --- menos triângulos
me=bpy.data.meshes.new('m');me.from_pydata(V,[],F);ob=bpy.data.objects.new('m',me);bpy.context.collection.objects.link(ob);bpy.context.view_layer.objects.active=ob
w=ob.modifiers.new('w','WELD');w.merge_threshold=float(np.ptp(P,0).max())*.0006
n0=len(F);alvo=int(a.tri*.65) if n0>a.tri else n0
if n0>alvo:d=ob.modifiers.new('d','DECIMATE');d.ratio=min(1,alvo/n0)
m2=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();m2.calc_loop_triangles()
T=[[v.co.copy() for v in (m2.vertices[i] for i in t.vertices)] for t in m2.loop_triangles]
if len(T)>a.tri*.8:
    d.ratio*=alvo/len(T);m2=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();m2.calc_loop_triangles();T=[[m2.vertices[i].co.copy() for i in t.vertices] for t in m2.loop_triangles]
# --- cor de cada triângulo, lida do desenho original
def cor(p):
    q,_,i,_=orig.find_nearest(p)
    base,img=mats[MT[i]]
    if img is None or UV[i] is None:return VC[i] if VC[i] is not None else base
    x,y,z=[V[k] for k in F[i]];v0=y-x;v1=z-x;v2=q-x;d00=v0@v0;d01=v0@v1;d11=v1@v1;d20=v2@v0;d21=v2@v1;D=d00*d11-d01*d01 or 1e-12;b=(d11*d20-d01*d21)/D;c=(d00*d21-d01*d20)/D;u=1-b-c
    s=u*UV[i][0][0]+b*UV[i][1][0]+c*UV[i][2][0];t=u*UV[i][0][1]+b*UV[i][1][1]+c*UV[i][2][1];h,w=img.shape[:2];return img[int((t%1)*h)%h,int((s%1)*w)%w]
BA=[(1/3,1/3,1/3),(.8,.1,.1),(.1,.8,.1),(.1,.1,.8),(.45,.45,.1),(.1,.45,.45),(.45,.1,.45)]
def le(t):S=np.array([cor(t[0]*x+t[1]*y+t[2]*z) for x,y,z in BA]);return np.median(S,0),float(S.std(0).max())*((t[1]-t[0]).cross(t[2]-t[0]).length)**.5
L=[(t,)+le(t) for t in T if (t[1]-t[0]).cross(t[2]-t[0]).length>1e-9]
# onde a cor muda dentro do triângulo, divide: assim faixas, pregos e janelas não somem
while len(L)+3<=a.tri:
    i=max(range(len(L)),key=lambda k:L[k][2])
    if L[i][2]<.004:break
    t=L.pop(i)[0];x,y,z=t;m=[(x+y)/2,(y+z)/2,(z+x)/2]
    for q in ([x,m[0],m[2]],[m[0],y,m[1]],[m[2],m[1],z],[m[0],m[1],m[2]]):L.append((q,)+le(q))
C=np.array([l[1] for l in L]);T=[l[0] for l in L]
# poucas cores, chapadas, um pouco mais vivas
k=min(a.cores,len(np.unique(C.round(2),axis=0)));K=C[np.random.default_rng(1).choice(len(C),1)]
while len(K)<k:K=np.vstack([K,C[np.argmax(((C[:,None]-K[None])**2).sum(2).min(1))]])
for _ in range(20):
    I=((C[:,None]-K[None])**2).sum(2).argmin(1)
    K=np.array([C[I==j].mean(0) if (I==j).any() else K[j] for j in range(len(K))])
C=K[((C[:,None]-K[None])**2).sum(2).argmin(1)];y=C@[.3,.59,.11];C=np.clip(y[:,None]+(C-y[:,None])*1.12,0,1)
# --- sombra dos cantos, como nos modelos do jogo
tv=[v for t in T for v in t]+[Vector((-50,-50,-.01)),Vector((50,-50,-.01)),Vector((0,80,-.01))];bv=BVHTree.FromPolygons(tv,[(i*3,i*3+1,i*3+2) for i in range(len(tv)//3)]);D_=[]
for i in range(48):z=1-(i+.5)/24;r=math.sqrt(1-z*z);f=i*2.399963;D_.append(Vector((r*math.cos(f),r*math.sin(f),z)))
al=max(np.ptp(P,0))*.35
for i,t in enumerate(T):
    n=(t[1]-t[0]).cross(t[2]-t[0]).normalized();c=(t[0]+t[1]+t[2])/3+n*.004;h=s=0
    for d in D_:
        k=d.dot(n)
        if k>.05:
            s+=k;q=bv.ray_cast(c,d,al)
            if q[0] is not None:h+=k*(1-q[3]/al)
    C[i]*=1-.6*(h/s if s else 0)
nome=('xp_' if a.passa else 'x_')+a.nome;p=np.array([[v.x,v.z,-v.y] for t in T for v in t]);esc=float(np.abs(p).max())/32000
RA=os.path.dirname(os.path.abspath(__file__))+'/externos/';json.dump({'e':esc,'p':base64.b64encode((p/esc).round().astype('<i2').tobytes()).decode(),'c':base64.b64encode((C*255).round().astype('u1').tobytes()).decode()},open(RA+nome+'.json','w'),separators=(',',':'))
t=np.ptp(p,0);print(f'{nome}: {n0} -> {len(T)} triângulos, {t[0]:.2f} x {t[1]:.2f} (altura) x {t[2]:.2f} m, {os.path.getsize(RA+nome+".json")//1024} KB')
