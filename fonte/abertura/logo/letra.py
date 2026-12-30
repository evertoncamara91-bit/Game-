import numpy as np,re
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter as gf,map_coordinates,distance_transform_edt as edt
src=open('frase.py').read();ns={};exec(src[src.index("G={'P'"):src.index("Q=6;T=")],ns);G,AD,CED=ns['G'],ns['AD'],ns['CED']
G.update({'F':[[(-10,-8),(44,1),(62,-12),(54,24),(45,17),(21,17),(21,41),(35,41),(48,31),(43,66),(35,58),(21,58),(21,84),(27,112),(8,92),(4,86),(4,10)]],
'G':[[(57,-8),(52,30),(41,18),(30,18),(20,33),(20,64),(31,83),(41,78),(41,62),(30,60),(36,46),(66,46),(57,56),(57,84),(46,98),(32,104),(14,92),(2,66),(2,32),(14,8),(30,-3),(42,3)]],
'H':[[(-10,-8),(18,2),(20,10),(20,40),(40,40),(40,10),(44,0),(68,-12),(58,10),(58,88),(68,112),(46,94),(40,86),(40,58),(20,58),(20,88),(-8,112),(4,86),(4,8)]],
'I':[[(-10,-8),(8,0),(34,-10),(24,10),(24,88),(36,112),(14,98),(-8,110),(6,88),(6,10)]],
'J':[[(10,-8),(30,2),(52,-10),(44,10),(44,78),(32,102),(14,94),(-2,74),(4,64),(18,80),(26,74),(26,14)]],
'L':[[(-10,-8),(10,2),(30,-8),(21,10),(21,82),(40,84),(60,66),(52,100),(8,98),(-10,112),(4,88),(4,10)]],
'V':[[(-10,-8),(20,2),(32,72),(44,2),(72,-12),(60,8),(38,98),(31,114),(24,98),(4,8)]],
'Z':[[(0,-10),(8,2),(60,0),(26,82),(44,84),(62,66),(54,100),(-6,100),(34,18),(18,18),(0,32)]]})
G['Q']=G['O'];EX={'Ç':CED,'Q':[(34,72),(74,120),(44,106),(28,86)]}
AC={'´':[(22,-16),(42,-46),(54,-40),(34,-13)],'`':[(36,-15),(8,-42),(20,-48),(46,-17)],'~':[(4,-20),(18,-38),(35,-28),(56,-42),(44,-19),(30,-13),(17,-23)]}
MAPA={'Á':'A´','É':'E´','Ó':'O´','Ú':'U´','À':'A`','Ã':'A~'}
AD.update(F=54,G=66,H=66,I=32,J=52,L=56,V=62,Z=62,Q=64);AD={c:v+(0 if c==' ' else 13) for c,v in AD.items()};AD[' ']=42
def texto(T,H,seed=3,Q=4):
    r=np.random.default_rng(seed);k=H/100*Q;S=[(MAPA.get(c,c)[0],MAPA.get(c,c)[1:]) for c in T.upper()];larg=sum(AD[c] for c,_ in S)*k;pad=int(H*.9)*Q
    Wq,Hq=int(larg+pad*2),int(H*Q+pad*2);Wq+=-Wq%Q;Hq+=-Hq%Q;M=Image.new('L',(Wq,Hq));d=ImageDraw.Draw(M);x=pad;fim=[]
    for i,(c,a) in enumerate(S):
        if c!=' ':
            e=1+r.uniform(-.05,.05)+(.16 if i==0 else 0);an=r.uniform(-.035,.035);dy=r.uniform(-3,3)
            tr=lambda P:[(x+((u+r.uniform(-1.2,1.2)-30)*np.cos(an)-(v-100)*np.sin(an))*k*e+30*k,pad+k*(100+dy)+((u-30)*np.sin(an)+(v+r.uniform(-1.2,1.2)-100)*np.cos(an))*k*e) for u,v in P]
            g=G[c];d.polygon(tr(g[0]),fill=255);[d.polygon(tr(o),fill=0) for o in g[1:]]
            if c in EX:d.polygon(tr(EX[c]),fill=255)
            if a:d.polygon(tr([(p,q-(9 if c=='A' else 2)) for p,q in AC[a]]),fill=255)
        x+=AD[c]*k;fim.append(x/Q)
    ru=lambda q,sd:(lambda n:(n-n.mean())/n.std())(gf(np.random.default_rng(sd).normal(size=(Hq,Wq)),q));yy,xx=np.mgrid[:Hq,:Wq].astype(float);u=Q*H/36
    b=map_coordinates(np.array(M)/255.,[yy+ru(2.2*u,1)*.38*u+ru(.5*u,2)*.16*u,xx+ru(2.2*u,3)*.38*u+ru(.5*u,4)*.16*u],order=1)>.5
    n=gf(np.random.default_rng(5).normal(size=(Hq*2,Wq+Hq*2)),(.42*u,7*u));n=(n-n.mean())/n.std();st=np.array(Image.fromarray(n.astype('f')).rotate(48,Image.BILINEAR))[Hq//2:Hq//2+Hq,Hq:Hq+Wq]
    D=edt(~b);con=gf((D<(2.5+.4*ru(3*u,7)+.3*ru(.5*u,8))*u).astype(float),.35*u);I=edt(b)/u;vz=1/(1+np.exp(-(st*1.05+ru(.38*u,6)*.55+2.1+np.clip(I-1.2,-1,1)*.5)*3.2));fl=gf(b.astype(float),.3*u)
    ink=np.array([20,30,66.])/255;pap=np.array([245,239,224.])/255;C=ink*(1-(fl*vz)[...,None])+pap*(fl*vz)[...,None];al=np.maximum(con*.95,fl);o=np.dstack([C*al[...,None],al])
    return o.reshape(Hq//Q,Q,Wq//Q,Q,4).mean((1,3)).astype(np.float32),pad/Q,larg/Q
if __name__=='__main__':
    L=["Servi a uma bandeira que o tempo esqueceu.","Naquela noite, o mar lutou dos dois lados.","Eu fui corsário. Fiquei à deriva. Não, juiz!".replace('!','.'),"Diziam que era só mais uma patrulha."]
    v=np.ones((560,1264,3))*np.array([.13,.22,.38])
    for i,t in enumerate(L):
        o,p,w=texto(t,34);h,ww=o.shape[:2];x=int(632-ww/2);y=20+i*130;v[y:y+h,x:x+ww]=v[y:y+h,x:x+ww]*(1-o[...,3:])+o[...,:3];print(t,int(w))
    Image.fromarray((v*255).clip(0,255).astype('uint8')).save('/tmp/lt.png')
