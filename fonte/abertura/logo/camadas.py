import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter as gf,label,distance_transform_edt as edt,binary_dilation as dil,map_coordinates
im=np.array(Image.open('/mnt/user-data/uploads/d628ca19-image.jpg').convert('RGB')).astype(float);H,W=im.shape[:2]
A=im.copy();A[588:]=im[588:]
yy,xx=np.mgrid[:H,:W].astype(float)
# fundo sai: o que é diferente do marrom fica; buraco pequeno de giz continua marrom, miolo de letra fica aberto
lo=np.dstack([gf(np.where(np.abs(im-np.median(im.reshape(-1,3),0)).sum(2)<30,im[...,c],np.nan_to_num(73. if c==0 else 55. if c==1 else 47.)),25) for c in range(3)])
df=np.sqrt(((im-lo)**2).sum(2));al=np.clip((df-9)/26,0,1)
faixa=np.ones((H,W),bool);faixa[586:]=0;faixa[586:,:320]=1;faixa[586:,1050:]=1  # frase antiga fora
faixa[586:600,560:700]=1
al*=faixa
lb,n=label(al<.35);sz=np.bincount(lb.ravel());peq=(sz[lb]<170)&(al<.35);  # furinhos do giz
al2=np.where(peq,1,al);al2=np.maximum(gf(al2,.5)*(al2>.02),al2*(al2>.9))
f=np.where(al2[...,None]>.05,(im-lo*(1-al2[...,None]))/np.maximum(al2[...,None],.05),im).clip(0,255);cor=np.where(al2[...,None]>.95,im,f)
png=lambda c,a,p:Image.fromarray(np.dstack([c,a*255]).clip(0,255).astype('uint8'),'RGBA').save(p)
png(cor,al2,'final.png')
# azul vira papel
crm=np.array([240,234,219.]);azul=np.array([47,127,208.]);t=np.clip((cor[...,2]-cor[...,0]-48)/34,0,1)*np.clip((cor[...,2]-78)/30,0,1)
lum=(cor@[.3,.5,.2])/(azul@np.array([.3,.5,.2]));se=cor*(1-t[...,None])+(crm*np.clip(lum,.35,1.06)[...,None])*t[...,None]
png(se,al2,'papel.png')
# letras secas: refaz a faixa onde passa a água
PL={'D':[[(204,322),(253,322),(254,380),(253,447),(204,447),(203,380)],[(313,322),(360,322),(373,365),(372,400),(361,447),(306,447),(322,400),(321,360)]],
'E':[[(392,322),(434,322),(434,339),(468,339),(488,317),(486,365),(486,403),(470,385),(434,387),(434,447),(391,447),(394,410),(392,370)]],
'G':[[(524,322),(570,322),(566,355),(571,385),(581,447),(538,447),(530,400),(517,358)],[(600,358),(681,350),(676,447),(633,447),(632,398),(607,393),(612,378)]],
'O':[[(697,322),(742,322),(737,355),(741,380),(747,412),(749,447),(705,447),(699,400),(691,360)],[(803,322),(843,322),(851,365),(848,400),(834,447),(793,447),(801,400),(806,360)]],
'L':[[(870,322),(913,322),(916,365),(917,400),(921,415),(912,447),(869,447),(870,400)]],
'A':[[(1020,322),(1062,322),(1053,384),(1097,384),(1082,322),(1127,322),(1142,360),(1166,391),(1146,420),(1150,447),(1106,447),(1100,430),(1045,430),(1036,447),(1002,447),(1003,420),(992,402),(1008,383)]]}
ru=lambda q,sd:(lambda n:(n-n.mean())/n.std())(gf(np.random.default_rng(sd).normal(size=(H,W)),q))
rz=np.random.default_rng(5).normal(size=(H*3,W*3));rz=gf(rz,(.8,11));rz=(rz-rz.mean())/rz.std();rz=np.array(Image.fromarray(rz.astype('f')).rotate(42,Image.BILINEAR))[H:2*H,W:2*W]
B0,B1=330,440;w0=np.clip((yy-B0+5)/8,0,1)*np.clip((B1+5-yy)/8,0,1);out={}
corte=np.interp(yy,[440,500,522,545],[986,983,983,995])
for k,P in PL.items():
    m=Image.new('L',(W,H));d=ImageDraw.Draw(m);[d.polygon(p,fill=255) for p in P];m=np.array(m)/255.;m=map_coordinates(m,[yy+ru(6,1)*.6,xx+ru(6,2)*.6],order=1);b=m>.5
    D=edt(~b);ct=gf((D<10.5+ru(12,3)*1.1+ru(1.5,4)*.5).astype(float),.7);vz=1/(1+np.exp(-(rz*1.1+ru(.8,6)*.5+2.3)*3));fl=gf(b.astype(float),.6)
    c=np.array([20,30,66.])*np.ones((H,W,3));mar=np.array([73,55,47.]);dentro=mar*(1-vz[...,None])+(crm-8*np.clip(ru(4,8),0,2)[...,None])*vz[...,None];c=c*(1-fl[...,None])+dentro*fl[...,None];out[k]=(c,np.maximum(ct,fl)*w0)
CX={'D':(120,372),'E':(345,534),'G':(505,695),'O':(684,850),'L':(828,1000),'A':(975,1230)}
fora=al2*(1-w0);lb,n=label((fora>.3)&(yy<B0+4)|(fora>.3)&(yy>B1-4)&~((np.abs(xx-corte)<1.2)&(yy>440)&(yy<550)));sz=np.bincount(lb.ravel())
dono=np.full((H,W),'',object);
for i in range(1,n+1):
    if sz[i]<900:continue
    ys,xs=np.where(lb==i);cx=xs.mean();k=min(CX,key=lambda q:abs(cx-sum(CX[q])/2));dono[ys,xs]=k;print(k,sz[i],int(cx),int(ys.mean()))
for k,(c,a) in out.items():
    q=dil(dono==k,iterations=2);q&=~np.isin(dono,[o for o in PL if o!=k]);af=fora*q;aa=a+af*(1-a);cc=np.where(aa[...,None]>.01,(c*a[...,None]+se*(af*(1-a))[...,None])/np.maximum(aa,.01)[...,None],c)
    # nas emendas mistura as duas
    png(cc,np.clip(np.maximum(aa,np.minimum(1,a+af)),0,1),f'l_{k}.png')
# caveira com contorno do logo
sk=im[584:660,966:1036];sl=np.clip((np.sqrt(((sk-np.array([73,55,47]))**2).sum(2))-25)/110,0,1);pd=np.pad(sl,12);D=edt(pd<.4);ct=gf((D<3.2).astype(float),.6);inn=pd
from scipy.ndimage import binary_fill_holes as bf
chei=gf(bf(pd>.4).astype(float),.6);C=np.zeros(pd.shape+(3,))+np.array([20,30,66.]);C=C*(1-chei[...,None]*.0);C=C*(1-inn[...,None])+np.array([243,237,222.])*inn[...,None];png(C,np.maximum(ct,chei),'caveira.png')
v=Image.new('RGB',(W,H*3),(120,60,130))
def cola(p,y,x=0):l=Image.open(p);v.paste(l,(x,y),l)
for k in PL:cola(f'l_{k}.png',0)
cola('papel.png',H);cola('final.png',2*H);cola('caveira.png',2*H+580,1000);v.save('/tmp/cam.jpg',quality=90)
