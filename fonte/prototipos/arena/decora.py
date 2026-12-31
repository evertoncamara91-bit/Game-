import json,copy
O=json.load(open('/tmp/m1.json'));P=copy.deepcopy(O);D=[]
def d(t,x,z,r=0,**k):D.append(dict(t=t,x=x,z=z,r=r,**k))
def w(t,x,z,r,y,e=1,**k):d(t,x,z,r,e=e,y=y,**k)
AZ,TU,VM=0,1,5
# ---- salao da piscina. parede do lado azul (com a proa) e do lado vermelho (com a ancora)
S,N=-14.28,3.53
w('timao',-5.4,S,0,3.0,1.1);w('remos',4.3,S,0,3.1);w('boia',5.9,S,0,2.4,c=VM);w('boia',-6.9,S,0,2.4,c=VM)
w('painel',-4.6,N,2,3.0,.95,c=TU);w('rede',4.9,N,2,3.6,1.1);w('boia',2.25,N,2,2.6,c=VM);w('timao',-1.9+4.35,N,2,4.3,.8) if 0 else None
d('corda',4.4,-13.5,1,e=1);d('corda',-1.9,2.95,0,e=1);d('vaso',5.9,-13.75,0,e=1.1);d('vaso',5.6,3.0,0,e=1.1);d('vaso',-6.9,3.0,0,e=1.1)
W=-10.53
w('toalhas',W,-7.6,1,2.3,c=TU);w('remos',W,-5.15,1,3.6,1.1);w('toalhas',W,-2.7,1,2.3,c=VM)
d('cadeira',-9.35,-7.9,3,e=1,c=VM);d('cadeira',-9.35,-6.8,3,e=1,c=TU);d('cadeira',-9.35,-3.6,3,e=1,c=TU);d('cadeira',-9.35,-2.5,3,e=1,c=VM)
E_=9.25
w('boia',E_,-9.3,3,2.2,c=VM);w('toalhas',E_,-11.6,3,2.3,c=TU);w('cartaz',E_,-7.4,3,2.1,1.3);w('boia',E_,-.6,3,2.2,c=VM);w('cartaz',E_,1.1,3,2.1,1.3)
d('vaso',8.75,-7.3,0,e=1);d('vaso',8.75,-2.0,0,e=1)
# borda da piscina grande
D.append(dict(t='piso',x=-.5,z=-5.25,r=0,l=14.5,p=13,c=TU,d=7))
# ---- sala da piscina pequena
R=18.25
w('painel',R,-4.6,3,3.1,.95,c=TU);w('timao',R,1.0,3,3.0,.9) if 0 else None
w('rede',12.0,-14.05,0,3.2,.95);w('boia',17.4,-14.05,0,2.3,c=VM);w('toalhas',9.69,-9.5,1,2.3,c=AZ);w('remos',12.2,2.5,2,2.9) if 0 else None
w('remos',14.6,2.5,2,2.9);w('boia',16.6,2.5,2,2.4,c=VM);w('cartaz',12.6,2.5,2,2.2,1.3)
d('cadeira',17.35,-2.9,1,e=1,c=VM);d('cadeira',17.35,-1.8,1,e=1,c=TU);d('vaso',17.7,-13.5,0,e=1.1);d('vaso',17.7,1.95,0,e=1.1);d('vaso',10.2,-13.5,0,e=1);d('corda',10.3,1.9,0,e=1)
d('lustre',14.6,-.6,0,e=1,y=4.2)
# ---- as duas salas de largada, uma espelhando a outra
for c,zp,rp,zo,ro,zc,b in((AZ,-17.72,2,-23.5,0,-20.6,0),(VM,6.97,0,12.5,2,9.75,1)):
    w('painel',0,zo,ro,2.9,1.05,c=c);w('timao',-9.4,zo,ro,3.5,.9) if 0 else None
    w('remos',-4.1 if b else -4.0,zo,ro,3.0);w('remos',4.0,zo,ro,3.0)
    w('boia',8.6,zo,ro,2.4,c=c);w('rede',-12.9 if 0 else -8.9,zo,ro,3.9,1.0)
    for x in(-7.2,-2.9,1.75,5.2):w('cartaz' if x in(-2.9,1.75) else 'toalhas',x,zp,rp,2.2 if x in(-2.9,1.75) else 2.4,1.3 if x in(-2.9,1.75) else 1,**({} if x in(-2.9,1.75) else dict(c=c)))
    w('timao',.25 if b else .3,zp,rp,4.0,1.0)
    d('lustre',-5.5,zc,0,e=1,y=4.4);d('lustre',5.5,zc,0,e=1,y=4.4)
    d('arsenal',-9.0,zo+(.62 if not b else -.62),ro,e=1)
    d('vaso',-14.2,zp+(-.6 if not b else .6),0,e=1.1);d('corda',-13.2,zo+(.6 if not b else -.6),0,e=1);d('vaso',11.2,zp+(-.6 if not b else .6),0,e=1)
    D.append(dict(t='piso',x=0,z=zc,r=0,l=7,p=3,c=c,d=2))
# o lado vermelho ainda nao tinha banco, bandeirinha nem barril
d('banco',-6.25,12,2,e=1);d('banco',5.25,12,2,e=1);w('bandeiras',0,12.45,2,5.25,1.5);d('barril',-14.2,11.6,0,e=1)
# ---- corredor de tras e corredores dos times
w('rede',-14.75,-2.4,1,3.1,1);w('boia',-14.75,1.2,1,2.4,c=VM);w('remos',-14.75,-12.8,1,3.0);d('barril',-14.25,-3.9,0,e=1);d('barril',-14.25,-8.6,0,e=1);w('cartaz',-14.75,4.6,1,2.1,1.3);w('cartaz',-14.75,-16.6,1,2.1,1.3) if 0 else None
# ---- cor do azulejo: piscina turquesa, ala azul azul, ala vermelha vermelha. Nenhuma medida muda
def face(q,k,**v):q[k]={**q.get(k,{}),**v}
for i in P['i']:
    if i['t']!='parede':continue
    x,z,r=i['x'],i['z'],i['r'];lado=lambda s:'red' if s>3.75 else 'blue' if s<-14.5 else 'pool'
    for k,s in(('fa',-1),('fb',1)):
        dx,dz=[(0,1),(1,0),(0,-1),(-1,0)][r];X,Z=x+dx*s*.5,z+dz*s*.5
        q=dict(red=dict(c=VM,d=3),blue=dict(c=AZ,d=3),pool=dict(c=TU,d=2))[lado(Z)];face(i,k,**q)
P['w']={**P.get('w',{}),'nz':{'c':AZ,'d':3},'pz':{'c':VM,'d':3},'nx':{'c':TU,'d':2},'px0':{'c':AZ,'d':3},'px1':{'c':VM,'d':3}}
for i in P['i']:
    if i['t']=='anexo':i['w']={k:{'c':TU,'d':2} for k in('px','nz','pz','nx')}
# confere: nada do dono saiu do lugar
for a,b in zip(O['i'],P['i']):assert all(b.get(k)==v for k,v in a.items()),(a,b)
for k in O:assert P[k]==O[k] or k=='i'
P['i']+=D;ORIG=len(O['i'])
for i in P['i'][ORIG:]:
    for k,v in list(i.items()):
        if isinstance(v,float):i[k]=round(v,3)
json.dump(P,open('/tmp/m3.json','w'),separators=(',',':'));print(len(O['i']),len(D))
# caixas que barram: longe de portas e largadas
PAS=[(-8.875,-14.5),(8.095,-14.5),(9.09,3.75),(-8.86,3.75),(8.5,-17.5),(8.095,6.75)]
for i in D:
    if i['t'] in('vaso','barril','arsenal','banco'):
        for x,z in PAS:
            if abs(i['x']-x)<1.7 and abs(i['z']-z)<1.6:print('perto da passagem',i,x,z)
