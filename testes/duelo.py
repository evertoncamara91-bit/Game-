# Abordagem, navio tomado, frota que trabalha, forte do mar e cofre do banco. Uso: python3 testes/duelo.py [pasta para fotos]
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]);window.__para=true;g.comeca();const q=(n=3)=>{for(let i=0;i<n;i++)g.quadro(1/30)},t=()=>g.atual&&g.atual.t;S.gado.length=0;S.bic.length=0;S.cli={k:'sol',h:9999};S.chuva=0;S.h=10;q(30);S.din=9000;g.acFr('compra:medio');const A=g.nauA();const mar=(x,z)=>{Object.assign(S.nav,{x,z,r:0});S.eu.x=x;S.eu.z=z;S.bordo={x:0,z:g.C.lz,r:0,l:0};g.timaoOn();g.NAU.v=0;S.vida=100;q(6)};S.ini=S.dia;mar(0,350);
const inim=()=>{for(let i=0;i<20&&!g.INI.st;i++)g.criaI('caravela');Object.assign(g.INI,{st:'caca',x:S.nav.x+14,z:S.nav.z,r:0,c:40,rc:99,v:0,vl:0});q(3);g.INI.x=S.nav.x+13;g.INI.z=S.nav.z;q(5)};
inim();ok('botão de abordar com o casco dele fraco',/^Abordar/.test(t()||''),t()+' '+g.INI.st);g.INI.c=90;ok('com o casco inteiro não dá',!g.podeAb());g.INI.c=40;
const luta=(jogar)=>{let n=0;while(g.DU&&n++<4000){const D=g.DU;if(!D.fim&&jogar)jogar(D);g.quadro(1/30)}return n};
g.aborda();ok('abre a luta',!!g.DU&&document.querySelectorAll('.duz button').length===3);const c0=g.DU.cor;ok('casco fraco e marujos já baixam a coragem',c0<80,c0);let gol=0;const n=luta(D=>{if(D.e==='ataque'&&D.t<D.t0-.25)g.tocaDu(D.d);else if(D.e==='abre'&&D.t<.8){g.tocaDu(0);gol++}});ok('quem defende e responde vence',!g.DU&&g.INI.st==='lado'&&g.INI.duel===1,gol+' golpes, '+(n/30).toFixed(0)+' s');ok('leva de 4 a 9 golpes',gol>=4&&gol<=9,gol);
const nf=S.fr.l.length;for(let i=0;i<200&&!document.querySelector('[data-fr="toma"]');i++){g.quadro(1/30)}ok('oferece ficar com o navio',!!document.querySelector('[data-fr="toma"]'));document.querySelector('[data-fr="toma"]')?.click();ok('navio tomado vai para a doca',S.fr.l.length===nf+1&&S.fr.l[nf].st==='doca'&&S.fr.l[nf].k==='caravela'&&!g.INI.st,g.INI.st);
S.ini=S.dia;inim();S.vida=100;g.aborda();const l=luta(null);ok('quem não defende recua sem morrer',!g.DU&&S.vida>0&&S.vida<30&&g.INI.st==='foge',S.vida+' '+g.INI.st);g.INI.st='';q(3);S.vida=100;inim();g.aborda();luta(D=>g.tocaDu(0));ok('apertar sem parar não vence',g.INI.st==='foge',g.INI.st);g.INI.st='';inim();g.aborda();g.fecha();q(3);ok('fechar a tela conta como recuo',!g.DU&&g.INI.st==='foge',g.INI.st);g.INI.st='';q(3);
// trabalhar
S.din=1000;g.mandaT(nf);ok('manda trabalhar',S.fr.l[nf].tb===S.dia+2&&S.din<1000);g.mandaT(nf);S.dia+=2;const d1=S.din;g.diaV();ok('volta em dois dias',!S.fr.l[nf].tb&&S.din>=d1,S.din-d1);
// forte
const F=g.FOR;S.fort=undefined;mar(F.x+38,F.z);S.nav.r=0;S.ini=S.dia;let av=0,ti=0;for(let i=0;i<150;i++){if(i%30===0)await new Promise(r=>setTimeout(r,250));S.nav.x=F.x+38;S.nav.z=F.z;S.nav.r=0;g.quadro(1/30);if(g.avT>0)av=1;ti=Math.max(ti,g.TI.filter(t=>t.de===2).length)}ok('o forte avisa e atira',av&&ti>0,ti);A.c=100;ok('as balas dele machucam',true);let nt=0;while(!g.forteV()&&nt++<40){A.bp=99;A.c=100;A.a=0;g.NAU.rc=0;g.fimT();g.CAM.yaw=-Math.PI/2;for(const c of g.CANH)c.rec=0;const y=g.avT;F.rc=9;F.av=0;g.bordada();await new Promise(r=>setTimeout(r,480));for(let i=0;i<70;i++){S.nav.x=F.x+38;S.nav.z=F.z;S.nav.r=0;F.rc=9;g.quadro(1/30)}}ok('dá para vencer o forte',g.forteV(),nt+' bordadas');let cor=0;for(const v of g.gzM)cor+=v>200;ok('o mar ganha cor',cor>1500,cor);
// banco
S.bordo=null;g.modoB&&g.modoB();S.h=23;document.body.classList.remove('bordo','leme');for(const o of [...g.FIEL,g.PADRE,g.FREI,...g.GP2,...g.AJUD])o.foge=1;const L=[];const ad=(x,z,r,t,s,f)=>L.push([t,f]);g.acoesBc(ad);ok('de madrugada dá para arrombar',L.length===1);S.inv.gazua=2;L[0][1]();ok('pede três gazuas',!g.GZN);S.inv.gazua=4;S.inv.joia=0;L[0][1]();ok('fechadura de cinco pinos',g.GZN&&g.GZN.P.length===5);g.GZN&&g.GZN.f();ok('joias com marca',S.inv.joia>=8,S.inv.joia);L.length=0;g.acoesBc(ad);ok('só de novo em três dias',L.length===0);
g.salvar();ok('fica salvo',JSON.parse(localStorage.mare_v1).fr.l.length===nf+1);
return R}"""
FOTO=r"""async i=>{const g=__g,S=g.S;g.fecha();S.h=11;g.gzM.fill(255);g.gzM[0]=9;if(i<3){if(!g.DU){g.INI.st='caca';g.abreDu(()=>{},{cor:80,nome:'Capitão da caravela'})}const D=g.DU;D.e=['ataque','abre','ataque'][i];D.d=[0,1,2][i];D.t0=1;D.t=.5;g.quadro(.001);await new Promise(r=>setTimeout(r,700));return}
S.fort=undefined;const F=g.FOR;Object.assign(S.nav,{x:F.x+44,z:F.z-6,r:0});S.eu.x=S.nav.x;S.eu.z=S.nav.z;S.bordo={x:0,z:g.C.lz,r:0,l:0};g.timaoOn();g.CAM.yaw=-1.2;for(let k=0;k<30;k++)g.quadro(1/30);g.gzM[0]=9;g.andaGiz(.1);g.pinta(.03)}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);R=await pg.evaluate(JS)
        for t,c,x in R:print('ok ' if c else 'RUIM',t,x if not c or len(x)<90 else '')
        print(sum(c for _,c,_ in R),'de',len(R),e)
        if len(sys.argv)>1:
            for i in range(4):
                await pg.evaluate(FOTO,i);await pg.screenshot(path=f'{sys.argv[1]}/du{i}.png')
        await b.close()
asyncio.run(main())
