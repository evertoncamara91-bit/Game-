# Lê lista.py, junta as gravações livres e escreve som/*.mp3 e sons.json.  python3 monta.py <pasta game-sound-effects/public/sounds> <clone free-sfx-library>
import sys,os,re,json,subprocess,glob
import numpy as np
from concurrent.futures import ThreadPoolExecutor
A=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,A)
from lista import G
from lista2 import D2
for _,S in G:
    for i,s in enumerate(S):
        if s[0] in D2:o=[list(q) for q in s[4]];S[i]=(*s[:4],o+[None]*(3-len(o))+D2[s[0]],*s[5:])
PK,LIB=sys.argv[1:3];R=44100
D={'o':'opengameart','f':'freesound','r':'rpg-audio','i':'impact-sounds','n':'interface-sounds','u':'ui-audio','j':'music-jingles','c':'casino-audio'}
arv=subprocess.run(['git','-c','core.quotepath=off','ls-tree','-r','--name-only','HEAD'],cwd=LIB,capture_output=True,text=True).stdout.split('\n')
arvS=set(arv)
def parte(t):
    m=re.match(r'^(\w):(.*?)((?:[@*~][\d.]+|\[[\d.]*:[\d.]+\])*)$',t);p,n,x=m.groups()
    g=lambda c,d:float((re.search(re.escape(c)+r'([\d.]+)',x) or [0,d])[1])
    c=re.search(r'\[([\d.]*):([\d.]+)\]',x)
    return p,n,g('@',0),g('*',1),g('~',1),(float(c[1] or 0),float(c[2])) if c else None
def acha(p,n):
    if p in D:
        f=f'{PK}/{D[p]}/{n}.mp3';return f if os.path.exists(f) else None
    if p=='p':
        f=f'sounds/plinkfx/{n}.wav';return f if f in arvS else None
    q=[a for a in arv if a.startswith('sounds/lavender-cc0-sounds/'+n.split('/')[0]+'/') and re.sub(r'\.\w+$','',a).endswith('/'+n.split('/')[-1]) and re.search(r'\.(wav|ogg|flac|mp3|m4a)$',a)]
    return q[0] if q else None
fal=[];lib=set()
for _,S in G:
    for s in S:
        for o in s[4]:
            for t in o or []:
                p,n,*_=parte(t);f=acha(p,n)
                if not f:fal.append((s[0],t))
                elif p in 'lp':lib.add(f)
if fal:print('FALTAM',fal)
novo=[f for f in lib if not os.path.exists(LIB+'/'+f)]
if novo:subprocess.run(['git','checkout','HEAD','--']+novo,cwd=LIB,check=True)
C={}
def le(f):
    if f not in C:
        r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True)
        x=np.frombuffer(r.stdout,'f4').copy()
        if len(x)==0: raise SystemExit('vazio '+f)
        k=np.where(abs(x)>.012*abs(x).max())[0];C[f]=x[max(0,k[0]-150):k[-1]+2000]
    return C[f]
def forca(x):  # volume do trecho mais forte de 50 ms... aproxima o que se ouve
    w=int(.05*R);e=np.convolve(x**2,np.ones(w)/w,'same')if len(x)>w else np.full(1,(x**2).mean());return np.sqrt(e.max())
os.makedirs(A+'/som',exist_ok=True)
for f in glob.glob(A+'/som/*'):os.remove(f)
J=[];rel=[]
for gn,S in G:
    L=[]
    for s in S:
        sid,nome,qd,hoje,ops=s[:5];laco=len(s)>5;q=[]
        for i,o in enumerate(ops):
            cam=[]
            if not o:continue
            try:
                for t in o:
                    p,n,at,tom,v,cor=parte(t);f=acha(p,n);x=le(f if p not in 'lp' else LIB+'/'+f)
                    if cor:x=x[int(cor[0]*R):int((cor[0]+cor[1])*R)].copy()
                    if tom!=1:x=np.interp(np.arange(0,len(x)-1,tom),np.arange(len(x)),x)
                    x=x/forca(x)*v
                    if cor:
                        k=min(len(x),int(.25*R));x=x.copy();x[-k:]*=np.linspace(1,0,k)
                    cam.append((int(at*R),x))
            except TypeError:continue
            y=np.zeros(max(a+len(x) for a,x in cam))
            for a,x in cam:y[a:a+len(x)]+=x
            mx=9 if laco else 4.5
            if len(y)>mx*R:
                y=y[:int(mx*R)];
                if not laco:y[-R:]*=np.linspace(1,0,R)**1.5
            if laco:  # emenda sem estalo: o fim se mistura com o começo
                k=min(int(.8*R),len(y)//4);c=np.linspace(0,1,k);ini=y[:k]*np.sqrt(c)+y[-k:]*np.sqrt(1-c);y=np.concatenate([ini,y[k:-k]])
            else:
                k=min(600,len(y)//3);y[:k//10]*=np.linspace(0,1,k//10);y[-k:]*=np.linspace(1,0,k)
            y=y/forca(y)*(.11 if laco else .24);y=np.tanh(y*1.05)/1.05 if abs(y).max()>.95 else y
            a=f'{sid}_{"abcdef"[i]}.mp3'
            subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','1','-i','-','-af','apad=pad_dur=0.12' if not laco else 'anull','-b:a','64k' if laco else '72k',A+'/som/'+a],input=y.astype('f4').tobytes(),check=True)
            sp=abs(np.fft.rfft(y[:R*2]));cen=(sp*np.fft.rfftfreq(len(y[:R*2]),1/R)).sum()/sp.sum()
            rel.append(f'{a[:-4]} {len(y)/R:.1f}s {cen:.0f}Hz pico{abs(y).max():.2f}');q.append(a[:-4])
        L.append(dict(id=sid,n=nome,q=qd,h=hoje,o=[x[-1] for x in q],r=int(sid in D2),l=int(laco)))
    J.append(dict(g=gn,s=L))
# o som de hoje também vira arquivo
from playwright.sync_api import sync_playwright
import base64
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.add_script_tag(path=A+'/hoje.js')
    for x in J:
        for s in x['s']:
            if not s['h']:continue
            y=np.frombuffer(base64.b64decode(g.evaluate('([h,n])=>grava(h,n)',[s['h'],6])),'f4')
            assert abs(y).max()>.005,s['id']
            subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','1','-i','-','-af','apad=pad_dur=0.12','-b:a','72k',f"{A}/som/{s['id']}_h.mp3"],input=np.clip(y,-1,1).tobytes(),check=True)
            s['h']=1
    b.close()
json.dump(J,open(A+'/sons.json','w'),ensure_ascii=False,separators=(',',':'))
# um pacote por assunto: a página carrega só o que está aberto
for i,g in enumerate(J):json.dump({o:base64.b64encode(open(f'{A}/som/{o}.mp3','rb').read()).decode() for s in g['s'] for o in [s['id']+'_'+x for x in s['o']]+([s['id']+'_h'] if s['h'] else [])},open(f'{A}/som{i}.json','w'))
h=open(A+'/pagina.html',encoding='utf8').read().replace('/*SONS*/',json.dumps(J,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'));open(A+'/index.html','w',encoding='utf8').write(h)
print(sum(len(g['s']) for g in J),'sons',len(rel),'opções',sum(os.path.getsize(f) for f in glob.glob(A+'/som/*'))//1024,'KB','sem som hoje:',sum(not s['h'] for g in J for s in g['s']))
open('/tmp/sfx/rel.txt','w').write('\n'.join(rel))
