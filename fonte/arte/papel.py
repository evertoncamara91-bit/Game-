"""Peças da tela em papel e giz de cera (botões, placas, quadros, logo) e letras reduzidas. Tudo desenhado aqui, sem foto.
Rodar: python3 fonte/arte/papel.py   (pede numpy, opencv-python-headless, pillow, fonttools, brotli). Grava fonte/ui/*.webp e *.woff2"""
import numpy as np,cv2,os,io,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
AQ=os.path.dirname(os.path.abspath(__file__));UI=AQ+'/../ui/';hx=lambda s:np.array([int(s[i:i+2],16) for i in (0,2,4)],np.float32)/255
R=np.random.default_rng(7);ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
TINTA,PAPEL,AZUL,VERM,AMAR,LARA=map(hx,('23305e','fbf5e6','2f7fd0','e2452e','f7bd35','f08a2c'))
def ruido(w,h,c,seed=0,o=3):
    r=np.random.default_rng(seed);s=np.zeros((h,w),np.float32);t=0;a=1
    for i in range(o):s+=a*cv2.resize(r.random((max(2,int(h/c*2**i)+2),max(2,int(w/c*2**i)+2))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC);t+=a;a*=.6
    s/=t;return np.clip((s-s.mean())/s.std()*.17+.5,0,1)
class Folha:
    def __init__(s,w,h,seed=1):s.w,s.h=w,h;s.c=np.zeros((h,w,3),np.float32);s.a=np.zeros((h,w),np.float32);s.g=ruido(w,h,3.2,seed,2)*.6+ruido(w,h,9,seed+9,2)*.4;s.sd=seed*100
    def poe(s,m,cor):m=np.clip(m,0,1);a=m+s.a*(1-m);s.c=np.where(a[...,None]>1e-4,(cor*m[...,None]+s.c*(s.a*(1-m))[...,None])/np.maximum(a,1e-4)[...,None],s.c);s.a=a
    def traco(s,pts,e,cor,f=1.,trem=1.1,vezes=2,fecha=False):
        pts=np.array(pts,np.float32);L=np.zeros((s.h,s.w),np.float32)
        for v in range(vezes):
            s.sd+=1;r=np.random.default_rng(s.sd);n=len(pts);d=cv2.GaussianBlur(r.normal(0,1,(n,2)).astype(np.float32),(1,0) if 0 else (1,1),0)
            k=max(3,n//14*2+1);K=np.ones(k)/k;d=np.stack([np.convolve(np.r_[d[:,i],d[:,i],d[:,i]],K,'same')[n:2*n] for i in (0,1)],1);d*=trem*e*.32/max(1e-3,d.std())
            m=np.zeros((s.h*2,s.w*2),np.uint8);cv2.polylines(m,[np.int32((pts+d)*2)],fecha,255,max(1,int(e*2*(1 if v==0 else .55))),cv2.LINE_AA);L=np.maximum(L,cv2.resize(m,(s.w,s.h),interpolation=cv2.INTER_AREA).astype(np.float32)/255)
        s.poe(ss(.30,.62,cv2.GaussianBlur(L,(0,0),.8)*1.2-(s.g-.36)*1.05)*f,cor)
    def risca(s,m,cor,e=5,p=5.2,ang=-.62,f=1.,falha=.62):
        # preenche a forma com vaivém de giz
        s.sd+=1;r=np.random.default_rng(s.sd);L=np.zeros((s.h,s.w),np.uint8);D=int(np.hypot(s.w,s.h));cx,cy=s.w/2,s.h/2;u=np.array([np.cos(ang),np.sin(ang)]);v=np.array([-u[1],u[0]]);t=-D/2;P=[];q=1
        while t<D/2:P.append(np.array([cx,cy])+v*t+u*D/2*q);q=-q;P.append(np.array([cx,cy])+v*(t+r.normal(0,p*.18))+u*D/2*q);t+=p
        cv2.polylines(L,[np.int32(P)],False,255,int(e),cv2.LINE_AA);L=cv2.GaussianBlur(L.astype(np.float32)/255,(0,0),.7);s.poe(ss(.16,.46,L*.88+.22-(s.g-.30)*(falha+.95))*m*f,cor)
    def salva(s,n,q=72):
        im=Image.fromarray((np.dstack([s.c,s.a]).clip(0,1)*255).astype(np.uint8),'RGBA');im.save(UI+n+'.webp',quality=q,method=6);print(n,im.size,os.path.getsize(UI+n+'.webp'));return im
def forma(w,h,pts,suave=1.):m=np.zeros((h*2,w*2),np.uint8);cv2.fillPoly(m,[np.int32(np.array(pts)*2)],255,cv2.LINE_AA);return cv2.GaussianBlur(cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255,(0,0),suave)
def ret(x0,y0,x1,y1,r,n=26,amp=0,seed=0):
    P=[];q=np.random.default_rng(seed)
    for (cx,cy,a) in ((x1-r,y0+r,-90),(x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180)):
        for i in range(9):t=np.radians(a+i*90/8);P.append((cx+r*np.cos(t),cy+r*np.sin(t)))
        a2,b2=P[-1],{-90:(x1,y1-r),0:(x0+r,y1),90:(x0,y0+r),180:(x1-r,y0)}[a]
        for i in range(1,n):P.append((a2[0]+(b2[0]-a2[0])*i/n,a2[1]+(b2[1]-a2[1])*i/n))
    P=np.array(P);return P+q.normal(0,amp,P.shape) if amp else P
circ=lambda cx,cy,r,n=90:[(cx+r*np.cos(t),cy+r*np.sin(t)) for t in np.linspace(0,2*np.pi,n,endpoint=False)]
def papel(F,m,cor=PAPEL):F.poe(m,cor);F.poe(m*(F.g-.5).clip(0,1)*.10,hx('b9a98a'))
def redondo(n,s,cor=None,cor2=None):
    F=Folha(s,s,len(n));m=forma(s,s,circ(s/2,s/2,s*.455));papel(F,m)
    if cor is not None:F.risca(forma(s,s,circ(s/2,s/2,s*.415)),cor,s*.036,s*.034);F.risca(forma(s,s,circ(s/2,s/2,s*.415)),cor2,s*.02,s*.075,ang=.5,f=.5)
    F.traco(circ(s/2,s/2,s*.45),s*.030,TINTA,fecha=True);F.salva(n)
redondo('bt',168);redondo('ba',200,VERM,hx('b82a1c'));redondo('pomo',150,AMAR,LARA)
# guia do personagem: anel de papel, com setas
s=300;F=Folha(s,s,3);an=(forma(s,s,circ(s/2,s/2,s*.485))-forma(s,s,circ(s/2,s/2,s*.375))).clip(0,1);papel(F,an);F.risca(an*(1-forma(s,s,circ(s/2,s/2,s*.392))),hx('8cc4f2'),5,7.5,f=.75);F.traco(circ(s/2,s/2,s*.478,140),5.5,TINTA,fecha=True);F.traco(circ(s/2,s/2,s*.378,130),4,TINTA,fecha=True)
for a in range(4):
    t=a*np.pi/2;c,q=np.cos(t),np.sin(t);T=[(s/2+c*x-q*y,s/2+q*x+c*y) for x,y in ((s*.405,-s*.032),(s*.452,0),(s*.405,s*.032))];F.poe(forma(s,s,T,.7),VERM)
F.salva('base')
# placas: tira de papel com contorno
def placa(n,cor=None,cor2=None,w=440,h=104):
    F=Folha(w,h,len(n)+20);P=ret(7,8,w-7,h-8,22,amp=.5,seed=3);m=forma(w,h,P);papel(F,m)
    if cor is not None:F.risca(forma(w,h,ret(12,13,w-12,h-13,18)),cor,7.5,7);F.risca(forma(w,h,ret(12,13,w-12,h-13,18)),cor2,4,17,ang=.5,f=.45)
    F.traco(P,5,TINTA,fecha=True);F.salva(n)
placa('placa');placa('placav',VERM,hx('b82a1c'));placa('placaz',AZUL,hx('1c5fae'))
# folha grande dos quadros: papel com moldura de dois gizes
w,h=720,450;F=Folha(w,h,5);P=ret(10,10,w-10,h-10,26,40,.6,2);papel(F,forma(w,h,P));mo=(forma(w,h,ret(14,14,w-14,h-14,22))-forma(w,h,ret(40,40,w-40,h-40,16))).clip(0,1);F.risca(mo,AZUL,6,8.4,f=.95);F.traco(P,6,TINTA,fecha=True);F.traco(ret(41,41,w-41,h-41,16,40),3.4,TINTA,fecha=True);F.salva('painel',70)
# cartões: branco (dá para tocar) e azulado (só mostra)
def cartao(n,fundo,linha,ris=None):
    s=150;F=Folha(s,s,len(n)+40);P=ret(7,7,s-7,s-7,20,amp=.5,seed=5);papel(F,forma(s,s,P),fundo)
    if ris is not None:F.risca(forma(s,s,ret(11,11,s-11,s-11,17)),ris,5,8.5,f=.55)
    F.traco(P,4.4,linha,fecha=True);F.salva(n)
cartao('ct',hx('fffdf6'),TINTA);cartao('ce',hx('eef4fb'),hx('5b7fb8'),hx('cfe2f6'))
# logo: letras preenchidas de giz, onda, sol
w,h=900,300;F=Folha(w,h,8);ft=ImageFont.truetype(io.BytesIO(__import__('fontTools.ttLib',fromlist=['x']).TTFont and open(AQ+'/letras/titulo.ttf','rb').read()) if os.path.exists(AQ+'/letras/titulo.ttf') else (lambda:(__import__('fontTools.ttLib',fromlist=['TTFont']).TTFont(AQ+'/letras/caveat-brush-latin-400-normal.woff2')))() and (lambda b:(lambda f:(setattr(f,'flavor',None),f.save(b),b.seek(0),b)[-1])(__import__('fontTools.ttLib',fromlist=['TTFont']).TTFont(AQ+'/letras/caveat-brush-latin-400-normal.woff2')))(io.BytesIO()),212)
sol=circ(842,62,40);F.risca(forma(w,h,sol),AMAR,8,7);F.traco(sol,4.5,hx('d98a1c'),fecha=True)
for i in range(11):
    t=i*2*np.pi/11+.2;F.traco([(842+np.cos(t)*r,62+np.sin(t)*r) for r in np.linspace(48,57+3*(i%2),8)],6,AMAR,vezes=1)
def letra(tx,x,y,cor,cor2):
    im=Image.new('L',(w,h));ImageDraw.Draw(im).text((x,y),tx,font=ft,fill=255);m=np.array(im,np.float32)/255;gr=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19)));F.poe(cv2.GaussianBlur(gr,(0,0),1.2),PAPEL);b=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))-cv2.erode(m,np.ones((2,2)));F.risca(m,cor,8,7.2,falha=.5);F.risca(m,cor2,4.5,17,ang=.55,f=.55);C,_=cv2.findContours((cv2.dilate(m,np.ones((3,3)))>.5).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
    for c in C:
        if len(c)>20:F.traco(c[:,0,:],4.6,TINTA,trem=.7,fecha=True)
letra('Maré',14,-22,AZUL,hx('1c5fae'));letra('Brava',418,14,VERM,hx('b82a1c'))
for k,(y,c) in enumerate(((258,AZUL),(276,hx('62b4ec')))):F.traco([(x,y+9*np.sin(x*.036+k*1.6)) for x in np.linspace(26+k*40,770-k*60,160)],8-k*2,c)
F.salva('logo',74)
# letras: só o que o português usa
GL=''.join(map(chr,range(32,127)))+'áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÜÇºª°·×–—“”‘’…•'
for a,b in (('kalam-latin-700-normal','letra'),('caveat-brush-latin-400-normal','titulo')):subprocess.run([sys.executable,'-m','fontTools.subset',f'{AQ}/letras/{a}.woff2','--text='+GL,'--flavor=woff2','--layout-features=kern','--no-hinting','--output-file='+UI+b+'.woff2'],check=True);print(b,os.path.getsize(UI+b+'.woff2'))
