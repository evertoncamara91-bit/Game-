# Ofício: rendimento das árvores e pedras, ferramenta tosca, desgaste e conserto. Uso: python3 testes/oficio.py [foto]
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]);window.__para=true;g.comeca();const q=(n=3)=>{for(let i=0;i<n;i++)g.quadro(1/30)},esp=t=>new Promise(r=>setTimeout(r,t)),t=()=>g.atual&&g.atual.t;
S.gado.length=0;S.bic.length=0;q();const vai=(x,z)=>{S.mont=false;S.cav.x=-190;S.cav.z=-190;S.eu.x=x;S.eu.z=z;S.ene=100;q(4)};
const c={};g.ARV.forEach(a=>c[a.c||'t'+a.t]=(c[a.c||'t'+a.t]||0)+1);ok('há fina, média, grossa e gigante',c.f>20&&c.m>20&&c.g>10&&c.x>=2,JSON.stringify(c));
const limpo=a=>!S.cort[a.i]&&a.z<150&&g.ARV.every(b=>b===a||Math.hypot(a.x-b.x,a.z-b.z)>5)&&g.colB.a.concat(g.colB.p).every(b=>Math.hypot(a.x-b.x,a.z-b.z)>4),acha=k=>g.ARV.find(a=>(a.c||a.t)===k&&limpo(a)),ao=a=>vai(a.x+(a.R||.45)+.75,a.z);
S.fer={};S.fd={};S.tos={};ao(g.ARV[0]);
const chega=k=>{for(const a of g.ARV)if((a.c||a.t)===k&&limpo(a))for(let j=0;j<6;j++){const d=(a.R||.45)+.9;vai(a.x+Math.cos(j)*d,a.z+Math.sin(j)*d);if(/achado|^Cortar/.test(t()||''))return a}return null};
let a=chega('m');ok('sem ferramenta não corta',t()==='Sem machado',t());
Object.assign(S.inv,{galho:4,fibra:2,pedra:3,madeira:0});g.abre('alf');const bt=s=>{const b=document.querySelector('#pn '+s);if(!b||b.disabled)return false;b.click();return true};bt('[data-aba="1"]');if(document.querySelector('[data-cat=fer]').getAttribute('aria-expanded')!=='true')bt('[data-cat=fer]');
ok('faz machado tosco',bt('[data-vp=f_mtosco]')&&S.tos.machado===80&&S.inv.pedra===2);ok('faz picareta tosca',bt('[data-vp=f_ptosco]')&&S.tos.picareta===80&&S.inv.pedra===0&&S.inv.galho===0);g.fecha();
const corta=async k=>{const a=chega(k);if(!a)return null;for(const i of['madeira','galho','fibra'])S.inv[i]=0;const tx=t(),s=g.atual&&g.atual.s;if(!/^Cortar/.test(tx||''))return[tx];g.atual.f();await esp(1700);return[tx,s,S.inv.madeira,S.inv.galho,S.inv.fibra,S.cort[a.i]]};
let m=await corta('m');ok('média: 4 madeira, 2 graveto, 2 fibra',m&&m.slice(2,5).join()==='4,2,2',m);ok('gastou 8 golpes',S.tos.machado===72,S.tos.machado);
let f=await corta('f');ok('fina rende menos',f&&f.slice(2,5).join()==='2,2,1',f);let r=await corta('g');ok('grossa rende o dobro e demora mais',r&&r.slice(2,5).join()==='8,4,4'&&r[1]>m[1]*1.5&&r[5]===8,r);
let x=await corta('x');ok('gigante não cai com o tosco',x&&/machado de ferro/.test(x[0]),x);
S.tos.machado=3;await corta('m');ok('o tosco quebra',S.tos.machado===0&&!g.qualF('machado'));
S.fer.machado=1;S.fer.picareta=1;delete S.fd.machado;let m2=await corta('m');ok('ferro corta na metade do tempo',Math.abs(m2[1]-m[1]/2)<.05,m2[1]+' '+m[1]);ok('jogo salvo antigo ganha ferramenta inteira',S.fd.machado===496,S.fd.machado);
x=await corta('x');ok('gigante cai com ferro e rende 14',x&&x[2]===14&&x[5]===15,x);
S.fd.machado=2;await corta('m');ok('de ferro perde o fio, não some',S.fd.machado===0&&S.fer.machado===1);
Object.assign(S.inv,{minerio:1,carvao:1});g.abre('forja');ok('conserta na forja',bt('[data-vp=r_machado]')&&S.fd.machado===450&&S.inv.minerio===0,S.fd.machado);g.fecha();
const P=g.PED;ok('mina tem 17 pontos',P.length===17,P.length);ok('nenhum ponto da mina dentro de outro',P.every(p=>P.every(o=>o===p||Math.hypot(o.x-p.x,o.z-p.z)>3)),P.flatMap(p=>P.filter(o=>o.i>p.i&&Math.hypot(o.x-p.x,o.z-p.z)<=3).map(o=>[p.i,o.i])).join('/'));
let faltam=[];for(const p of P){let deu=false;for(let k=0;k<12&&!deu;k++){vai(p.x+Math.cos(k/2)*2.5,p.z+Math.sin(k/2)*2.5);if(g.atual&&g.atual.t===g.rendP(p).n&&Math.hypot(S.eu.x-p.x,S.eu.z-p.z)<3.1)deu=true}if(!deu)faltam.push(p.i)}ok('dá para chegar em todos',!faltam.length,faltam);
const rico=P.find(p=>p.k==='minerio'&&p.q);S.inv.minerio=S.inv.pedra=0;for(let k=0;k<12;k++){vai(rico.x+Math.cos(k/2)*2.6,rico.z+Math.sin(k/2)*2.6);if(t()==='Minerar ferro rico')break}if(g.atual){g.atual.f();await esp(900)}ok('ferro rico: 6 minério e 2 pedra',S.inv.minerio===6&&S.inv.pedra===2,S.inv.minerio+' '+S.inv.pedra);
const so=o=>g.ARV.every(b=>Math.hypot(o.x-b.x,o.z-b.z)>4.5)&&g.colB.a.concat(g.colB.p).every(b=>b===o||Math.hypot(o.x-b.x,o.z-b.z)>4.5)&&Math.hypot(o.x,o.z)>30;
const pega=async(L,txt)=>{for(const o of L.filter(so))for(let k=0;k<8;k++){vai(o.x+Math.cos(k*.8)*(o.s+.8),o.z+Math.sin(k*.8)*(o.s+.8));if(t()===txt){S.inv.pedra=S.inv.galho=S.inv.fibra=0;g.atual.f();await esp(900);return o}}return null};
let o=await pega(g.colB.a,'Juntar gravetos');ok('arbusto dá 3 gravetos e 1 fibra',o&&S.inv.galho===3&&S.inv.fibra===1,t());ok('arbusto descansa um dia',o&&S.col['a'+o.i]===1);
o=await pega(g.colB.p.filter(p=>p.s<.6),'Pegar pedra');ok('pedra solta se pega com a mão',o&&S.inv.pedra===1,g.colB.p.length);
o=await pega(g.colB.p.filter(p=>p.s>=.6&&p.s<=.95),'Quebrar pedra');ok('pedra média dá 3',o&&S.inv.pedra===3);if(o){const e={x:o.x,z:o.z+.2};g.empurraS(e,.3);ok('pedra quebrada não barra mais',Math.hypot(e.x-o.x,e.z-o.z-.2)<.01);g.diaC();g.diaC();const e2={x:o.x,z:o.z+.2};g.empurraS(e2,.3);ok('pedra volta depois e barra de novo',!S.col['p'+o.i]&&Math.hypot(e2.x-o.x,e2.z-o.z-.2)>.05,JSON.stringify(S.col))}
return R}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);R=await pg.evaluate(JS)
        for t,c,x in R:print('ok ' if c else 'RUIM',t,x if not c or len(x)<90 else '')
        print(sum(c for _,c,_ in R),'de',len(R),e);await b.close()
asyncio.run(main())
