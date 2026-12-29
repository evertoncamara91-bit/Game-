# Navegar sozinho: leme pelo guia, rumo mantido, olhar para o lado e canhão com toque de verdade. Uso: python3 testes/leme.py [pasta para fotos]
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
R=[]
def ok(t,c,x=''):R.append(bool(c));print('ok ' if c else 'RUIM',t,x)
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);ev=lambda js,a=None:pg.evaluate("async a=>{const g=__g,S=g.S,q=n=>{for(let i=0;i<n;i++)g.quadro(1/30)},w=t=>new Promise(r=>setTimeout(r,t));"+js+"}",a)
        await ev("window.__para=true;g.comeca();S.din=99999;S.gado.length=0;S.cli={k:'sol',h:9999};S.chuva=0;S.h=10;S.ini=S.dia;S.fez.crz=1")
        await ev("window.mar=k=>{S.fr.l=[];S.fr.at=-1;S.bordo=null;g.acFr('compra:'+k);const A=g.nauA();A.n=g.CLS[k].CANH.length;A.bp=A.bi=20;S.fr.at=0;Object.assign(S.nav,{x:20,z:300,r:.8});S.eu.x=20;S.eu.z=300;S.bordo={x:0,z:g.C.lz,r:0,l:0};q(3);g.CANH.forEach(c=>c.visible=true);g.timaoOn();g.NAU.v=0;g.NAU.rc=0;g.J.x=g.J.y=0;q(5)};mar('medio')")
        r=await ev("const r0=S.nav.r;g.CAM.yaw=r0+1.5;g.CAM.tq=1e12;g.J.y=1;q(150);return [S.nav.r-r0,g.NAU.v,g.CAM.yaw-S.nav.r]");ok('olhando para o lado, o navio segue reto',abs(r[0])<.06 and r[1]>3 and abs(r[2]-1.5)<.1,r)
        r=await ev("g.J.y=0;const r0=S.nav.r;q(90);return [S.nav.r-r0,g.NAU.v,document.body.classList.contains('rumo'),getComputedStyle(document.querySelector('#joy'),'::after').content]");ok('soltou o guia: mantém rumo e força',abs(r[0])<.05 and r[1]>4 and r[2],r)
        r=await ev("const r0=S.nav.r;g.J.x=.9;g.J.y=.4;q(60);const d=S.nav.r-r0;g.J.x=-.9;q(110);return [d,S.nav.r-r0-d,g.CAM.yaw-S.nav.r]");ok('direita vira para a direita, esquerda para a esquerda',r[0]<-.12 and r[1]>.12,r);ok('a câmera acompanha o navio na curva',abs(r[2]-1.5)<.15,r[2])
        r=await ev("g.J.x=0;g.J.y=-1;q(110);g.J.y=0;q(60);return [g.NAU.v,document.body.classList.contains('rumo')]");ok('puxou para trás: freia e fica parado',r[0]<.8 and not r[1],r)
        r=await ev("Object.assign(S.nav,{x:20,z:330,r:Math.PI});g.J.y=1;q(120);g.J.y=0;let m=9e9,n=0,v=1;for(;n<1500&&v>.3;n++){q(1);v=g.NAU.v;m=Math.min(m,S.nav.z)}return [S.nav.x,S.nav.z,n,g.nauA().c,document.querySelector('#aviso').textContent]");ok('para sozinho antes da terra, sem bater',r[3]>=99.9 and r[2]<1500,r)
        # canhão
        async def toca(ms=60):
            bx=await pg.locator('#arma').bounding_box();cd=await pg.context.new_cdp_session(pg);P=[{'x':bx['x']+bx['width']/2,'y':bx['y']+bx['height']/2}]
            await cd.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':P});await pg.wait_for_timeout(ms);await cd.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});await pg.wait_for_timeout(40)
        for k in ['barco','caravela','medio','nau','explora','combate']:
            for lado in (1.57,-1.57):
                r=await ev("mar(a[0]);Object.assign(S.nav,{x:20,z:330,r:.8});if(!g.CANH.some(c=>c.s===Math.sign(a[1])))return null;g.CAM.tq=1e12;g.CAM.yaw=S.nav.r+a[1];q(2);g.nauA().bi=0;return [g.nauA().bp,g.nauA().mu]",[k,lado])
                if r is None:continue
                T=[]
                for ms in (50,700):
                    await toca(ms);T.append(await ev("let m=g.TI.length;for(let i=0;i<8;i++){await w(45);q(1);m=Math.max(m,g.TI.length)}const s=g.TI.map(t=>Math.sign(Math.sin(Math.atan2(t.vx,t.vz)-S.nav.r)));const o=[m,s.every(v=>v===Math.sign(a)),g.nauA().bp,g.nauA().mu];q(200);return o",lado))
                ok(f'{k}, lado {"direito" if lado<0 else "esquerdo"}: toque curto e toque demorado atiram',all(t[0]>0 and t[1] and t[3]=='p' for t in T) and T[1][2]==18,T)
        r=await ev("mar('medio');const A=g.nauA();A.bp=0;A.bi=5;g.CAM.yaw=S.nav.r+1.57;q(1);g.sacar();await w(350);q(1);const a1=[g.TI.length,A.mu,A.bi];q(200);A.bi=0;g.NAU.rc=0;g.sacar();return [a1,g.NAU.rc,document.querySelector('#aviso').textContent]");ok('acabou um tipo: usa o outro',r[0][0]>=3 and r[0][1]=='i' and r[0][2]==4,r);ok('sem bala nenhuma avisa e não finge recarregar',r[1]==0 and 'Acabaram' in r[2],r[1:])
        r=await ev("""const L=[];for(const [d,an] of [[45,1.57],[70,1],[70,2.1],[95,1.57],[60,-1.3]]){mar('medio');Object.assign(S.nav,{x:-60,z:320,r:0});for(let i=0;i<30&&!g.INI.st;i++)g.criaI('medio');const I=g.INI;g.CAM.yaw=S.nav.r;let c0=100;I.c=100;I.dec=1;const pos=()=>Object.assign(I,{st:'caca',x:-60+Math.sin(an)*d,z:320+Math.cos(an)*d,r:.6,rc:99,v:0});for(let v=0;v<4;v++){pos();q(1);g.NAU.rc=0;g.fimT();g.bordada();for(let i=0;i<8;i++){await w(45);pos();S.nav.x=-60;S.nav.z=320;S.nav.r=0;q(1)}for(let i=0;i<75;i++){pos();S.nav.x=-60;S.nav.z=320;S.nav.r=0;q(1)}}g.NAU.rc=0;pos();q(1);L.push([d,an,Math.round(100-I.c),document.body.classList.contains('alvo')]);I.st='';q(2)}return L""");ok('olhando para a proa, a salva procura o inimigo e acerta',sum(x[2]>0 for x in r)>=4,r)
        r=await ev("mar('medio');S.trp={c:0,a:0,p:0};g.CAM.yaw=S.nav.r+1.57;g.bordada();return g.NAU.rc");ok('recarga de 5 segundos sozinho',abs(r-5)<.01,r)
        if len(sys.argv)>1:
            await ev("mar('medio');Object.assign(S.nav,{x:0,z:345,r:0});for(let i=0;i<30&&!g.INI.st;i++)g.criaI('caravela');g.J.y=1;q(100);g.J.y=0;q(30);Object.assign(g.INI,{st:'caca',x:S.nav.x+42,z:S.nav.z+4,r:.4,rc:99});g.CAM.yaw=1.45;q(3);g.gzM.fill(255);g.gzM[0]=9;g.andaGiz(.1);g.bordada();await w(300);q(4);g.pinta(.03);await w(300)");await pg.screenshot(path=sys.argv[1]+'/le.png')
        print(sum(R),'de',len(R),e);await b.close()
asyncio.run(main())
