# Ilha do submundo: chegar, andar nas passarelas, contrabando, fundição, agiota, dados, cair, guardas, vulto e flor. Uso: python3 testes/ilha.py
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]);window.__para=true;g.comeca();const esp=t=>new Promise(r=>setTimeout(r,t)),q=(n=3)=>{for(let i=0;i<n;i++)g.quadro(1/30)},t=()=>g.atual&&g.atual.t;S.gado.length=0;S.bic.length=0;S.cli={k:'sol',h:9999};S.chuva=0;S.h=22;S.vig=100;q(30);for(const k in S.inv)S.inv[k]=0;const vai=(x,z)=>{S.mont=false;S.cav.x=-190;S.cav.z=-190;S.eu.x=x;S.eu.z=z;S.ene=S.fome=S.sede=S.vida=100;q(14)},bt=(a,k)=>{const b=document.querySelector(`#pn [data-${a}="${k}"]`);if(!b||b.disabled)return false;b.click();return true};
vai(5.8,254);ok('barqueiro à noite',t()==='Falar com o barqueiro',t());S.h=12;q(14);ok('de dia ele não está',t()!=='Falar com o barqueiro',t());S.h=22;q(14);S.din=200;g.atual&&g.atual.f();ok('passagem por $60',bt('ob','iq:barco')&&S.din===140);await esp(900);q(10);ok('chegou na ilha',g.SL===g.ILA&&g.ILA.m.visible);g.ILT=9999;
// anda ao acaso e nunca cai da passarela
let fora=0,cx=0;for(let i=0;i<60;i++){const a=i*2.399;for(let n=0;n<22;n++){S.eu.x+=Math.sin(a)*.17;S.eu.z+=Math.cos(a)*.17;g.quadro(1/30);if(!g.naAnd(S.eu.x-g.IX,S.eu.z-g.IZ,0))fora++}if(i%4===0)[S.eu.x,S.eu.z]=[g.IX+(g.ANDI[i%9][0]+g.ANDI[i%9][1])/2,g.IZ+(g.ANDI[i%9][2]+g.ANDI[i%9][3])/2]}ok('ninguém cai da passarela',!fora,fora);
// caminho a pé da doca até cada lugar
const rota=[[0,20],[0,10],[-7,6],[-9,-.5],[-20,-.5],[-26,-.5],[-32,-2.4]];S.eu.x=g.IX;S.eu.z=g.IZ+22;q(2);let pres=0;const anda=(a,b)=>{let n=0;while(Math.hypot(S.eu.x-g.IX-a,S.eu.z-g.IZ-b)>.35&&n++<400){const d=Math.atan2(a-(S.eu.x-g.IX),b-(S.eu.z-g.IZ));S.eu.x+=Math.sin(d)*.15;S.eu.z+=Math.cos(d)*.15;g.quadro(1/30)}if(n>=400){pres++;ok('preso indo para '+a+','+b,0,(S.eu.x-g.IX).toFixed(1)+' '+(S.eu.z-g.IZ).toFixed(1))}};for(const p of rota)anda(...p);q(12);ok('chega na taberna andando',t()==='Taberna do Casco',t());for(const p of[[-26,-.5],[-9,-.5],[-6,-5],[0,-7],[0,-15],[-5.4,-19.8]])anda(...p);q(12);ok('chega no contrabando andando',t()==='Ver o contrabando',t());for(const p of[[0,-15],[0,-7],[5,-4],[9,0],[20.5,0],[23.4,-1]])anda(...p);q(12);ok('chega na fundição andando',t()==='Falar com o fundidor',t());for(const p of[[9,0],[6.2,3.2]])anda(...p);q(12);ok('chega no agiota andando',t()==='Falar com o agiota',t());
// dinheiro sujo
S.din=100;S.sujo=0;S.inv.joia=5;g.abreLj('fun',1);ok('joia paga $35 em dinheiro sujo',bt('lj','v:joia')&&S.sujo===35&&S.din===100,S.sujo);S.inv.carvao=2;S.sujo=60;g.abreLj('fun',2);ok('derrete joia em barra de ouro',bt('lj','e:0')&&(g.prontas(),S.inv.ouro===1)&&S.inv.joia===0&&S.sujo===39,S.sujo);g.fecha();
S.sujo=30;g.abreLj('con',0);const d0=S.sujo+S.din;ok('compra rum: gasta o sujo primeiro',bt('lj','c:rumc')&&S.inv.rumc===5&&S.sujo===0&&S.din<100,S.sujo+' '+S.din);S.inv.flor=3;g.abreLj('con',2);ok('faz pó-de-lua com três flores',bt('lj','e:2')&&(g.prontas(),S.inv.po===1)&&S.inv.flor===0);g.fecha();
S.sujo=500;S.din=0;g.ILP='agi';g.abre('ilha');ok('agiota devolve 60%',bt('ob','lv:t')&&S.din===300&&S.sujo===0,S.din);g.fecha();S.sujo=1000;S.din=0;g.ILP='tab';g.abre('ilha');for(let i=0;i<200;i++)bt('ob','dd:10');ok('dados: ninguém quebra a banca',Math.abs(S.sujo-1000)<520&&S.sujo%10===0,S.sujo);S.fome=20;ok('come com dinheiro sujo',bt('ob','tb:come')&&S.fome===100);g.fecha();
// assaltante
S.eu.x=g.IX+5;S.eu.z=g.IZ+4;g.ILT=0;let bn=0;for(let i=0;i<40&&!bn;i++){g.ILT=0;g.quadro(1/30);bn=g.BN.filter(n=>n.ilha).length}ok('aparece assaltante',bn>0,bn);let fb=0;for(let i=0;i<240;i++){g.quadro(1/30);S.vida=100;for(const n of g.BN)if(n.ilha&&!g.naAnd(n.x-g.IX,n.z-g.IZ,-.2))fb++}ok('ele também não sai da passarela',!fb,fb);
// voltar e revista
g.limpaBN();S.inv.joia=0;S.eu.x=g.IX;S.eu.z=g.IZ+25;q(14);ok('botão de voltar',t()==='Voltar para o porto',t());g.voltaI();await esp(900);q(6);ok('volta ao cais',!g.SL&&Math.hypot(S.eu.x-5.8,S.eu.z-252)<3,JSON.stringify(S.eu));S.proc=null;S.inv.rumc=5;S.inv.po=1;g.apreende(S.inv);ok('guarda leva o contrabando e multa',S.inv.rumc===0&&S.inv.po===0&&S.proc.m===100);
// vulto
S.h=22;for(let i=0;i<5;i++){S.dia++;q(2);S.eu.x=g.SOMB.x+1.6;S.eu.z=g.SOMB.z;q(16);if(t()==='Falar baixo')break}ok('vulto num beco de noite',t()==='Falar baixo',t()+' '+[g.SOMB.x,g.SOMB.z]);S.inv.rumc=20;S.din=300;g.abre('somb');ok('compra até 15 garrafas por dia',bt('ob','ix:rumc')&&S.inv.rumc===5&&S.din===300+23*15&&!bt('ob','ix:rumc'));ok('some com o cartaz',bt('ob','ip:0')&&!S.proc);g.fecha();
// flor
ok('flores espalhadas na mata',g.FLO.length>8,g.FLO.length);let cf=0;for(const f of g.FLO.slice(0,6)){vai(f.x+.7,f.z);S.h=22;q(14);if(t()==='Colher a flor-da-noite'){cf++}}ok('dá para colher de noite',cf>=5,cf);S.h=12;q(14);ok('de dia não',t()!=='Colher a flor-da-noite');
// cair na ilha
S.din=80;S.bco=500;S.inv.tabua=9;g.vaiI('barco');await esp(900);q(6);g.caiI();await esp(900);q(6);ok('quem cai perde tudo, menos o banco',!g.SL&&S.din===0&&S.sujo===0&&S.inv.tabua===0&&S.bco===500&&S.eu.z<430,JSON.stringify([S.din,S.inv.tabua,S.eu]));
// de navio
S.din=9000;g.acFr('compra:medio');Object.assign(S.nav,{x:0,z:424,r:0});S.eu.x=0;S.eu.z=424;S.bordo={x:0,z:g.C.lz,r:0,l:0};g.timaoOn();g.NAU.v=0;g.nauA().com=9;g.nauA().agua=9;S.trp={c:2,a:0,p:0};q(16);ok('botão no fim do mapa',t()==='Seguir para fora do mapa',t());g.atual&&g.atual.f();await esp(900);q(10);ok('chega de navio e gasta provisão',g.SL===g.ILA&&!S.bordo&&g.nauA().com===6,g.nauA().com);S.eu.x=g.IX;S.eu.z=g.IZ+25;q(14);ok('volta para o navio',t()==='Voltar para o navio',t());g.voltaI();await esp(900);q(10);ok('de volta ao timão',!g.SL&&S.bordo&&S.bordo.l&&S.nav.z<420);
g.salvar();ok('fica salvo',JSON.parse(localStorage.mare_v1).vis.ilha===1);
return R}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);R=await pg.evaluate(JS)
        for t,c,x in R:print('ok ' if c else 'RUIM',t,x if not c or len(x)<90 else '')
        print(sum(c for _,c,_ in R),'de',len(R),e);await b.close()
asyncio.run(main())
