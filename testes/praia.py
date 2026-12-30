# Nascer na praia, mapa como item e foz dos riachos. Uso: python3 testes/praia.py
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]),esp=t=>new Promise(r=>setTimeout(r,t)),vis=()=>getComputedStyle(document.querySelector('#bmapa')).display!=='none';window.__para=true;const q=(n=3)=>{for(let i=0;i<n;i++)g.quadro(1/30)};g.comeca();const p0=[S.eu.x,S.eu.z];q(8);
const L=g.praias(),na=()=>L.some(p=>Math.hypot(p[0]-S.eu.x,p[1]-S.eu.z)<.6);ok('praias no mapa inteiro',L.length>60&&Math.min(...L.map(p=>p[0]))<-150&&Math.max(...L.map(p=>p[0]))>150,L.length+' de '+Math.min(...L.map(p=>p[0]))+' a '+Math.max(...L.map(p=>p[0])));ok('todas em terra seca, perto da água',L.every(([x,z])=>{const h=g.alt(x,z);let ag=false;for(let d=0;d<16;d++)if(g.alt(x,z+d)<g.AG)ag=true;return h>g.AG+.4&&ag}),L.filter(([x,z])=>{for(let d=0;d<16;d++)if(g.alt(x,z+d)<g.AG)return false;return true}).slice(0,5).join('|'));
ok('jogo novo começa no cais',g.pierN().some(p=>Math.hypot(p[0]-p0[0],p[1]-p0[1])<.6),p0);S.cli={k:'sol',h:9999};S.chuva=0;
const V=new Set();for(let i=0;i<40;i++)V.add(Math.round(g.praiaAl()[0]/40));ok('o lugar é sorteado',V.size>=6,[...V]);
const a0=[S.eu.x,S.eu.z];S.din=100;S.vida=0;g.cai({});await esp(700);ok('morrer leva a outra praia',na()&&Math.hypot(a0[0]-S.eu.x,a0[1]-S.eu.z)>40,[S.eu.x,S.eu.z]);S.fome=S.sede=S.ene=0;g.quadro(1/30);ok('desmaiar também',na()&&S.fome>50);
let preso=0;for(const [x,z] of L){let livre=false;for(const a of[0,.8,-.8,1.6,-1.6]){const p={x,z};for(let i=0;i<30;i++){p.x+=Math.sin(Math.PI+a)*.12;p.z+=Math.cos(Math.PI+a)*.12;g.bate(p,.35);g.empurraS(p,.35)}if(Math.hypot(p.x-x,p.z-z)>2.5)livre=true}if(!livre)preso++}ok('ninguém nasce preso',!preso,preso);
q(12);ok('sem mapa, sem botão',!g.temMp()&&!vis());g.abre('arm');let b=document.querySelector('#pn [data-c=mapa]');S.din=100;b&&b.click();ok('compra o mapa no armazém por $25',g.temMp()&&S.din===75);b=document.querySelector('#pn [data-c=mapa]');ok('só dá para ter um',b.disabled);g.fecha();q(12);ok('com mapa, o botão aparece',vis());g.abre('alf');ok('o mapa está no alforje',/Mapa/.test(document.querySelector('#pn').textContent));g.fecha();
S.inv.mapa=0;q(12);ok('sem ele o botão some de novo',!vis());for(let i=0;i<60&&!g.temMp();i++){g.achaMp('bau');await esp(5)}await esp(1700);ok('dá para achar dentro de casa',S.inv.mapa===1,S.inv.mapa);delete S.inv.mapa;q(12);ok('jogo salvo antigo: sem mapa, sem erro',!vis());
for(const k of [0,1]){const r=g.RS.filter(r=>r.q===k),i=r.findIndex(o=>o.fz)-3,o=r[i];let md=0;let on='';for(let j=1;j<r.length;j++){const d=Math.abs(r[j].y-r[j-1].y);if(j>i-45&&j<=i)md=Math.max(md,d);if(d>.35)on+=' '+[r[j].x|0,r[j].z|0,d.toFixed(2)]}ok('riacho '+k+' chega no nível do rio, sem degrau',Math.abs(o.y-g.AG)<.25&&md<.25&&r.every((o,j)=>!j||o.y<=r[j-1].y+.02),o.y.toFixed(2)+' degrau '+md.toFixed(2)+on)}
S.igr=S.dia;S.proc={m:50,d:99};g.abre('alf');{const a=document.querySelector('#pn [data-aba="0"]');a.click();document.querySelector('#pn [data-t]').click()}const f0=Object.entries(S.inv).filter(([,n])=>!(n>0)).map(e=>e[0]);ok('material de teste completa tudo',!f0.length&&S.inv.gazua>=20&&S.pan&&S.varas.length===3&&S.fer.machado,f0);const W=[...S.arm.tem,...S.arm.moc,...S.arm.bau];ok('com todas as armas, sem repetir',W.length>=12&&new Set(W).size===W.length&&S.arm.moc.length<=3,W);ok('todas as ferramentas e dinheiro para qualquer barco',['martelo','machado','picareta','enxada','regador','lampiao','ferradura'].every(k=>S.fer[k])&&S.din>=30000,JSON.stringify(S.fer));const n1=S.inv.gazua;document.querySelector('#pn [data-t]').click();ok('tocar de novo não acumula sem fim',S.inv.gazua===n1&&!S.proc);g.fecha();
S.h=23;S.mont=false;for(let i=0;i<20;i++)g.quadro(1/30);{const [x,z]=g.locI(0,-5.7);S.eu.x=x;S.eu.z=z}q(12);ok('de madrugada, com o material, dá para arrombar o cofre',g.atual&&g.atual.t==='Arrombar o cofre',g.atual&&g.atual.t);
return R}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);R=await pg.evaluate(JS)
        for t,c,x in R:print('ok ' if c else 'RUIM',t,x if not c or len(x)<90 else '')
        print(sum(c for _,c,_ in R),'de',len(R),e);await b.close()
asyncio.run(main())
