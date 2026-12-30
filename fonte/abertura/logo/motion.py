import numpy as np,os,sys,subprocess
from PIL import Image
from multiprocessing import Pool
B='/home/claude/esboco/';W,H=1264,584;LW,LH=1344,756
P0=[f'{B}h2/deriva/{f}' for f in sorted(os.listdir(B+'h2/deriva'))];P1=[f'{B}h2/nasce/{f}' for f in sorted(os.listdir(B+'h2/nasce'))]
rd=lambda p:np.array(Image.open(p)).astype(np.float32)
L={k:rd(f'l_{k}.png') for k in 'DEGOLA'};PAP=rd('papel.png');FIN=rd('final.png');fr=rd('frase.png');cv=rd('caveira.png')
pm=lambda a:np.dstack([a[...,:3]*(a[...,3:]/255),a[...,3:]])/255.  # premultiplicado
def quadro_logo(im,x,y):
    o=np.zeros((LH,LW,4),np.float32);h,w=im.shape[:2];x,y=int(x),int(y);o[y:y+h,x:x+w]=im;return o
L={k:pm(v) for k,v in L.items()};PAP=pm(PAP);FIN=pm(FIN);FR=quadro_logo(pm(fr),672-fr.shape[1]/2-34,550);CV=quadro_logo(pm(cv),988,582)
fa=FR[...,3].max(0);xs=np.where(fa>.2)[0];FX0,FX1=xs[0],xs[-1]
over=lambda a,b:b+a*(1-b[...,3:])
su=lambda k:np.clip(k,0,1)**2*(3-2*np.clip(k,0,1));s5=lambda k:(lambda k:k*k*k*(k*(k*6-15)+10))(np.clip(k,0,1))
yy,xx=np.mgrid[:LH,:LW].astype(np.float32)
TL=dict(zip('DEGOLA',(1.5,1.72,1.9,2.14,2.3,2.56)));CX=dict(D=250,E=440,G=605,O=771,L=900,A=1090)
TA,TB,TF,TC,TW,TZ=3.0,3.62,4.62,5.45,6.3,7.42   # água, azul, frase, caveira, zoom
ZO=4.6;FIM=TZ+7.1
rng=np.random.default_rng(4);TREM=[TL[k] for k in 'DEGOLA']+[TC]
# riscos do azul: vai e vem em diagonal, da esquerda para a direita
Z=[];n=46
for i in range(n+1):
    x=95+i*(1140/n);Z.append((x+(46 if i%2 else -46),378 if i%2 else 640))
Z=np.array(Z,float);seg=np.hypot(*(Z[1:]-Z[:-1]).T);cum=np.r_[0,np.cumsum(seg)];wob=rng.normal(size=(H+400,))
def tempo_risco():
    T=np.full((LH,LW),9.,np.float32)
    for i in range(len(seg)):
        a,b=Z[i],Z[i+1];d=b-a;u=np.clip(((xx-a[0])*d[0]+(yy-a[1])*d[1])/seg[i]**2,0,1);D=np.hypot(xx-a[0]-u*d[0],yy-a[1]-u*d[1])+GR*3.2;t=(cum[i]+u*seg[i])/cum[-1];T=np.where((D<17)&(t<T),t,T)
    return T
from scipy.ndimage import gaussian_filter as gf
g=gf(np.random.default_rng(2).normal(size=(LH,LW)),1.1);GR=g/g.std();TR=tempo_risco();g=gf(np.random.default_rng(3).normal(size=(LH,LW)),5);GB=g/g.std()
gotas=[];
for i in range(70):
    x=100+i*16.5+rng.uniform(-8,8);gotas.append((x,370+rng.uniform(-10,8),rng.uniform(20,150),rng.uniform(-330,-120),rng.uniform(1.6,4.6)))
po=[(k,rng.uniform(-90,90),rng.uniform(-190,260),rng.uniform(-150,150),rng.uniform(-160,30),rng.uniform(1.2,3)) for k in 'DEGOLA' for _ in range(14)]
def pinga(C,x,y,r,cor,a=1):
    x0,x1,y0,y1=int(x-r-2),int(x+r+3),int(y-r-2),int(y+r+3)
    if x0<0 or y0<0 or x1>=LW or y1>=LH:return
    d=np.hypot(xx[y0:y1,x0:x1]-x,yy[y0:y1,x0:x1]-y);m=(np.clip(r-d+.5,0,1)*a)[...,None];b=np.concatenate([np.array(cor,np.float32)*m,m],2);C[y0:y1,x0:x1]=over(C[y0:y1,x0:x1],b)
def transf(im,cx,cy,s,ang,a=1):
    i=Image.fromarray((np.clip(im,0,1)*255).astype('uint8'),'RGBa');c,sn=np.cos(ang)/s,np.sin(ang)/s
    return np.array(i.transform((LW,LH),Image.AFFINE,(c,sn,cx-c*cx-sn*cy,-sn,c,cy+sn*cx-c*cy),Image.BILINEAR)).astype(np.float32)/255*a
def logo(t):
    if t<TL['D']:return None
    if t>=TC+.4:return PRONTO
    C=np.zeros((LH,LW,4),np.float32)
    if t<TB+1.2:
        for k in 'DEGOLA':
            u=t-TL[k]
            if u<0:continue
            if u<.2:
                q=min(1,u/.085);s=1.5-.54*q if u<.085 else .96+.04*su((u-.085)/.1);C=over(C,transf(L[k],CX[k],370,s,(1-q)*.07*(1 if ord(k)%2 else -1),min(1,.35+q)))
            else:C=over(C,L[k])
    if t>=TA:
        X=60+1240*su((t-TA)/.72)**.95;m=np.clip((X-xx+GB*16-yy*.12+40)/22,0,1)[...,None]
        base=PAP
        if t>=TB:
            k=(t-TB)/1.0;b=(TR<k*1.02).astype(np.float32)*.93;b=np.maximum(b,su((k-.96)/.2));b=np.where(yy<372,m[...,0]*0+su((t-TA-.3)/.7),b)[...,None];base=PAP*(1-b)+FIN*b
        C=C*(1-m)+base*m if t<TB+1.2 else FIN.copy()
        for x,y,vx,vy,r in gotas:
            ts=TA+.72*np.clip((x-60)/1240,0,1);u=t-ts
            if 0<u<.75:pinga(C,x+vx*u,y+vy*u+430*u*u,r*(1-u*.5),(.965,.95,.90) if int(x)%3 else (.56,.8,.92),min(1,(.75-u)*4))
    for k,dx,dy,vx,vy,r in po:
        u=t-TL[k]-.08
        if 0<u<.4:pinga(C,CX[k]+dx+vx*u,372+dy+vy*u+200*u*u,r*(1-u),(.93,.9,.82),(.4-u)*2.2)
    if t>=TF:
        X=FX0+(FX1-FX0+20)*np.floor(min(1,(t-TF)/.72)*23)/23;C=over(C,FR*(xx<X)[...,None])
    if t>=TC:
        u=t-TC;q=min(1,u/.09);C=over(C,transf(CV,1035,632,2.2-1.26*q if u<.09 else .94+.06*su((u-.09)/.1),(1-q)*.35,min(1,.3+q)))
    return C
SEM=0
PRONTO=over(over(FIN,FR),CV)
bx=(62,122,1284,694);LBW,LBH=bx[2]-bx[0],bx[3]-bx[1]
def lugar(t):return (W/2,H*.47,900.) if t<TZ else (231,96,392.)
# pinceladas brancas: largas, com cerdas, cobrindo tudo
yv,xv=np.mgrid[:H,:W].astype(np.float32);NP=6;cb=[]
rp=np.random.default_rng(8)
for i in range(NP):
    n=gf(rp.normal(size=400),1.0);n/=n.std();cb.append((H*(i+.5)/NP,1 if i%2==0 else -1,rp.uniform(-.5,.5)*H*.28,rp.uniform(-.5,.5)*H*.2,n,gf(rp.normal(size=400),.7)))
def branco(F,t):
    for i,(y,dr,inc,cur,n,m) in enumerate(cb):
        k=(t-TW-i*.13)/.42
        if k<=0:continue
        p=1.16*(1-(1-min(1,k))**2.2);u=xv/W if dr>0 else 1-xv/W;c=yv-(y+inc*(u-.5)*dr+cur*np.sin(u*3.1));h=H/NP*1.08;j=np.clip(((c/h+1)*.5*399),0,399).astype(int)
        a=(np.abs(c)<h*(1+.02*n[j]))*np.clip((p-.07*np.abs(n[j])-u)*W/7,0,1)*(.86+.14*np.clip(m[j]*3,-1,1));tom=np.array([251,245,230],np.float32)/255-(np.clip(m[j]*2,0,1)*.045)[...,None]
        F=F*(1-a[...,None])+tom*a[...,None]
    q=su((t-TW-.95)/.16);return F*(1-q)+np.array([251,245,230],np.float32)/255*q
VG=(1-.30*np.clip(((xv/W-.5)**2*1.5+(yv/H-.5)**2*1.7)*1.6,0,1))[...,None].astype(np.float32)
def cena(p):return np.array(Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS)).astype(np.float32)/255
def bt(im,p,xc,y,w,h,txt):
    pass
PAPEL=np.ones((H,W,3),np.float32)*np.array([251,245,230],np.float32)/255
def faz(i):
    t=i/60;nz=int(TZ*60)
    if i<nz:
        F=cena(P0[min(i,len(P0)-1)]);d=su((t-1.0)/.9);c=F.mean(2,keepdims=True);F=(F*(1-.35*d)+c*.35*d)*(1-.47*d)+np.array([.03,.05,.10])*.30*d
    else:
        F=cena(P1[min(i-nz,len(P1)-1)])*(.82+.18*VG)*1.03;k=su((i-nz)/26);F=PAPEL*(1-k)+F*k
    C=logo(t)
    if C is not None and (t<TZ or t>TZ+3.3 and not SEM):
        x,y,w=lugar(t);tr=0
        for q in TREM:
            u=t-q-.08
            if 0<=u<.35:tr+=np.exp(-u*13)*(7 if q!=TREM[-1] else 5)
        ox,oy=tr*np.sin(t*83),tr*np.cos(t*97)
        if tr>.3:F=np.roll(F,(int(round(oy*.6)),int(round(ox*.6))),(0,1))
        h=w*LBH/LBW;im=Image.fromarray((np.clip(C[bx[1]:bx[3],bx[0]:bx[2]],0,1)*255).astype('uint8'),'RGBa')
        e=LBW/w;X0,Y0=x-w/2+ox,y-h/2+oy;pq=max(1,int(e+.4));ss=2 if e>1.05 else 1
        q=np.array(im.transform((W*ss,H*ss),Image.AFFINE,(e/ss,0,-X0*e,0,e/ss,-Y0*e),Image.BILINEAR)).astype(np.float32)/255
        if ss>1:q=q.reshape(H,2,W,2,4).mean((1,3))
        if t>TZ:  # no menu: riscado no lugar, sem andar
            k=(t-TZ-3.3)/.55;m=np.clip((k*1.25-(xv/400+yv*.0011)+.03*np.sin(yv*.9))*9,0,1)[...,None];q=q*m
        F=F*(1-q[...,3:])+q[...,:3]
    if TW<t<TZ:F=branco(F,t)
    if t>TZ+4.3 and not SEM:
        b=BOT*su((t-TZ-4.3)/.5);F=F*(1-b[...,3:])+b[...,:3]
    Image.fromarray((np.clip(F,0,1)*255).astype('uint8')).save(f'/tmp/mot/{i:05d}.jpg',quality=95)
def botoes():
    from PIL import ImageDraw,ImageFont
    U='/home/claude/game-/fonte/ui/';o=Image.new('RGBA',(W,H));f=ImageFont.truetype('t.ttf',48)
    for p,s,x in(('placaz','Começar',34),('placav','Continuar',W-34-304)):
        a=Image.open(U+p+'.webp').convert('RGBA');w,h=304,72;n=34;m=25;w0,h0=a.size;d=Image.new('RGBA',(w,h))
        for (sx0,sx1,dx0,dx1) in((0,n,0,m),(n,w0-n,m,w-m),(w0-n,w0,w-m,w)):
            for (sy0,sy1,dy0,dy1) in((0,n,0,m),(n,h0-n,m,h-m),(h0-n,h0,h-m,h)):d.paste(a.crop((sx0,sy0,sx1,sy1)).resize((dx1-dx0,dy1-dy0)),(dx0,dy0))
        g=ImageDraw.Draw(d);g.text((w/2,h/2-2),s,font=f,fill='#fffaf0',anchor='mm');o.alpha_composite(d,(x,H-26-h))
    return pm(np.array(o).astype(np.float32))
BOT=botoes()
if __name__=='__main__':
    os.makedirs('/tmp/mot',exist_ok=True)
    if len(sys.argv)>1:[faz(int(float(a)*60)) for a in sys.argv[1:]]
    else:
        [os.remove('/tmp/mot/'+f) for f in os.listdir('/tmp/mot')]
        with Pool(2) as p:p.map(faz,range(int(FIM*60)),chunksize=20)
