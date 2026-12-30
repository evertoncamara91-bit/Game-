# Nado: personagem, bandido e cavalo nadam; os outros bichos não entram na água. Uso: python3 testes/nado.py [foto.jpg]
import sys,asyncio,base64,io,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""()=>{const g=__g,S=g.S,R=[],F=[],ok=(t,c,x='')=>R.push([!!c,t,String(x)]);window.__para=true;g.comeca();g.nivelG(1);S.h=10;S.chuva=0;S.ene=100;S.fome=S.sede=90;
const q=(n,f)=>{for(let i=0;i<n;i++){g.quadro(1/30);f&&f(i)}},na=()=>document.body.classList.contains('nada'),foto=()=>{for(let i=0;i<3;i++)g.pinta(.016);F.push(g.R.domElement.toDataURL('image/jpeg',.9))},P=S.eu,agua=(x,z)=>-1.15+g.onda(x,z,g.aguaU.t.value),fundo=(x,z)=>agua(x,z)-g.alt(x,z);
const vai=(x,z)=>{P.x=x;P.z=z};const limpo=(d,x0=-14)=>{for(let z=236;z<330;z+=1)if(fundo(x0,z)>d)return z};
S.mont=false;ok('sem cachorro',!g.BC.some(o=>o.b.k==='Pug')&&!S.bic.some(b=>b.k==='Pug'));
// entra andando pela praia
const zf=limpo(2.2);vai(-14,zf-14);g.CAM.yaw=0;g.CAM.d=8;q(10);ok('seco não nada',!na());g.J.y=1;let n=0;q(420,()=>{if(!na())n++});ok('entra andando e começa a nadar',na(),'z '+P.z.toFixed(1)+' fundo '+fundo(P.x,P.z).toFixed(1));const v=g.vel;ok('velocidade de nado',v>2&&v<3,v.toFixed(2));
const e=g.eu||null;ok('energia gasta',S.ene<100&&S.ene>60,S.ene.toFixed(0));g.CAM.yaw=1.2;g.CAM.pit=.3;q(9);foto();q(8);foto();
const z0=P.z;q(150);ok('passa do fundo antigo',fundo(P.x,P.z)>4||P.z>z0+4,'fundo '+fundo(P.x,P.z).toFixed(1));g.J.y=0;q(60);g.CAM.yaw=.8;q(20);foto();ok('parado boia',na());
g.sacar();q(3);ok('não saca arma na água',!g.MI.on);
P.x=-20;g.CAM.yaw=Math.PI;g.J.y=1;q(900);ok('volta e sai andando',!na(),'z '+P.z.toFixed(1));g.J.y=0;
// chapéu
{S.per={...(S.per||{}),nome:'T',sx:0,rs:0,pe:0xd9a074,cab:1,cc:0x3b2416,ol:0x5a3a1e,bb:5,mk:0,po:1,al:1,tp:0,c1:0xb8432a,c2:0x7a4a26,cx:0xe9d9b0,bt:0,c3:0x3f5f86,bo:0x5b3018,ch:1,c5:0xd9b06c,ln:1,c4:0xe9b93f};S.chp=null;vai(-14,zf-14);q(8);ok('chapéu na cabeça em terra',!S.chp);vai(-14,zf+3);q(3);ok('chapéu cai na água',!!S.chp);g.CAM.yaw=.6;g.CAM.d=6;q(50);foto();ok('oferece pegar o chapéu',g.atual&&g.atual.t==='Pegar o chapéu',g.atual&&g.atual.t);P.x+=9;q(20);const d=Math.hypot(S.chp.x-P.x,S.chp.z-P.z);ok('chapéu fica boiando para trás',d>4&&(!g.atual||g.atual.t!=='Pegar o chapéu'),d.toFixed(1));P.x=S.chp.x+1;P.z=S.chp.z;q(8);if(g.atual)g.atual.f();q(5);ok('pegou o chapéu',!S.chp)}
// chapéu de bandido
{S.band=S.dia+9;const X=g.CB.x+30,Z=g.CB.z+22,b=g.mkBandido(X,Z,{chefe:1});vai(X+3,Z);S.vida=100;q(5);b.vida=1;g.fere(b,50,{x:1,z:0});q(70);const c0=S.per.re;vai(b.x+.6,b.z);q(60);if(g.atual&&/chapéu/.test(g.atual.t))g.atual.f();q(5);ok('usa o chapéu do bandido',S.per.ch===7&&S.per.re!==c0&&g.tiraR(S.per.re)[0]==='feltro'&&!S.chp,c0+' > '+S.per.re+' '+(g.atual&&g.atual.t))}
// rio e ponte
{const x=g.rioX?g.rioX(40):86+24*Math.sin(40/48)+9*Math.sin(40/19);vai(x,40);q(20);ok('rio: nada',na()===fundo(x,40)>1.1,'fundo '+fundo(x,40).toFixed(1))}
// cais
vai(9.2,250);q(20);const nc=na();const a=g.acoes&&0;q(10);ok('cais: oferece subir',!nc||g.atual&&g.atual.t==='Subir no cais',nc+' '+(g.atual&&g.atual.t));if(nc&&g.atual){g.atual.f();q(20);ok('subiu no cais',!na()&&P.x<8)}
// navio
S.fr.l.length=0;S.fr.l.push(g.novaNau('medio',6));g.noCais(0);Object.assign(S.nav,{x:60,z:310,r:.4});S.bordo={x:g.C.sobe[0],z:g.C.sobe[1],r:0,l:0};q(20);ok('oferece pular',g.atual&&g.atual.t==='Pular na água',g.atual&&g.atual.t);if(g.atual)g.atual.f();q(6);ok('pulou e nada',na()&&!S.bordo);g.CAM.yaw=2.2;g.CAM.d=12;q(30);foto();
{let dentro=0;const [a]=g.nvL(P.x,P.z);g.CAM.yaw=Math.atan2(S.nav.x-P.x,S.nav.z-P.z);g.J.y=1;q(120,()=>{const [a,b]=g.nvL(P.x,P.z);if(Math.abs(a)<g.larg(g.C,b,.1)&&b>g.C.pp&&b<g.C.pr)dentro++});g.J.y=0;ok('casco barra quem nada',!dentro,dentro)}
q(20);ok('oferece subir a bordo',g.atual&&g.atual.t==='Subir a bordo',g.atual&&g.atual.t);
// botinho
S.fr.l.length=0;S.fr.l.push(g.novaNau('bote',1));g.noCais(0);Object.assign(S.nav,{x:60,z:300,r:0});S.bordo={x:0,z:0,r:0,l:1};q(30);ok('botinho: oferece pular',g.atual&&g.atual.t==='Pular na água',g.atual&&g.atual.t);if(g.atual){g.atual.f();q(10);ok('botinho: pulou',na())}
// cavalo
{const x=86+24*Math.sin(60/48)+9*Math.sin(60/19);S.cav.x=x-22;S.cav.z=60;vai(x-22,60);S.mont=true;g.CAM.yaw=Math.PI/2;g.CAM.d=9;g.J.y=1;let mi=9,fm=0;q(330,()=>{const f=fundo(S.cav.x,S.cav.z);if(f>fm){fm=f;}});g.J.y=0;ok('cavalo atravessa o rio',S.cav.x>x+6,'fundo '+fm.toFixed(1));S.cav.x=x;S.cav.z=60;q(12);foto();S.mont=false}
// bandido
{const z=g.CB.z,x=86+24*Math.sin(z/48)+9*Math.sin(z/19);S.band=S.dia+9;S.vida=100;vai(x,z);const b=g.mkBandido(x+1,z+5,{});b.luta=14;q(30);const y=b.g.position.y;ok('bandido boia',fundo(b.x,b.z)>1.1&&y>agua(b.x,b.z)-1.7&&y<agua(b.x,b.z),y.toFixed(2)+' fundo '+fundo(b.x,b.z).toFixed(1));g.CAM.yaw=.3;g.CAM.d=7;foto();ok('chapéu dele também cai',b.per.ch===0||!b.per.ch);for(const n of g.BN)n.morto=20;q(3)}
// bichos soltos por 4 minutos de jogo, com susto
{vai(0,20);let molhou={},tot={};const ria=(x,z)=>g.riaD?g.riaD(x,z):9;S.mont=true;S.cav.x=0;S.cav.z=30;for(let k=0;k<24;k++){const T=[...g.BC,...S.gado.map(b=>({b:{...b,k:'boi',__r:b}}))],o=T[k%T.length],b=o.b.__r||o.b;S.cav.x=b.x+4;S.cav.z=b.z+2;g.J.y=1;g.CAM.yaw=Math.atan2(b.x-S.cav.x,b.z-S.cav.z);q(150,i=>{if(i<20)return;for(const o of g.BC)if(o.b.k!=='Horse'){tot[o.b.k]=(tot[o.b.k]||0)+1;if(fundo(o.b.x,o.b.z)>.15&&!g.noSeco?.(o.b.x,o.b.z))molhou[o.b.k]=(molhou[o.b.k]||0)+1}for(const b of S.gado){tot.boi=(tot.boi||0)+1;if(fundo(b.x,b.z)>.6)molhou.boi=(molhou.boi||0)+1}})}g.J.y=0;ok('bichos não entram na água',Object.values(molhou).every(v=>v<20),JSON.stringify(molhou)+' de '+JSON.stringify(tot))}
// jogado na água, sai sozinho
{const o=g.BC.find(o=>o.b.k==='Pig'),x=86+24*Math.sin(60/48)+9*Math.sin(60/19);o.b.x=x-9;o.b.z=60;vai(x-14,64);S.mont=false;q(300);ok('bicho molhado sai',fundo(o.b.x,o.b.z)<.1,fundo(o.b.x,o.b.z).toFixed(2))}
return[R,F]}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);await pg.goto("http://localhost:8771/index.html#debug");await pg.wait_for_function("window.pronto===true",timeout=90000);R,F=await pg.evaluate(JS)
        for c,t,x in R:print('ok ' if c else 'RUIM',t,x)
        print(sum(r[0] for r in R),'de',len(R),e);await b.close()
        if len(sys.argv)>1:
            I=[Image.open(io.BytesIO(base64.b64decode(f.split(',')[1]))).resize((844,390)) for f in F];o=Image.new('RGB',(1688,390*((len(I)+1)//2)))
            for i,a in enumerate(I):o.paste(a,((i%2)*844,i//2*390))
            o.save(sys.argv[1])
asyncio.run(main())
