# A bordo: equipamentos, segurar firme, proa, barril, kit, gancho, marujos, viagem e tromba d'água. Uso: python3 testes/bordo.py [pasta para fotos]
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]);window.__para=true;g.comeca();const esp=t=>new Promise(r=>setTimeout(r,t)),q=(n=3)=>{for(let i=0;i<n;i++)g.quadro(1/30)},t=()=>g.atual&&g.atual.t;S.gado.length=0;S.bic.length=0;S.cli={k:'sol',h:9999};S.chuva=0;S.h=10;q(30);const bt=k=>{const b=document.querySelector(`#pn [data-fr="${k}"]`);if(!b||b.disabled)return false;b.click();return true};
S.din=9000;g.acFr('compra:medio');const A=g.nauA();ok('navio no cais',A&&A.k==='medio');g.abre('est');g.acFr('ep:eqp');g.fecha();g.abre('est');ok('tela de equipar',!!document.querySelector('[data-fr="eq:proa"]'));ok('instala proa, reforço, gancho e fogão',bt('eq:proa')&&bt('eq:reforco')&&bt('eq:gancho')&&bt('eq:fogaob')&&g.nEq(A)===4,g.nEq(A));bt('eq:fogaob');ok('tirar libera o lugar',g.nEq(A)===3);for(let i=0;i<4;i++)bt('cs:kit');ok('no máximo três kits',A.kit===3);bt('cs:pol');bt('cs:pol');for(let i=0;i<6;i++){bt('cs:com');bt('cs:agua')}ok('comida e água',A.com===30&&A.agua===30);bt('ib:luneta');bt('ib:sino');ok('luneta e sino não ocupam lugar',S.luneta&&S.sino&&g.nEq(A)===3);g.fecha();
g.abreLj('tav',0);for(let i=0;i<3;i++)bt('trip:c');bt('trip:p');bt('trip:a');ok('contrata marujos na taverna',g.nTrp()===5&&S.trp.c===3,JSON.stringify(S.trp));for(let i=0;i<9;i++)bt('trip:a');ok('não passa da lotação',g.nTrp()===g.vagT(A),g.nTrp()+' de '+g.vagT(A));ok('canhões recarregam mais rápido',g.recT()<.75,g.recT());g.fecha();
const d0=S.din,c0=A.com;g.diaT();ok('pagam-se $6 e uma comida por marujo',d0-S.din===54&&c0-A.com===9,d0-S.din);
// no mar
Object.assign(S.nav,{x:0,z:350,r:0});S.eu.x=0;S.eu.z=350;S.bordo={x:0,z:g.C.lz,r:0,l:0};g.timaoOn();g.NAU.v=0;S.ini=S.dia;for(let i=0;i<40&&!g.MJF.length;i++){await esp(250);q(5)}q(20);ok('marujos no convés',g.MJF.length===4&&g.MJF.every(o=>o.g.visible&&o.g.position.y>.4),g.MJF.map(o=>o.g.position.y.toFixed(2)));ok('proa aparece',g.PRV.visible);
const F=k=>{g.criaI(k);const I=g.INI;Object.assign(I,{st:'caca',x:45,z:350,r:0,rc:0,c:100,v:0});return I};let I=null;for(let i=0;i<8&&!(I&&I.st);i++)I=F('caravela');g.criaI('caravela');Object.assign(g.INI,{st:'caca',x:40,z:350,r:0,rc:-1,c:100,v:0,vl:0});I=g.INI;let av=0,n=0;for(;n<90&&!av;n++){I.x=40;I.z=S.nav.z;I.r=0;I.rc=Math.min(I.rc,-.1);g.quadro(1/30);if(g.avT>0)av=1}ok('avisa antes de atirar',av&&document.body.classList.contains('segura'),n);g.bordada();ok('o botão segura firme',g.sgT>2&&g.escuN()<.3,g.escuN());const ti=g.TI.length;for(let i=0;i<30;i++){I.x=40;I.z=S.nav.z;I.r=0;g.quadro(1/30)}ok('ainda não atirou com 1 segundo de aviso',g.TI.length===ti);
const c1=A.c;g.acFr('nada:');A.c=50;g.fecha();g.abre('barco');ok('conserto rápido: +20 e os canhões esperam',bt('kit')&&A.c===70&&A.kit===2&&g.NAU.rc===8);g.fecha();
// proa
g.fimT();Object.assign(I,{x:0,z:S.nav.z+16,r:1.57,c:100,st:'caca',rc:9});S.nav.r=0;g.NAU.v=9;g.choca(g.CLE[I.k],16);ok('batida com a proa machuca só o outro',I.c<80&&A.eq.proa===86,I.c.toFixed(0)+' '+A.eq.proa);
// barril
Object.assign(I,{x:S.nav.x,z:S.nav.z-34,r:0,c:100,st:'caca',rc:9,vl:0,v:0});q(6);{const L=g.acoesBd([]);ok('botão do barril quando ele vem atrás',L[0]&&/pólvora/.test(L[0].t),L.map(a=>a.t));L[0]&&L[0].f()}ok('gasta um barril',A.pol===1&&g.BPV.length===1);I.x=g.BPV[0].x;I.z=g.BPV[0].z;I.rc=9;const ic=I.c;g.barrisP(.03);ok('explode no casco dele',I.c<ic-15&&!g.BPV.length,I.c);
I.st='';g.nauA().c=100;q(4);
// gancho
const b=g.BRL[0];S.fez.brl={};Object.assign(S.nav,{x:b.x+6,z:b.z,r:0});g.NAU.v=0;q(3);const so=Object.values(A.p).reduce((a,n)=>a+n,0);{const L=g.acoesBd([]);ok('botão de içar',L[0]&&L[0].t==='Içar o barril',L.map(a=>a.t));L[0]&&L[0].f()}for(let i=0;i<70;i++)g.quadro(1/30);ok('a carga sobe para o porão',Object.values(A.p).reduce((a,n)=>a+n,0)>so&&!b.m.visible);
// curva e pressa
ok('em linha reta embala até 28%',(g.prs=9,Math.abs(g.pressa()-1.28)<.01)&&(g.prs=0,g.pressa()===1));
// viagem
Object.assign(S.nav,{x:g.LGV.bau[1],z:g.LGV.bau[2],r:0});for(let i=0;i<60;i++)g.quadro(1/30);ok('conhece a ilha ao passar',g.temV('bau'));A.com=A.agua=60;S.din=500;g.abre('barco');ok('mostra a viagem para o porto',!!document.querySelector('[data-fr="via:porto"]'));const h0=S.h+S.dia*24,cv=g.custoV('porto');ok('viaja',bt('via:porto'));await esp(700);q(5);ok('chega perto do porto, cobra e gasta provisão',Math.hypot(S.nav.x-6,S.nav.z-284)<45&&S.din===500-cv.din&&A.com<=60-cv.n&&S.h+S.dia*24>h0+.5,JSON.stringify([S.nav,S.din,A.com]));ok('sem provisão não viaja',(A.com=0,g.fecha(),g.abre('barco'),!bt('via:bau')));g.fecha();
// tromba
S.cli={k:'temporal',h:99};S.chuva=9;Object.assign(S.nav,{x:0,z:350,r:0});let ap=0;for(let i=0;i<1500&&!ap;i++){g.quadro(1/30);S.cli.k='temporal';S.chuva=9;S.nav.x=0;S.nav.z=350;ap=g.TRV.visible}ok('tromba d’água no temporal',ap);S.cli={k:'sol',h:9999};S.chuva=0;q(5);ok('some com o tempo bom',!g.TRV.visible);
g.salvar();ok('fica salvo',JSON.parse(localStorage.mare_v1).trp.c===3);delete S.trp;delete A.eq;delete A.com;q(20);g.abre('barco');g.fecha();ok('jogo salvo antigo abre',g.nTrp()===0);
return R}"""
FOTO=r"""async i=>{const g=__g,S=g.S,A=g.nauA();window.__para=true;S.h=11;S.cli={k:i===3?'temporal':'sol',h:99};S.chuva=0;S.trp={c:3,a:2,p:2};A.eq={proa:100,reforco:1,gancho:1};Object.assign(S.nav,{x:0,z:350,r:0});g.NAU.v=3;g.gzM.fill(255);g.gzM[137*100+50]=9;g.CAM.yaw=[2.4,1.57,.3,0][i];
if(i===1){g.criaI('caravela');}for(let k=0;k<40;k++){if(i===1){Object.assign(g.INI,{st:'caca',x:34,z:S.nav.z,r:0,rc:-1,v:0});}g.quadro(1/30)}if(i===3){g.TRV.visible=true;g.TRV.position.set(6,-2,400)}if(i===2){g.INI.st='';g.nE&&0}g.andaGiz(.1);g.pinta(.03);return 1}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);R=await pg.evaluate(JS)
        for t,c,x in R:print('ok ' if c else 'RUIM',t,x if not c or len(x)<90 else '')
        print(sum(c for _,c,_ in R),'de',len(R),e)
        if len(sys.argv)>1:
            for i in range(4):
                await pg.evaluate(FOTO,i);await pg.wait_for_timeout(300);await pg.screenshot(path=f'{sys.argv[1]}/bd{i}.png')
        await b.close()
asyncio.run(main())
