import json
I=[];AZ,VM,BR,CZ=0,5,10,11
def p(t,x,z,r=0,**k):I.append(dict(t=t,x=x,z=z,r=r%4,**k))
G=lambda c,w,k='passagem',h=3.1:dict(k=k,c=c,w=w,h=h)
def parede(x,z,r,l,fa,fb,ab=(),h=6.6):p('parede',x,z,r,l=l,p=.44,h=h,c=0,fa=fa,fb=fb,ab=list(ab))
def madeira(x,z,r,l,h=3,ab=()):p('madeira',x,z,r,l=l,p=.16,h=h,ab=list(ab))
def cx(x,z,l=1.3,q=1.3,h=2.25,t='caixa'):p(t,x,z,l=l,p=q,h=h)
p('piscina',0,0,3,l=13,p=21,ra=1,rb=1.75,c=0);p('trampolim',-.25,10.25,3);p('azul',0,-22.5,0);p('vermelha',0,22.5,2)
for s,c in((-1,AZ),(1,VM)):
    r=0 if s>0 else 2 # a ala vermelha e a azul sao a mesma, girada meia volta
    team=dict(c=c,at=1.5);pool=dict(c=CZ,at=1.5)
    # para +z: face fa olha -z (piscina), fb olha a ala; girando meia volta continua valendo
    parede(0,13.5*s,r,30,pool,team,[G(-11,3),G(2.5,3.5),G(11.5,2.5)])
    # vestiarios: duas divisorias do lado e uma no fundo
    parede(-6.5*s,16.5*s,1,5.5,team,team,[G(0,1.25,'porta',2.4)])
    parede(6.5*s,21.75*s,1,7.5,team,team,[G(1.5*s,2.5)])
    parede(-11.25*s,19.25*s,0,7.5,team,team,[G(2*s,2.5)])
    madeira(10.75*s,18.25*s,0,4,3);madeira(-12*s,22.75*s,1,3,3)
    p('banco',12*s,24.75*s,r,e=1);p('banco',-9*s,24.75*s,r,e=1);p('arsenal',3.75*s,25*s,r+2,e=1);p('banco',-13.75*s,16.25*s,1 if s>0 else 3,e=1)
    cx(1*s,18*s);cx(2.25*s,18*s,1.25,1.25,1.25,'caixam');cx(-3.5*s,21*s,1.75,1,.75,'caixab')
    p('barril',-14.25*s,20.25*s,e=1);p('barril',14.25*s,14.5*s,e=1)
    p('lampiao',-14*s,24.75*s,r,e=1);p('lampiao',7.5*s,14.5*s,r,e=1);p('bandeiras',0,24.5*s,0,e=1.5,y=5)
# volta da piscina: cobertura baixa e alta, sem espelhar
cx(-10,-8.5);cx(-10,-7.25,1.25,1.25,1.25,'caixam');cx(10.25,8.25);cx(10.25,7,1.25,1.25,1.25,'caixam')
cx(-12.5,3,1.75,1,.75,'caixab');cx(12,-10,1.75,1,.75,'caixab');cx(8.75,-3,.6,.6,.6,'cubo')
for x,z in((-8.75,-12),(8.75,-12),(-8.75,12),(8.75,12)):p('coluna',x,z)
# recanto do lado, com um tablado para subir, e um dente do outro lado
p('anexo',17.5,1.5,l=5,p=9);p('tablado',18.25,3.75,l=3.5,p=3.5,h=.75);p('rampa',15.5,3.75,l=2,p=1.5,h=.75)
parede(15,1.5,1,9,dict(c=CZ,at=1.5),dict(c=CZ,at=1.5),[G(-2.25,3),G(2.75,2.5)])
p('dente',-14,-1,l=2,p=5);p('ancora',-12.75,-1,1,e=1,y=1.75)
for x,z in((-3.5,-6.5),(3,-4),(-2,-1)):p('molotov',x,z,2,e=2)
# janelas de fora
for x,r,Z in((-15,1,(-22.25,-16,-9.5,6,11,16,22.25)),(15,3,(-22.25,-16,-9,-5,9,16,22.25)),(20,3,(1.5,))):
    for z in Z:p('janelao',x,z,r,l=3.5,h=2.5,y=3)
W={'px':dict(c=CZ),'nx':dict(c=CZ),'pz':dict(c=VM),'nz':dict(c=AZ)}
json.dump(dict(x=30,z=51,h=6.6,j=1,i=I,c=0,ox=0,oz=0,w=W),open('/tmp/planta2.json','w'),separators=(',',':'));print(len(I))
