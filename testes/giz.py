# Jogo em giz de cera: liga pelo botão, o papel ganha cor, fica salvo e volta. Uso: python3 testes/giz.py [foto.jpg]
import sys,asyncio,base64,io,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],F=[],ok=(n,c,x='')=>R.push([!!c,n,String(x)]),P=S.eu,B=document.getElementById('img_'),esp=n=>new Promise(r=>setTimeout(r,n)),x=g.R.getContext();window.__para=true;
const q=n=>{for(let i=0;i<n;i++)g.quadro(1/30)},foto=()=>{for(let i=0;i<3;i++)g.pinta(.03);F.push(g.R.domElement.toDataURL('image/jpeg',.9))},conta=()=>g.gzM.reduce((a,b)=>a+(b>200),0);
B.click();ok('botão',g.GF.giz&&B.textContent==='Imagem: giz de cera',B.textContent);foto();g.comeca();S.h=10;S.chuva=0;S.fome=S.sede=S.ene=90;ok('começa em papel',conta()===0);
P.x=3;P.z=214;q(5);for(let i=0;i<60;i++){q(1);g.andaGiz(1/30)}const a=conta();ok('cor nasce em volta',a>10,a);for(let i=0;i<120;i++){P.x=3-i*.25;q(1);g.andaGiz(1/30)}const b=conta();ok('andar pinta mais',b>a*1.3,a+' > '+b);
S.fr.l.length=0;S.fr.l.push(g.novaNau('medio',6));g.noCais(0);Object.assign(S.nav,{x:-20,z:300,r:1.3});S.bordo={x:0,z:-8.24,r:0,l:1};g.J.y=1;g.CAM.yaw=1.3;g.CAM.pit=.28;for(let i=0;i<150;i++){q(1);g.andaGiz(1/30)}foto();ok('navegar pinta o mar',conta()>b*1.6,conta());g.J.y=0;
S.bordo=null;S.nav.z=300;P.x=0;P.z=-9.5;q(5);for(let i=0;i<40;i++){q(1);g.andaGiz(1/30)}g.CAM.yaw=0;q(20);foto();g.entra();await esp(900);q(20);foto();ok('dentro de casa',g.den);g.sai();await esp(900);q(5);
S.h=21;P.x=3;P.z=200;for(let i=0;i<60;i++){q(1);g.andaGiz(1/30)}foto();S.chuva=2;S.h=11;for(let i=0;i<60;i++){q(1);g.andaGiz(1/30)}foto();S.chuva=0;ok('sem erro da placa',x.getError()===0);
for(let i=0;i<80;i++)g.andaGiz(1/30);g.salvar?g.salvar():0;ok('guarda no jogo',S.gz&&S.gz.length<4000,S.gz&&S.gz.length);const n=conta();
const t=(m,f)=>{f();for(let i=0;i<6;i++)g.pinta(.02);const b=new Uint8Array(4);x.readPixels(0,0,1,1,x.RGBA,x.UNSIGNED_BYTE,b);const t0=performance.now();for(let i=0;i<8;i++){g.quadro(1/30);g.pinta(.02)}x.readPixels(0,0,1,1,x.RGBA,x.UNSIGNED_BYTE,b);return m+' '+((performance.now()-t0)/8|0)};S.h=10;P.x=3;P.z=214;q(5);const T=[t('giz',()=>{}),t('leve',()=>{g.ligaGiz(0);g.nivelG(0)}),t('bonito',()=>g.nivelG(1))];g.ligaGiz(1);return[R,F,n,T,JSON.stringify(S)]}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p,w=600,h=277);await pg.goto("http://localhost:8771/index.html#debug");await pg.wait_for_function("window.pronto===true",timeout=90000);av=[];pg.on("console",lambda m:av.append(m.text[:300]) if ('THREE' in m.text or 'WebGL' in m.text) else None)
        R,F,n,T,sv=await pg.evaluate(JS);print('tempo por quadro no robô (ms):',T)
        await pg.evaluate("s=>{window.onpagehide=null;Object.defineProperty(document,'hidden',{value:false});localStorage.setItem('mare_v1',s)}",sv);await pg.evaluate("()=>{Storage.prototype.setItem=()=>{}}");await pg.reload();await pg.wait_for_function("window.pronto===true",timeout=90000)
        r=await pg.evaluate("()=>{const g=__g;window.__para=true;g.comeca();for(let i=0;i<3;i++){g.quadro(.01);g.pinta(.01)}return[g.GF.giz,g.gzM.reduce((a,b)=>a+(b>200),0)]}");R.append([r[0] and abs(r[1]-n)<30,'volta pintado depois de fechar',f'{n} > {r}'])
        for c,t,x in R:print('ok ' if c else 'RUIM',t,x)
        print(sum(1 for r in R if r[0]),'de',len(R),e,av[:3]);await b.close()
        if len(sys.argv)>1:
            I=[Image.open(io.BytesIO(base64.b64decode(f.split(',')[1]))).resize((950,439)) for f in F];o=Image.new('RGB',(1900,439*((len(I)+1)//2)))
            for i,a in enumerate(I):o.paste(a,((i%2)*950,i//2*439))
            o.save(sys.argv[1],quality=92)
asyncio.run(main())
