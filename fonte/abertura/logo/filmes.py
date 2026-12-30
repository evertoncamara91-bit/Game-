import os,sys,subprocess,shutil,numpy as np
from PIL import Image
from multiprocessing import Pool
from letra import texto
sys.argv=['x'];import motion as mo
B='/home/claude/esboco/';OUT=B+'final/';W,H=1264,584
FL=["lapis timao cano cascolado meio conves destrocos","lapisproa rajada casco gurupes cima amurada agua naufragio","lapispopa geral boca casco vela rasante barril","lapis proa bordada mastroraio cano amurada destrocos","lapisproa gavea rajada cascolado timao bala barril","lapispopa meio boca mastro conves cima naufragio","lapis gurupes geral casco cano mastro agua","lapisproa rasante bordada vela bala mastroraio destrocos"]
HI=[['Eu fui corsário.','Servi a uma bandeira que o tempo esqueceu.','Naquela noite, o mar lutou dos dois lados.','Perdi o navio e tudo o que eu tinha.'],['Diziam que era só mais uma patrulha.','Eles vieram junto com o temporal.','Ninguém quis recuar.','No fim, sobramos uma tábua e eu.'],['Antes de pintar o mar, eu vivia da guerra.','Dois navios e uma tempestade só.','Cada tiro acendia a noite.','O mar levou o resto.'],['Eu tinha um nome temido.','Tinha um navio e uma carta do rei.','O mar não sabe ler cartas.','Fiquei à deriva.']]
TXT={}
def leg(F,s,t,a,b,cy=532):
    if not a<=t<b:return F
    if s not in TXT:TXT[s]=texto(s,14,Q=8)
    o,p,w=TXT[s];h,ww=o.shape[:2];x=W//2-ww//2;y=cy-h//2;dur=.25+len(s)*.017;k=min(1,(t-a)/dur);X=p+(w+8)*k;m=np.clip((X-np.arange(ww))/10,0,1)[None,:,None]*mo.su((b-t)/.22);q=o*m*.88
    x0=max(0,x);q=q[:min(h,H-y),x0-x:x0-x+W];h=q.shape[0];F=F.copy();F[y:y+h,x0:x0+q.shape[1]]=F[y:y+h,x0:x0+q.shape[1]]*(1-q[...,3:])+q[...,:3];return F
yv,xv=np.mgrid[:H,:W];VG=(1-.42*np.clip(((xv/W-.5)**2*1.5+(yv/H-.5)**2*1.6)*1.7,0,1))[...,None].astype(np.float32)
def bat(a):
    fi,i,p,t,fr=a;F=mo.cena(p);g=F.mean(2,keepdims=True);F=(((F-g)*1.06+g)-.5)*1.06+.475;F=np.clip(F,0,1)*VG
    for s,x,y in fr:F=leg(F,s,t,x,y)
    Image.fromarray((np.clip(F,0,1)*255).astype('uint8')).save(f'/tmp/fi/{i:05d}.jpg',quality=94)
mo.SEM=1
def fim(a):
    h,i=a;t=i/60;mo.faz(i)
    if t<1.45:
        f=f'/tmp/mot/{i:05d}.jpg';F=np.array(Image.open(f)).astype(np.float32)/255;F=leg(F,HI[h][3],t,-.0,1.4,540);Image.fromarray((F*255).astype('uint8')).save(f,quality=95)
def enc(d,o,crf):subprocess.run(f"ffmpeg -v error -y -framerate 60 -i {d}/%05d.jpg -c:v libx264 -preset veryfast -crf {crf} -pix_fmt yuv420p -g 60 -bf 2 -r 60 -video_track_timescale 15360 -movflags +faststart -an {o}",shell=True,check=True)
CRF=int(os.environ.get('CRF','27'))
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True);os.makedirs('/tmp/fi',exist_ok=True);NF=int((mo.TZ+4.6)*60);dur=[]
    limpa=lambda d:[os.remove(d+'/'+f) for f in os.listdir(d)]
    with Pool(2) as P:
        for h in range(4):
            if h==0:limpa('/tmp/mot')
            P.map(fim,[(h,i) for i in range(NF if h==0 else 90)],chunksize=15);enc('/tmp/mot',f'/tmp/fim{h}.mp4',CRF)
        for k,s in enumerate(FL):
            limpa('/tmp/fi');A=[];c=[]
            for n in s.split():
                c.append(len(A)/60);d=B+'h/'+n;A+=[d+'/'+f for f in sorted(os.listdir(d))]
            T=len(A)/60;q=HI[k%4];z=lambda u:.7+(T-.8)*u;fr=[(q[0],z(0),z(.31)),(q[1],z(.34),z(.65)),(q[2],z(.68),z(1))]
            P.map(bat,[(k,i,p,i/60,fr) for i,p in enumerate(A)],chunksize=15);enc('/tmp/fi',f'/tmp/b{k}.mp4',CRF)
            open('/tmp/c.txt','w').write(f"file '/tmp/b{k}.mp4'\nfile '/tmp/fim{k%4}.mp4'\n");subprocess.run(f"ffmpeg -v error -y -f concat -safe 0 -i /tmp/c.txt -c copy -movflags +faststart {OUT}f{k+1}.mp4",shell=True,check=True);dur.append(round(T,3));print(k+1,T,os.path.getsize(f'{OUT}f{k+1}.mp4')//1000,flush=True)
    print('BAT',dur,'TZ',mo.TZ,'fim',NF/60)
