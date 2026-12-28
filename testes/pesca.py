# Pesca só com vara: comprar, fazer, pegar, gastar, quebrar. Uso: python3 testes/pesca.py [foto.jpg]
import sys,asyncio,base64,io,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],F=[],ok=(t,c,x='')=>R.push([!!c,t,String(x)]);window.__para=true;g.comeca();g.nivelG(1);S.h=10;S.chuva=0;S.mont=false;const P=S.eu;
const q=n=>{for(let i=0;i<n;i++)g.quadro(1/30)},t=()=>g.atual&&g.atual.t,ch=()=>{S.ene=100;S.fome=S.sede=100},foto=()=>{for(let i=0;i<3;i++)g.pinta(.016);F.push(g.R.domElement.toDataURL('image/jpeg',.9))},bt=k=>{const b=document.querySelector(`[data-vp="${k}"]`);if(!b||b.disabled)return false;b.click();return true},vai=(x,z,n=20)=>{P.x=x;P.z=z;ch();q(n)};
S.varas=[];S.din=100;const lug={rio:[0,0],ponte:[94,8],praia:[-14,0],cais:[7.4,250]};{let x=70;while(g.alt(x,40)>-.2)x+=.3;lug.rio=[x-.3,40];let z=215;while(g.alt(-14,z)>-1)z+=.3;lug.praia=[-14,z-.4]}
for(const k in lug){vai(...lug[k]);const a=t();ok('sem vara não pesca: '+k,a!=='Pescar'&&a!=='Pegar a vara',a)}
vai(...lug.rio,130);ok('dica uma vez',S.fez.vara===1&&/vara/.test(document.getElementById('aviso').textContent));
for(const [x,z,n] of [[6.5,207.4,'praia'],[70,11.4,'ponte']]){vai(x,z);ok('mercado da '+n,t()==='Mercado de pesca'&&Math.hypot(P.x-x,P.z-z)<1.2,t()+' '+P.x.toFixed(1)+','+P.z.toFixed(1))}
g.CAM.yaw=.35;g.CAM.d=9;g.CAM.pit=.25;q(30);foto();if(g.atual)g.atual.f();ok('compra',bt('c_vara')&&S.varas.length===1&&S.varas[0].l===1&&S.din===78,S.din);await new Promise(r=>setTimeout(r,900));R.push([1,'PAINEL','m']);window.__R=[R,F];return[R,F]}"""
J2=r"""async()=>{const [R,F]=window.__R,g=__g,S=g.S,P=S.eu,ok=(t,c,x='')=>R.push([!!c,t,String(x)]),q=n=>{for(let i=0;i<n;i++)g.quadro(1/30)},t=()=>g.atual&&g.atual.t,ch=()=>{S.ene=100;S.fome=S.sede=100},foto=()=>{for(let i=0;i<3;i++)g.pinta(.016);F.push(g.R.domElement.toDataURL('image/jpeg',.9))},bt=k=>{const b=document.querySelector(`[data-vp="${k}"]`);if(!b||b.disabled)return false;b.click();return true},vai=(x,z,n=20)=>{P.x=x;P.z=z;ch();q(n)};
g.fecha();let x=70;while(g.alt(x,40)>-.2)x+=.3;let z=215;while(g.alt(-14,z)>-1)z+=.3;const lug={rio:[x-.3,40],ponte:[94,8],praia:[-14,z-.4],cais:[7.4,250]};
for(const k in lug){vai(0,-40,10);for(let i=0;i<60;i++){g.J.y=1;q(4)}g.J.y=0;vai(...lug[k]);const a=t();if(a==='Pegar a vara')g.atual.f();q(55);ok('pega e pesca: '+k,a==='Pegar a vara'&&t()==='Pescar',a+' / '+t());if(k==='rio'||k==='cais'){P.r=k==='rio'?1.57:1.57;g.CAM.yaw=2.4;g.CAM.d=5;g.CAM.pit=.2;q(25);P.r=1.57;q(1);foto()}}
{const n=S.varas[0].d,p=S.inv.peixe;for(let i=0;i<10;i++){ch();q(5);if(t()==='Pescar')g.atual.f()}ok('pescou',S.inv.peixe>p,S.inv.peixe-p);ok('gastou',S.varas[0].d<n,S.varas[0].d.toFixed(0))}
window.__fer=0;{const e=document.querySelector('#fazer');q(5);window.__fer='vara';q(10);foto();window.__fer=null}
// fazer
S.varas=[];Object.assign(S.inv,{galho:0,fibra:0,tecido:0,linha:0});{const a=g.ARV?g.ARV.find(a=>Math.abs(a.x)<60&&a.z>20&&a.z<120):null;S.fer.machado=1;if(a){vai(a.x+(a.R||.45)+.9,a.z);if(/^Cortar/.test(t()||'')){g.atual.f();await new Promise(r=>setTimeout(r,2000))}}ok('árvore dá galho e fibra',S.inv.galho>=2&&S.inv.fibra>=1,t()+' '+S.inv.galho+' '+S.inv.fibra);S.inv.galho=2;S.inv.fibra=2}
const cq=x=>{const b=document.querySelector('#pn '+x);b&&b.click();return !!b},cat=k=>document.querySelector(`#pn [data-cat="${k}"]`);
g.abre('alf');ok('abre no alforje, sem receitas',!document.querySelector('#pn [data-vp]')&&!cat('pesca'));ok('aba Criar mostra as categorias',cq('[data-aba="1"]')&&document.querySelectorAll('#pn [data-cat]').length===5);
const ab=k=>{if(cat(k).getAttribute('aria-expanded')!=='true')cat(k).click();return cat(k).getAttribute('aria-expanded')==='true'&&document.querySelectorAll('#pn [aria-expanded=true]').length===1};
ok('rasga pano',ab('mat')&&bt('rasga')&&S.inv.tecido===1&&!bt('rasga'));ok('faz linha',ab('pesca')&&bt('f_linha')&&S.inv.linha===1);ok('faz vara',bt('f_vara')&&S.varas.length===1&&S.varas[0].l===0);ok('ferramenta só mostra onde se faz',ab('fer')&&document.querySelectorAll('#pn .onde').length>0&&!document.querySelector('#pn [data-r]'));cat('fer').click();ok('fecha a categoria',!document.querySelector('#pn [aria-expanded=true]'));ok('volta para o alforje',cq('[data-aba="0"]')&&!cat('pesca')&&document.querySelector('#pn .t'));g.fecha();
vai(...lug.rio);if(t()==='Pegar a vara')g.atual.f();let n=0;while(S.varas.length&&n<70){ch();q(5);if(t()==='Pescar'){g.atual.f();n++}else break}ok('vara de galho quebra em 18',n===18&&!S.varas.length,n);q(6);ok('quebrou, não pesca',t()!=='Pescar');
// embarcações
S.varas=[{l:1,d:100}];S.fr.l.length=0;S.fr.l.push(g.novaNau('bote',1));g.noCais(0);Object.assign(S.nav,{x:60,z:300,r:0});S.bordo=null;P.x=0;P.z=-40;q(3);S.bordo={x:0,z:0,r:0,l:1};q(20);const a1=t();q(90);const a2=t();if(a2==='Pegar a vara')g.atual.f();q(8);ok('botinho: pula, depois pega a vara e pesca',a1==='Pular na água'&&t()==='Pescar',a1+' / '+a2+' / '+t());g.CAM.d=6;g.CAM.yaw=2.5;q(20);foto();
S.fr.l.length=0;S.fr.l.push(g.novaNau('medio',6));g.noCais(0);Object.assign(S.nav,{x:60,z:310,r:.4});let c=0;for(const z of [-1,-2,-3,-4,-5]){S.bordo={x:2.6,z,r:1.57,l:0};q(110);if(t()==='Pegar a vara'){g.atual.f();q(8)}if(t()==='Pescar'){c=1;break}}ok('navio: pesca na amurada',c,t());g.CAM.yaw=.9;g.CAM.d=7;q(20);foto();
S.bordo=null;S.varas=[{l:1,d:100},{l:0,d:40}];g.modoB&&g.modoB();vai(0,20,5);g.abre('alf');return[R,F]}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);await pg.goto("http://localhost:8771/index.html#debug");await pg.wait_for_function("window.pronto===true",timeout=90000);await pg.evaluate(JS);s1=await pg.screenshot();R,F=await pg.evaluate(J2);await pg.wait_for_timeout(900);s2=await pg.screenshot()
        R=[r for r in R if r[1]!='PAINEL']
        for c,t,x in R:print('ok ' if c else 'RUIM',t,x)
        print(sum(1 for r in R if r[0]),'de',len(R),e);await b.close()
        if len(sys.argv)>1:
            I=[Image.open(io.BytesIO(x)).convert('RGB').resize((844,390)) for x in [base64.b64decode(f.split(',')[1]) for f in F]+[s1,s2]];o=Image.new('RGB',(1688,390*((len(I)+1)//2)))
            for i,a in enumerate(I):o.paste(a,((i%2)*844,i//2*390))
            o.save(sys.argv[1])
asyncio.run(main())
