# Confere se o corte do que não se vê (cone da câmera e o que está escondido atrás de casa ou morro) tira algo que aparecia.
# Precisa de _t.html: cópia do index com o gancho __x. Uso: python3 testes/some.py [quantos] [semente] [pasta de fotos]
import sys,asyncio,json,base64,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
RA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
s=open(RA+'/index.html').read();a="window.__g={get MI(){return MI},";assert s.count(a)==1
open(RA+'/_t.html','w').write(s.replace(a,a+"__x:{GEO,ART,gm,THREE,scene,TIPOS,instA,VI:VIlv,CAIXAS,HOZ,ENX,instL,vista},"))
N=int(sys.argv[1]) if len(sys.argv)>1 else 40;SE=int(sys.argv[2]) if len(sys.argv)>2 else 1;PA=sys.argv[3] if len(sys.argv)>3 else ''
JS=r"""([n0,n1,se,h])=>{const g=__g,S=g.S,V=g.__x.VI,R=g.R,gl=R.getContext();if(!window.__ini){window.__ini=1;window.__para=true;g.comeca();g.ligaGiz(0);g.nivelG(1);S.chuva=0}S.h=h;const out=[],W=gl.drawingBufferWidth,H=gl.drawingBufferHeight;
let sd=se*7919+n0*31;const rnd=()=>(sd=(sd*16807+11)%2147483647)/2147483647;
const foto=off=>{V.off=off;V.t=0;V.suj=true;V.n=-1;g.cam.updateMatrixWorld();g.__x.vista(0);R.shadowMap.needsUpdate=true;R.setRenderTarget(null);R.info.reset();R.render(g.scene,g.cam);const p=new Uint8Array(W*H*4);gl.readPixels(0,0,W,H,gl.RGBA,gl.UNSIGNED_BYTE,p);return[p,R.info.render.triangles,R.info.render.calls]};
for(let i=n0;i<n1;i++){const a=i%4;S.eu.x=a===0?rnd()*340-170:rnd()*110-55;S.eu.z=a===0?rnd()*330-170:a===3?rnd()*60+10:195+rnd()*62;g.CAM.yaw=rnd()*6.28;g.CAM.pit=.08+rnd()*.5;for(let k=0;k<12;k++)g.quadro(1/30);
foto(true);const [A,ta,ca]=foto(true),[B,tb,cb]=foto(false);let d=0,mx=0,xs=0,ys=0;for(let q=0;q<A.length;q+=4){const e=Math.abs(A[q]-B[q])+Math.abs(A[q+1]-B[q+1])+Math.abs(A[q+2]-B[q+2]);if(e>40){d++;xs+=q/4%W;ys+=q/4/W|0}}const o={i,x:+S.eu.x.toFixed(1),z:+S.eu.z.toFixed(1),yaw:+g.CAM.yaw.toFixed(2),dif:d,ta,tb,ca,cb};if(d>30){o.em=[xs/d|0,H-(ys/d|0)];const c=document.createElement('canvas');c.width=W;c.height=H*2;const x=c.getContext('2d');[A,B].forEach((P,j)=>{const I=x.createImageData(W,H);for(let y=0;y<H;y++)I.data.set(P.subarray((H-1-y)*W*4,(H-y)*W*4),y*W*4);for(let q=3;q<I.data.length;q+=4)I.data[q]=255;x.putImageData(I,0,j*H)});o.f=c.toDataURL('image/jpeg',.8)}out.push(o)}V.off=false;return out}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);await pg.goto("http://localhost:8771/_t.html#debug");await pg.wait_for_function("window.pronto===true",timeout=90000);T=[]
        for k in range(0,N,5):
            for o in await pg.evaluate(JS,[k,min(N,k+5),SE,[8,10,15,17][k//5%4]]):
                f=o.pop('f',None);T.append(o)
                if f:
                    print(json.dumps(o))
                    if PA:open(f"{PA}/some{o['i']}.jpg",'wb').write(base64.b64decode(f.split(',')[1]))
        print('vistas',len(T),'com diferença',sum(o['dif']>30 for o in T),'triângulos',sum(o['ta'] for o in T)//len(T),'->',sum(o['tb'] for o in T)//len(T),'chamadas',sum(o['ca'] for o in T)//len(T),'->',sum(o['cb'] for o in T)//len(T),e);await b.close()
asyncio.run(main());os.remove(RA+'/_t.html')
