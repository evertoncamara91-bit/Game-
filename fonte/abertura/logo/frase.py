import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter as gf,map_coordinates,distance_transform_edt as edt,binary_dilation as dil
im=Image.open('/mnt/user-data/uploads/d628ca19-image.jpg').convert('RGB');A=np.array(im).astype(float);h,w=A.shape[:2];print(w,h)
s=w/1344;bg=np.median(A[int(690*s):int(740*s),int(300*s):int(1000*s)].reshape(-1,3),0);print(bg)
# tira a frase antiga: só os pixels claros da faixa, trocados por fundo de verdade
Y0,Y1,X0,X1=[int(v*s) for v in(588,662,318,1036)]
lum=A.sum(2);m=np.zeros((h,w),bool);z=lum[Y0:Y1,X0:X1]>bg.sum()+36
from scipy.ndimage import label
lb,n=label(dil(z,iterations=int(2*s)));
for i in range(1,n+1):
    ys,xs=np.where(lb==i)
    if ys.min()>1 or xs.min()>600*s:m[ys+Y0,xs+X0]=1   # o que encosta no topo é ponta do G, fica
m=dil(m,iterations=int(4*s));caveira=(slice(int(585*s),int(658*s)),slice(int(970*s),int(1032*s)));SK=A[caveira].copy()
sh=int(74*s);P=np.roll(A,-sh,0);a=gf(m.astype(float),1.2*s)[...,None].clip(0,1);a=np.where(m[...,None],1,a);A=A*(1-a)+P*a
G={'P':[[(-8,-6),(10,2),(40,0),(56,20),(54,40),(38,58),(23,62),(23,84),(27,110),(8,92),(5,86),(5,12)],[(23,18),(33,17),(39,28),(35,40),(23,44)]],
'R':[[(-8,-6),(10,2),(40,0),(55,18),(53,38),(41,53),(68,112),(42,94),(27,62),(23,62),(23,88),(-2,108),(5,86),(5,12)],[(23,18),(33,17),(38,27),(34,39),(23,43)]],
'C':[[(56,-8),(51,31),(40,18),(30,18),(20,33),(20,64),(31,82),(42,78),(57,58),(51,92),(32,104),(14,92),(2,66),(2,32),(14,8),(30,-3),(41,3)]],
'T':[[(-10,-8),(4,2),(52,2),(66,-10),(59,28),(50,18),(38,18),(37,84),(28,114),(20,84),(20,18),(7,18),(-3,28)]],
'U':[[(-8,-8),(21,1),(20,68),(30,82),(40,68),(40,3),(66,-12),(57,10),(57,72),(47,92),(30,110),(13,92),(4,72),(4,8)]],
'D':[[(-10,-8),(8,0),(34,0),(54,20),(58,50),(50,80),(32,98),(12,98),(-10,112),(4,88),(4,10)],[(21,18),(30,18),(40,34),(42,52),(36,72),(28,80),(21,80)]],
'O':[[(30,-10),(48,8),(59,32),(59,66),(47,92),(30,110),(13,92),(1,66),(1,32),(12,8)],[(30,18),(40,34),(42,52),(38,70),(30,82),(21,70),(18,50),(21,32)]],
'M':[[(-10,-8),(17,0),(39,46),(60,2),(88,-12),(76,10),(77,88),(88,112),(58,92),(59,42),(39,80),(19,42),(20,90),(-8,110),(4,86),(4,8)]],
'N':[[(-10,-8),(18,0),(44,56),(44,12),(68,-12),(60,10),(60,112),(46,92),(20,42),(20,88),(-8,110),(4,84),(4,8)]],
'S':[[(57,-8),(51,28),(40,16),(28,16),(20,26),(24,36),(46,50),(57,66),(52,86),(36,101),(17,98),(-2,110),(3,70),(14,82),(28,84),(38,76),(36,66),(12,50),(2,32),(8,12),(24,-1),(40,3)]],
'B':[[(-10,-8),(8,0),(38,0),(52,16),(50,34),(42,47),(57,62),(56,80),(40,100),(10,98),(-10,112),(4,88),(4,10)],[(21,16),(32,16),(36,26),(30,38),(21,38)],[(21,55),(32,55),(40,66),(38,78),(30,84),(21,84)]],
'E':[[(-10,-8),(44,1),(62,-12),(54,24),(45,17),(21,17),(21,40),(35,40),(48,30),(43,64),(35,57),(21,57),(21,82),(42,84),(62,66),(53,100),(8,98),(-10,112),(4,88),(4,10)]],
'A':[[(16,-14),(41,-2),(60,86),(78,112),(44,94),(41,73),(22,73),(18,92),(-10,112),(4,86),(24,10)],[(31,30),(37,57),(26,57)]],
',':[[(0,82),(17,80),(15,102),(-8,130),(3,103)]],'.':[[(8,78),(20,91),(8,107),(-4,91)]]}
G['Ç']=[G['C'][0]];CED=[(27,103),(39,102),(35,113),(45,119),(22,142),(30,122),(22,116)]
AD=dict(P=54,R=62,C=58,T=60,U=64,D=62,O=63,M=86,N=69,S=60,B=61,E=57,A=66);AD['Ç']=58;AD[',']=20;AD['.']=22;AD[' ']=42;AD={c:v+(0 if c==' ' else 13) for c,v in AD.items()}
Q=6;T='PERCA TUDO, MENOS A CABEÇA.';H=36*s;k=H/100*Q;r=np.random.default_rng(3)
larg=sum(AD[c] for c in T)*k;pad=60*Q;Wq,Hq=int(larg+pad*2),int(H*Q*1.7+pad*2);Wq+=-Wq%Q;Hq+=-Hq%Q
M=Image.new('L',(Wq,Hq));d=ImageDraw.Draw(M);x=pad
for i,c in enumerate(T):
    if c!=' ':
        e=1.0+r.uniform(-.05,.05)+(.16 if i==0 else 0);an=r.uniform(-.035,.035);dy=r.uniform(-3,3)
        tr=lambda P:[(x+((a+r.uniform(-1.2,1.2)-30)*np.cos(an)-(b-100)*np.sin(an))*k*e+30*k,pad+k*(108+dy)+((a-30)*np.sin(an)+(b+r.uniform(-1.2,1.2)-100)*np.cos(an))*k*e) for a,b in P]
        g=G[c];d.polygon(tr(g[0]),fill=255);[d.polygon(tr(o),fill=0) for o in g[1:]]
        if c=='Ç':d.polygon(tr(CED),fill=255)
    x+=AD[c]*k
Mq=np.array(M)/255.;ru=lambda q,sd:(lambda n:(n-n.mean())/n.std())(gf(np.random.default_rng(sd).normal(size=(Hq,Wq)),q))
yy,xx=np.mgrid[:Hq,:Wq].astype(float);u=s*Q
Mq=map_coordinates(Mq,[yy+ru(2.2*u,1)*.38*u+ru(.5*u,2)*.16*u,xx+ru(2.2*u,3)*.38*u+ru(.5*u,4)*.16*u],order=1);b=Mq>.5
def risco(ang,sd,f,l):
    n=np.random.default_rng(sd).normal(size=(Hq*2,Wq+Hq*2));n=gf(n,(f,l));n=(n-n.mean())/n.std();R=np.array(Image.fromarray(n.astype('f')).rotate(ang,Image.BILINEAR));return R[Hq//2:Hq//2+Hq,Hq:Hq+Wq]
st=risco(48,5,.42*u,7*u);gr=ru(.38*u,6)
D=edt(~b);ow=(2.2+.4*ru(3*u,7)+.35*ru(.5*u,8))*u;con=gf((D<ow).astype(float),.35*u)
I=edt(b)/u;vaz=1/(1+np.exp(-(st*1.05+gr*.55+1.95+np.clip(I-1.2,-1,1)*.5)*3.2)) # buraquinhos do giz mostram o papel marrom
fil=gf(b.astype(float),.3*u);cor=np.array([243,237,222.]);som=np.array([214,204,182.]);kk=np.clip(ru(3*u,11)*.25+st*.18+.2,0,1)[...,None]
C=np.zeros((Hq,Wq,3))+np.array([20,30,66.]);al=con*.96
C=C*(1-fil[...,None])+bg*fil[...,None];cr=cor*(1-kk)+som*kk;f2=(fil*vaz)[...,None];C=C*(1-f2)+cr*f2;al=np.maximum(al,fil)
red=lambda a:a.reshape(Hq//Q,Q,Wq//Q,Q,-1).mean((1,3));al_=red(al[...,None]);C_=red(C*al[...,None])/np.maximum(al_,1e-4)
print('largura',larg/Q/s)
Image.fromarray(np.dstack([C_,al_*255]).clip(0,255).astype('uint8'),'RGBA').save('frase.png')
cx=672*s;px=int(cx-(larg/Q)/2-pad/Q);py=int(608*s-pad/Q)
def cola(A):
    B=A.copy();hh,ww=al_.shape[:2];B[py:py+hh,px:px+ww]=B[py:py+hh,px:px+ww]*(1-al_)+C_*al_;return B
o=Image.fromarray(cola(A).clip(0,255).astype('uint8'));o.save('../Degola-logo.png');o.crop((int(300*s),int(560*s),int(1060*s),int(690*s))).resize((1520,260),Image.LANCZOS).save('/tmp/z.png');o.save('/tmp/full.jpg',quality=92)
