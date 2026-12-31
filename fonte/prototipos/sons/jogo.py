# Monta ../../../sons.json (o que o jogo toca) com as escolhas do dono (escolhas.json: som -> letra).  python3 jogo.py <pasta sounds> <clone>
# A altura é igualada pelo que o alto-falante do celular mostra: grave abaixo de 300 Hz quase não conta. O volume de cada som no jogo fica em SXV (fonte/sfx.js).
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'monta.py'),encoding='utf8').read().split("os.makedirs(")[0])
import base64
from scipy.signal import butter,sosfilt
HP=butter(1,300,'hp',fs=R,output='sos')
E=json.load(open(A+'/escolhas.json'));T={s[0]:s for _,S in G for s in S}
SOLTO={'passo_madeira','passo_pedra','passo_agua','passo_areia','passo_grama','escada','contagem'}
SEMUSO={'galinha'}  # ainda não existe no jogo
def junta(o,laco,sid):
    cam=[]
    for t in o:
        p,n,at,tom,v,cor=parte(t);f=acha(p,n);x=le(f if p not in 'lp' else LIB+'/'+f)
        if cor:
            x=x[int(cor[0]*R):int((cor[0]+cor[1])*R)].copy();k=min(len(x),int(.25*R));x[-k:]*=np.linspace(1,0,k)
        if tom!=1:x=np.interp(np.arange(0,len(x)-1,tom),np.arange(len(x)),x)
        cam.append((int(at*R),x/forca(x)*v))
    y=np.zeros(max(a+len(x) for a,x in cam))
    for a,x in cam:y[a:a+len(x)]+=x
    mx=9.5 if laco else 4
    if len(y)>mx*R:
        y=y[:int(mx*R)]
        if not laco:y[-R:]*=np.linspace(1,0,R)**1.5
    k=min(400,len(y)//3)
    if not laco:y[:k//10]*=np.linspace(0,1,k//10);y[-k:]*=np.linspace(1,0,k)
    w=sosfilt(HP,y);y=y/(np.sqrt((w**2).mean())/.09 if laco else forca(w)/.2)
    m=abs(y).max();return np.where(abs(y)>.6,np.sign(y)*(.6+.38*np.tanh((abs(y)-.6)/.38)),y) if m>.6 else y
O={}
for sid,e in E.items():
    if e not in list('abcdefgh') or sid in SEMUSO:continue
    s=T[sid];o=s[4]['abcdefgh'.index(e)];laco=len(s)>5
    vs=[[re.sub(r'@[\d.]+','',t)] for t in o] if sid in SOLTO else [o]
    if sid=='contagem':vs=vs[:1]
    O[sid]=[]
    for v in vs:
        y=junta(v,laco,sid);r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(R),'-ac','1','-i','-','-ar','32000','-b:a','56k','-f','mp3','-write_xing','1','-'],input=y.astype('f4').tobytes(),capture_output=True,check=True).stdout
        O[sid].append(base64.b64encode(r).decode())
J=os.path.join(A,'../../../sons.json');json.dump(O,open(J,'w'),separators=(',',':'));print(len(O),'sons',sum(map(len,O.values())),'gravações',os.path.getsize(J)//1024,'KB')
