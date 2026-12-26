import bpy,pickle,math
D=pickle.load(open('malha.pkl','rb'));P=pickle.load(open('pv.pkl','rb'))
bpy.ops.wm.read_factory_settings(use_empty=True)
ad=bpy.data.armatures.new('cavalo');ar=bpy.data.objects.new('cavalo',ad);bpy.context.scene.collection.objects.link(ar);bpy.context.view_layer.objects.active=ar;bpy.ops.object.mode_set(mode='EDIT')
B={}
def osso(n,h,t,pai=None):
    b=ad.edit_bones.new(n);b.head=h;b.tail=t;b.parent=B.get(pai);B[n]=b
osso('corpo',(0,0,1.7),(.6,0,1.75));osso('garupa',(-.1,0,1.7),(-.7,0,1.75),'corpo');osso('cabeca',(.72,0,1.95),(.85,0,2.5),'corpo');osso('pescoco',(.85,0,2.5),(1.02,0,3.05),'cabeca');osso('cranio',(1.02,0,3.05),(1.6,0,2.9),'pescoco')
osso('cauda',(-.74,0,2.0),(-1.05,0,1.4),'garupa');osso('cauda2',(-1.05,0,1.4),(-1.15,0,.7),'cauda')
for l,s in (('L',1),('R',-1)):
    for f,x,zj,zc,pai in (('F',P['xF'],P['zF'],P['zf'],'corpo'),('H',P['xH'],P['zH'],P['zh'],'garupa')):
        q=f+l;osso('perna_%s_cima'%q,(x+(.0 if f=='F' else .14),s*.27,1.45),(x,s*.27,zj),pai);osso('perna_%s_baixo'%q,(x,s*.27,zj),(x,s*.27,zc),'perna_%s_cima'%q);osso('casco_'+q,(x,s*.27,zc),(x+.05,s*.27,0),'perna_%s_baixo'%q)
bpy.ops.object.mode_set(mode='OBJECT')
sr=lambda x:x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
v=[];w=[];c=[]
for p,T,col,e,W in D:
    for t,k in zip(T,W): v+=t;w+=k;c+=[col]*3
me=bpy.data.meshes.new('Cavalo');me.from_pydata(v,[],[(i,i+1,i+2) for i in range(0,len(v),3)]);o=bpy.data.objects.new('Cavalo',me);bpy.context.scene.collection.objects.link(o);o.parent=ar
ca=me.color_attributes.new('Color','FLOAT_COLOR','CORNER')
for i,l in enumerate(me.loops):ca.data[i].color=(*[sr(x) for x in c[l.vertex_index]],1)
for i,k in enumerate(w):
    for b,q in k.items():(o.vertex_groups.get(b) or o.vertex_groups.new(name=b)).add([i],q,'REPLACE')
m=o.modifiers.new('a','ARMATURE');m.object=ar;mt=bpy.data.materials.new('facetas');mt.use_nodes=True;nt=mt.node_tree;bs=nt.nodes['Principled BSDF'];bs.inputs['Roughness'].default_value=.85;at=nt.nodes.new('ShaderNodeVertexColor');at.layer_name='Color';nt.links.new(at.outputs[0],bs.inputs['Base Color']);me.materials.append(mt)
[x.select_set(True) for x in (o,ar)]
bpy.ops.export_scene.gltf(filepath='cavalo.glb',export_format='GLB',use_selection=True,export_animations=False,export_vertex_color='ACTIVE',export_all_vertex_colors=True);bpy.ops.wm.save_as_mainfile(filepath='/home/claude/cavalo3d/cavalo.blend');print('ok',len(v)//3)
