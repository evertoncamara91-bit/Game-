# Jóquei: pista, baias e corrida. Um robô monta e corre de verdade. Uso: python3 testes/joquei.py
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]),esp=t=>new Promise(r=>setTimeout(r,t));window.__para=true;g.comeca();const q=(n=3)=>{for(let i=0;i<n;i++)g.quadro(1/30)},t=()=>g.atual&&g.atual.t;S.gado.length=0;S.bic.length=0;S.cli={k:'sol',h:9999};S.chuva=0;S.h=10;q(30);
const {JQ,JL,JC}=g;let e1=0;for(let s=0;s<JL;s+=1.7)for(const r of [7,10,13]){const [x,z]=g.posJ(s,r);let d=Math.abs(g.sJ(x,z)-s);d=Math.min(d,JL-d);e1=Math.max(e1,d,Math.abs(g.jqD(x,z)-r))}ok('as contas da pista batem na volta toda',e1<.01,e1);
let mn=9,mx=-9;for(let s=0;s<JL;s+=1)for(const r of [6.5,10,13.5]){const [x,z]=g.posJ(s,r),h=g.alt(x,z);mn=Math.min(mn,h);mx=Math.max(mx,h)}ok('pista plana',mx-mn<.05,mn+' '+mx);
let pr=0;for(let s=0;s<JL;s+=.7)for(const r of g.RAIAS){const [x,z]=g.posJ(s,r),p={x,z};g.bate(p,.75);g.empurraS(p,.75);if(Math.hypot(p.x-x,p.z-z)>.3)pr++}ok('as quatro raias estão livres',pr===0,pr);
const p={x:-4,z:141};for(let i=0;i<80;i++){p.x-=.15;g.bate(p,.75);g.empurraS(p,.75)}ok('a cavalo, entra pelo pórtico',p.x<-14,p.x);
const c1={...g.posJ(30,13.4)},f={x:c1[0],z:c1[1]};for(let i=0;i<40;i++){f.x-=.1;g.bate(f,.75);g.empurraS(f,.75)}ok('a cerca segura o cavalo',f.x>-77.5,f.x);
ok('nenhuma árvore na pista',!g.ARV.some(a=>g.jqD(a.x,a.z)<17));q(3);S.mont=false;S.eu.x=-23;S.eu.z=126;q(6);ok('os três cavalos descansam nas baias',g.RIV.every(o=>o.g.visible&&!o.c.g.visible&&Math.abs(o.g.position.z-JQ.z)>15));
S.mont=true;const poe=(x,z)=>{S.cav.x=S.eu.x=x;S.cav.z=S.eu.z=z;q(9)};S.vig=20;poe(-20,125.4);ok('cavalo descansa na baia',t()==='Descansar o cavalo na baia',t());g.atual&&g.atual.f();ok('e fica inteiro',S.vig===100);S.din=100;poe(-36,125.6);ok('perto do Seu Galdino dá para correr',t()==='Correr no jóquei por $10',t());
const K=g.K,corre=async(raia,forca)=>{S.vig=100;S.h=10;poe(-40,131);g.inscreve();await esp(700);const ini=JC.e,din=S.din;let n=0,mxr=0,sai=0;while(n++<3000&&(JC.e==='conta'||JC.e==='corre'||JC.e==='fim')){if(JC.e==='corre'){const s=g.sJ(S.cav.x,S.cav.z),[x,z]=g.posJ(s+5.5,raia);g.CAM.yaw=Math.atan2(x-S.cav.x,z-S.cav.z);K.KeyW=1;K.ShiftLeft=n%10<forca*10?1:0}else K.KeyW=K.ShiftLeft=0;g.quadro(1/30);mxr=Math.max(mxr,g.jqD(S.cav.x,S.cav.z))}K.KeyW=K.ShiftLeft=0;return{ini,pos:JC.pos,t:JC.t,g:S.din-din,ord:[...JC.ord],n,vig:S.vig,dif:Math.max(...g.RIV.map(o=>o.s))-JC.tot}};
const d0=S.din;let r=await corre(7.6,1);ok('largada no partidor',r.ini==='conta');ok('a corrida termina com os quatro',r.ord.length===4&&new Set(r.ord).size===4,JSON.stringify(r));ok('cobrou $10',S.din===d0-10+r.g,S.din);
const L=[r];for(let i=0;i<9;i++){S.dia++;S.din=100;L.push(await corre(7.6,1))}const L2=[];for(let i=0;i<4;i++){S.dia++;S.din=100;L2.push(await corre(10,.72))}
ok('correndo bem ganha-se parte das vezes',L.filter(a=>a.pos===1).length>=3,L.map(a=>a.pos+'/'+a.t.toFixed(1)).join(' '));ok('mas não é garantido',L.some(a=>a.pos>1));ok('correndo mal não ganha',L2.every(a=>a.pos>1),L2.map(a=>a.pos+'/'+a.t.toFixed(1)).join(' '));ok('prêmio conforme a chegada',L.every(a=>a.g===[35,15,0,0][a.pos-1]),L.map(a=>a.g));ok('recorde guardado só com vitória',!!S.jrec===[...L,...L2].some(a=>a.pos===1),S.jrec);
ok('na chegada o placar some e os cavalos voltam',JC.e===''&&(q(3),g.RIV.every(o=>!o.c.g.visible)));S.dia++;S.jq={d:S.dia,n:3};const d1=S.din;g.inscreve();ok('no máximo três corridas por dia',S.din===d1&&JC.e==='');
S.dia++;S.din=100;poe(-40,131);g.inscreve();await esp(700);S.mont=false;q(3);ok('descer do cavalo encerra',JC.e==='');S.mont=true;S.h=22;poe(-36,125.6);ok('de noite não abre',t()==='O jóquei abre às 6h',t());
return R}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);R=await pg.evaluate(JS)
        for t,c,x in R:print('ok ' if c else 'RUIM',t,x if not c or len(x)<130 else '')
        print(sum(c for _,c,_ in R),'de',len(R),e);await b.close()
asyncio.run(main())
