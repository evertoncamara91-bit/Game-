# física: sólidos, flutuação, peso, alagamento, remo, resistência, danos que aparecem, mastro que cai e as sete embarcações
import asyncio,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import pt
from playwright.async_api import async_playwright
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(n,c,x='')=>R.push([c?'ok ':'RUIM',n,c?'':JSON.stringify(x)]),q=(n,d=1/30)=>{for(let i=0;i<n;i++)g.quadro(d)},m2=x=>+x.toFixed(2);window.__para=true;
g.comeca();S.per=S.per||{};S.din=99999;S.chuva=0;S.h=10;g.S.fr.l.length=0;S.fr.at=-1;S.bordo=null;for(const k in g.CLS)S.fr.l.push(g.novaNau(k,g.CLS[k].CANH.length));
const bem=()=>{S.vida=S.fome=S.sede=S.ene=95},usa=(k,x=-20,z=332,r=.6,l=1)=>{bem();const i=S.fr.l.findIndex(n=>n.k===k),a=S.fr.l[i];Object.assign(a,{c:100,v:100,a:0,p:{},fu:[],fv:[],st:'mar'});a.m=a.m.map(()=>100);S.bordo=null;q(1);g.noCais(i);Object.assign(S.nav,{x,z,r});S.bordo={x:0,z:g.CLS[k].lz,r:0,l};g.J.y=0;q(30);return a};
g.zeraI();
// pedras: anda em linha reta contra cada pedra grande e vê se acaba dentro
{let dentro=0,n=0;for(const L of g.SOL.values())for(const p of L){if(n>=400)break;n++;const o={x:p.x+p.R+1,z:p.z};for(let i=0;i<60;i++){o.x-=.12;g.bate(o,.35)}const f=p.p.every((a,i)=>{const b=p.p[(i+1)%p.p.length];return (b[0]-a[0])*(o.z-a[1])-(b[1]-a[1])*(o.x-a[0])>0});if(f)dentro++}ok('ninguém entra em pedra nem parede ('+n+')',dentro===0,dentro)}
for(const k in g.CLS){const c=g.CLS[k],a=usa(k,80,345,Math.PI/2),N=S.nav,F=()=>g.NAU.F;let mq=0,mp=0,ag=0;g.CAM.tq=0;
 g.J.y=1;for(let i=0;i<400;i++){g.CAM.yaw=(i>200?.1:Math.PI/2);g.rumo(g.CAM.yaw);q(1);mq=Math.max(mq,Math.abs(F().q));mp=Math.max(mp,Math.abs(F().p))}g.J.y=0;
 ok(k+': navega, balança e não vira',g.NAU.v>1.5&&mq>.008&&mq<.42&&mp<.3,[g.NAU.v,mq,mp]);ok(k+': vazio não faz água sozinho',a.a<4,a.a);ok(k+': fica dentro do mar',Math.abs(g.nv.position.y+1.15)<2.2,g.nv.position.y);
 const e0=F().E;a.p={madeira:c.porao*10};q(60);ok(k+': carregado afunda mais',F().E>e0+c.pe*.8,[e0,F().E]);
 // parar: a água segura
 g.solta();const v0=g.NAU.v,p0=[N.x,N.z];let t=0;while(g.NAU.v>.25&&t<900){q(1);t++}ok(k+': para sozinho',t<900,[v0,t/30]);R.push(['   ',k+' parou em '+(t/30).toFixed(1)+' s e '+Math.hypot(N.x-p0[0],N.z-p0[1]).toFixed(0)+' m; balanço até '+(mq*57.3).toFixed(0)+' graus','']);
 a.p={};a.c=40;q(200);ok(k+': casco furado mostra furo e faz água',a.fu.some(f=>!f[4])&&a.a>.3&&c.FU.some(m=>m.visible),[a.fu,a.a]);
 const ab=a.fu.filter(f=>!f[4]).length;a.c=100;q(3);ok(k+': consertou, vira remendo',ab>0&&a.fu.every(f=>f[4]),a.fu);
 a.a=80;q(90);ok(k+': alagado fica baixo na água',F().E>c.fb*.6,[F().E,c.fb]);a.a=0;
 if(c.mast){const w=g.nvM(c.oz*.02,c.mz[0]);g.furaVela(c,a.fv,w[0],c.H+4,w[1],.4);a.v=80;q(2);const U=c.VELA.concat(c.buja||[]).reduce((s,m)=>s+m.material.userData.pano.value.filter(u=>u.z>0).length,0);ok(k+': vela furada',U>0,U);
  a.m[0]=20;q(3);ok(k+': mastro lascado',c.MT[0].LA.every(m=>m.visible));a.m[0]=0;q(20);const inc=Math.abs(c.MT[0].rotation.z);q(140);ok(k+': mastro tomba e some no mar',inc>.05&&!c.MT[0].visible,[inc,c.MT[0].visible]);a.m=a.m.map(()=>100);q(3);ok(k+': revisado, o mastro volta',c.MT[0].visible&&Math.abs(c.MT[0].rotation.z)<.02)}
 if(c.oz>5){S.bordo.l=0;Object.assign(S.bordo,{x:1,z:c.lz+.6});const ir=(x,z)=>{let n=0;while(Math.hypot(S.bordo.x-x,S.bordo.z-z)>.5&&n++<600){g.CAM.yaw=Math.atan2(x-S.bordo.x,z-S.bordo.z)+N.r;g.J.y=.8;q(1)}g.J.y=0;return n<600},C=g.CSC[k],sx=C.sx??2.1,zq=C.zq??-5.5,ru=C.run??2.2,zf=C.zf??6.6;const r=[ir(sx,zq-.5),ir(sx,zq+ru+.6),ir(.95,zq+ru+1.6),ir(.95,zf-2.4),ir(0,zf-1.6),ir(0,zf+.75)];ok(k+': dá para andar da popa à proa',r.every(x=>x),[r,S.bordo])}
 usa(k);if(c.CANH.length){const b=a.bp;a.mu='p';g.NAU.rc=0;g.CAM.yaw=N.r+Math.PI/2*-1*(k==='barco'?1:1);const n0=g.TI.length;g.dispara(c.CANH[0]);ok(k+': canhão atira',a.bp===b-1&&g.TI.length===n0+1,[b,a.bp])}
 // no cais: cabe e dá para descer
 S.bordo=null;g.noCais(S.fr.at);S.bordo={x:0,z:c.lz,r:0,l:1};q(40);ok(k+': cabe no cais',!g.preN(N.x,N.z,N.r)&&!!g.saida(),[N.x,N.z,g.preN(N.x,N.z,N.r),g.saida()])}
// remo: tranco por remada e redemoinho; para virar, um remo puxa mais
{usa('bote');g.CAM.yaw=S.nav.r;g.J.y=1;q(120);let a=9,b=0;for(let i=0;i<90;i++){q(1);a=Math.min(a,g.NAU.v);b=Math.max(b,g.NAU.v)}ok('remada dá tranco',b-a>.25&&a>1.5,[a,b]);ok('redemoinho na água',g.POC.filter(p=>p.m.visible).length>=2,g.POC.length);const r0=S.nav.r;g.CAM.yaw=r0+1.2;g.J.x=-.93;g.J.y=.36;q(20);const f=g.CLS.bote.remos.map(m=>m.f);ok('para virar, o remo de fora puxa mais',Math.abs(f[0]-f[1])>.5,f);q(100);ok('o bote virou',Math.abs(S.nav.r-r0)>.5,S.nav.r-r0);g.solta()}
// navio não atravessa pedra
{let ruim=0,n=0;for(const p of g.ROP){if(g.alt(p.x+p.R+9,p.z)>-3.5||Math.abs(p.x)>165||p.z>415)continue;n++;usa('medio',p.x+p.R+22,p.z,-Math.PI/2);if(g.preN(S.nav.x,S.nav.z,S.nav.r))continue;g.NAU.v=9;for(let i=0;i<150;i++){g.CAM.yaw=-Math.PI/2;g.rumo(g.CAM.yaw);q(1)}g.solta();const [a,b]=g.nvL(p.x,p.z);if(Math.abs(b)<9&&Math.abs(a)<g.bdN(g.C,b)[1]*.6)ruim++}ok('casco não atravessa pedra ('+n+')',ruim===0,ruim)}
// inimigos de cada classe
for(const k of ['barco','caravela','medio','combate']){usa(k==='barco'?'barco':k,-40,350,1.2);let o=0;for(let i=0;i<60&&!o;i++)o=g.criaI(k);q(60);const I=g.INI,c=g.CLE[k];ok('inimigo '+k+': aparece, flutua e mostra dano',o&&I.F.ok&&(()=>{I.c=35;I.m[0]=0;q(120);return I.fu.length>0&&!c.MT[0].visible})(),[o,I.st,I.fu]);g.zeraI()}
return R}"""
async def main():
    async with async_playwright() as p:
        b,pg,errs=await pt.abre(p);pg.set_default_timeout(280000);r=await pg.evaluate(JS)
        for l in r: print(*l)
        t=[l for l in r if l[0].strip()];print(sum(l[0]=='ok ' for l in t),'de',len(t),errs);await b.close()
asyncio.run(main())
