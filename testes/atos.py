# Gente nova e movimentos: corpo, passo sem tranco, pulo, esquiva, escada, mastro, corda, soco, faca, náufrago, mesa, loja. Uso: python3 testes/atos.py
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]);window.__para=true;g.comeca();S.h=10;S.cli={k:'sol',h:9999};S.chuva=0;S.gado.length=0;S.bic.length=0;S.cav.x=-190;S.cav.z=-190;
const q=(n=3,f)=>{for(let i=0;i<n;i++){S.fome=S.sede=S.ene=90;g.quadro(1/30);g.corpoTeste();f&&f(i)}},vai=(x,z,r=0)=>{S.mont=false;S.eu.x=x;S.eu.z=z;S.eu.r=r;g.J.x=g.J.y=0;q(6)},t=()=>g.atual&&g.atual.t,a=()=>g.EU.av,puxa=(L,re)=>L.find(a=>re.test(a.t));
const M=Object.values(g.MOVI).filter(m=>m.id!=='mergulho-cab');ok('todos os movimentos chegaram',M.length===83&&g.movOk,M.length);ok('nenhum número quebrado',M.every(c=>c.v.every(Number.isFinite)));
ok('todo mundo com o corpo novo',[...g.AVS].every(o=>o.av&&o.av.M.tri>900&&o.av.M.tri<7000)&&!g.EU.ms.some(m=>m.parent===g.EU.pE),[...g.AVS].map(o=>o.av.M.tri).join().slice(0,60));
// andar: o quadril não dá tranco
vai(-20,150);g.J.y=.42;q(30);let mx=0,y0=null;q(60,()=>{const y=a().P[1];if(y0!=null)mx=Math.max(mx,Math.abs(y-y0));y0=y});ok('andar sem tranco para cima',mx<.022&&a().src==='walk',mx.toFixed(3)+' '+a().src);
let fu=9;q(40,()=>{for(let i=1;i<a().Y.length;i+=3)fu=Math.min(fu,a().Y[i])});ok('o pé não afunda no chão',fu>-.05,fu.toFixed(3));
g.J.y=1;q(30);ok('correr usa a corrida nova',a().src==='run',a().src);g.J.y=0;q(20);ok('parado respira',/idle/.test(a().src),a().src);S.vida=20;g.J.y=.4;q(12);ok('machucado manca',a().src==='walk-injured',a().src);S.vida=100;g.J.y=0;
{const p=g.EU.per,an=()=>{g.J.y=.42;q(20);const r=a().src;g.J.y=0;q(6);return r};g.veste(g.EU,{...p,sx:0});const h=an();g.veste(g.EU,{...p,sx:1,cab:6,bb:0});const f=an();g.veste(g.EU,p);ok('ginga só na mulher',h==='walk'&&f==='walk-female',h+' '+f)}
// pular
vai(-20,150);const yc=g.EU.g.position.y;g.botaoP();let al=0;q(30,()=>al=Math.max(al,g.EU.g.position.y-yc));ok('pula',al>.7&&al<1.1,al.toFixed(2));ok('e volta ao chão',!g.PU&&Math.abs(g.EU.g.position.y-yc)<.1);
// luta
S.arm.tem=['espada','faca','revolver'];S.arm.sel='espada';S.arm.d={};g.sacar();q(12);S.vida=100;g.J.y=1;const x0=S.eu.x,z0=S.eu.z;g.botaoP();ok('armado e andando, rola',g.PU&&g.PU.id==='roll',g.PU&&g.PU.id);q(5);g.levaTiro(20,{x:0,z:0});ok('rolando não leva o tiro',S.vida===100,S.vida);q(26);ok('andou rolando',Math.hypot(S.eu.x-x0,S.eu.z-z0)>1.8);g.J.y=0;q(20);S.vida=100;g.botaoP();ok('armado e parado, defende',g.PU&&g.PU.k==='defende');q(3);g.levaTiro(20,{x:0,z:0});ok('defendendo leva só um arranhão',S.vida>=95&&S.vida<100,S.vida);q(40);S.vida=100;g.levaTiro(20,{x:0,z:0});ok('sem defesa leva inteiro',Math.abs(S.vida-80)<2,S.vida);S.vida=100;g.sacar();q(6);
g.CAM.yaw=0;const n=g.mkBandido(S.eu.x+1.1,S.eu.z,{ilha:1});q(4);ok('oferece o soco',t()==='Dar um soco',t());g.soco();q(3);ok('o corpo dá o soco',/punch/.test(a().src),a().src);await new Promise(r=>setTimeout(r,900));ok('o soco machuca',n.vida<100,n.vida);n.vida=100;n.x=S.eu.x+Math.sin(g.CAM.yaw)*8;n.z=S.eu.z+Math.cos(g.CAM.yaw)*8;S.arm.sel='faca';g.sacar();q(12);g.CAM.yaw=Math.atan2(n.x-S.eu.x,n.z-S.eu.z);q(2);g.MI.cd=0;g.golpe();ok('faca de longe é arremessada',!!g.FAV);q(34);ok('a faca acerta',n.vida<100,n.vida);g.sacar();n.morto=99;q(4);
// escada da torre
const e=g.ESC[0];g.BN.length=0;S.band=S.dia+9;vai(e.x,e.z,e.r);{const b=puxa(g.acoesPU([]),/escada/);ok('oferece subir a escada',!!b);b.f()}let sub=[];q(20,()=>sub.push(g.EU.g.position.y));ok('sobe degrau por degrau',g.PU.k==='escada'&&sub.at(-1)>sub[0]+.5,sub.at(-1)-sub[0]);q(110);ok('chega no alto',g.PU&&g.PU.k==='alto'&&Math.abs(g.EU.g.position.y-e.y1)<.05);g.J.y=1;q(50);g.J.y=0;ok('não cai da torre andando',Math.hypot(S.eu.x-e.cx,S.eu.z-e.cz)<1.3&&Math.abs(g.EU.g.position.y-e.y1)<.05);q(4);g.atual.f();q(120);ok('desce',!g.PU&&Math.hypot(S.eu.x-e.x,S.eu.z-e.z)<.6);
// cordas
for(const [i,c] of g.CORDAS.entries()){vai(c.x-Math.sin(c.r)*.9,c.z-Math.cos(c.r)*.9,c.r);g.PU=null;g.pegaCorda(c);q(30);ok('segura a corda '+i,g.PU.k==='corda');q(150);ok('solta e cai na água '+i,!g.PU&&document.body.classList.contains('nada'),[S.eu.x|0,S.eu.z|0])}
ok('na água o corpo fica dentro dela',g.EU.g.position.y<-.9,g.EU.g.position.y.toFixed(2));q(40);ok('a água se mexe em volta',g.ANL.some(m=>m.visible));
// navio: mastro, pulo, corda, náufrago
S.nav.x=-20;S.nav.z=345;S.nav.r=0;const C=g.C;S.bordo={x:0,z:C.gav.z-.6,r:0,l:0};q(5);{const b=puxa(g.acoesPU([]),/mastro/);ok('oferece subir no mastro',!!b);b&&b.f()}q(260);ok('chega na gávea',g.PU&&g.PU.k==='alto'&&g.PU.m&&g.EU.g.position.y>8,g.EU.g.position.y.toFixed(1));g.botaoP();q(130);ok('pula da gávea no mar, fora do casco',!S.bordo&&!g.PU&&document.body.classList.contains('nada')&&Math.hypot(S.eu.x-S.nav.x,S.eu.z-S.nav.z)>2.5);
S.bordo={x:C.crd[0].lx-.3,z:C.crd[0].lz,r:0,l:0};q(4);{const b=puxa(g.acoesPU([]),/corda/);ok('corda no navio',!!b);b&&b.f()}q(230);ok('a corda leva para o mar',!S.bordo&&!g.PU,JSON.stringify([!!S.bordo,g.PU&&g.PU.k,g.PU&&g.PU.t]));
S.bordo={x:0,z:0,r:0,l:0};S.fez.nfg=null;for(let i=0;i<300&&!(g.NFG&&g.NFG.on);i++)g.nfgT(.2);ok('aparece um náufrago',g.NFG&&g.NFG.on);g.NFG.x=S.nav.x+9;g.NFG.z=S.nav.z;q(5);const d0=S.din;{const b=puxa(g.acoesV_([]),/náufrago/);ok('dá para puxar com a corda',!!b);b&&b.f()}ok('salvar rende',S.din>d0&&S.fez.nfg===S.dia);S.bordo=null;document.body.classList.remove('bordo','leme');
// casa: coisas na mesa
S.h=12;const s=g.CASC[0];vai(s.x,s.z);g.entraS(s);q(3);{const m=s.mv.find(m=>m[0]==='mesaj'),[x,z]=g.locS(s,m[1]-Math.sign(m[1])*1.05,m[2]);S.eu.x=x;S.eu.z=z}q(5);ok('coisas na mesa',s.me&&s.me.g.visible&&t()==='Pegar o que está na mesa',t());{const i0=JSON.stringify(S.inv)+S.din;g.atual.f();q(2);await new Promise(r=>setTimeout(r,1700));ok('vai para o alforje e some da mesa',JSON.stringify(S.inv)+S.din!==i0&&!s.me.g.visible)}g.saiS();q(3);
// cepo, regador, lampião
S.fer.machado=1;S.fd={machado:500};S.fm={machado:500};S.inv.madeira=2;S.inv.galho=0;vai(g.CEPO[1][0]+1.2,g.CEPO[1][1]);{const b=puxa(g.acoesV_([]),/Rachar/);ok('cepo de rachar',!!b);b.f();ok('madeira vira lenha',S.inv.galho===5&&S.inv.madeira===1)}
ok('regador e lampião na loja',g.LJ.merc.v.includes('regador')&&g.LJ.ferr.v.includes('lampiao'));S.din=500;g.compraJ('merc','lampiao');ok('comprou o lampião',S.fer.lampiao===1);S.h=21;vai(-20,150);q(60);ok('de noite acende na mão',g.lampOn()&&g.mao.lamp.visible);S.h=10;q(60);ok('de dia guarda',!g.mao.lamp.visible);
S.h=20.5;vai(g.MUS.x+3,g.MUS.z);q(5);ok('roda de música de noite',g.MUS.on&&g.MUS.g.length===5);S.h=10;q(5);ok('de dia não',!g.MUS.on);
return R}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);await pg.wait_for_function("__g.movOk",timeout=60000);R=await pg.evaluate(JS)
        for t,c,x in R:print('ok ' if c else 'RUIM',t,x[:90])
        print(sum(c for _,c,_ in R),'de',len(R),e);await b.close()
asyncio.run(main())
