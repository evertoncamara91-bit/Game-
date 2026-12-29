# Lojas vivas: estoque, preço, funcionário, encomenda, trabalho, entregas e sociedade. Uso: python3 testes/lojas.py [pasta para fotos]
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]);window.__para=true;g.comeca();const q=(n=3)=>{for(let i=0;i<n;i++)g.quadro(1/30)},t=()=>g.atual&&g.atual.t;S.gado.length=0;S.bic.length=0;S.cli={k:'sol',h:9999};S.chuva=0;S.h=9;q();const T=g.ljS();
const vai=(x,z)=>{S.mont=false;S.cav.x=-190;S.cav.z=-190;S.eu.x=x;S.eu.z=z;S.ene=100;S.fome=S.sede=100;q(30)},bt=k=>{const b=document.querySelector(`#pn [data-lj="${k}"]`);if(!b||b.disabled)return false;b.click();return true},tx=()=>document.querySelector('#pn').textContent,zera=()=>{for(const k in S.inv)S.inv[k]=0};zera();
for(const [k,n] of [['carp',/Carpintaria do porto/],['ferr',/Forja/],['mina',/Balcão da mina/],['merc',/Mercado de pesca/]]){vai(...g.LJP[k]);ok('dá para chegar no balcão: '+k,n.test(t()||'')&&Math.hypot(S.eu.x-g.LJP[k][0],S.eu.z-g.LJP[k][1])<1.6,t()+' '+S.eu.x.toFixed(1)+' '+S.eu.z.toFixed(1));if(!g.atual)continue;g.atual.f();ok('abre com as quatro abas: '+k,document.querySelectorAll('#pn .ab4 button').length===4&&tx().includes(g.LJ[k].dono));g.fecha()}
// preço
T.carp.e.tabua=30;ok('meia prateleira: preço normal',Math.abs(g.fatJ('carp','tabua')-1)<.01);T.carp.e.tabua=0;const cz=g.fatJ('carp','tabua');T.carp.e.tabua=60;ok('vazia 50% mais cara, cheia 30% mais barata',cz===1.5&&Math.abs(g.fatJ('carp','tabua')-.7)<.01);
T.carp.e.tabua=30;S.din=500;g.abreLj('carp');let p0=g.cobJ('carp','tabua',3);bt('c:tabua');ok('compra 3 tábuas e paga',S.inv.tabua===3&&S.din===500-p0&&T.carp.e.tabua===27,p0);ok('o preço sobe ao comprar',g.cobJ('carp','tabua',30)/30>7*1.05);
bt('aba:1');T.carp.e.madeira=60;S.inv.madeira=9;g.abreLj('carp',1);ok('cheia não compra mais',!bt('v:madeira')&&/cheio/.test(tx()));T.carp.e.madeira=20;g.abreLj('carp',1);const d0=S.din;ok('vende madeira de duas em duas',bt('v:madeira')&&S.inv.madeira===7&&S.din>d0,S.din-d0);
// truque: comprar e vender de volta nunca dá lucro
{let ruim=[];for(const k in g.LJ)for(const it of g.LJ[k].v)if(g.LJ[k].b.includes(it))for(const e of[3,12,30,55]){const m=g.ITJ[it].m;if(e>=m)continue;T[k].e[it]=e;const l=Math.min(g.ITJ[it].l||1,e),c=g.cobJ(k,it,l);T[k].e[it]=e-l;const v=g.pagJ(k,it,l);if(v>=c)ruim.push([k,it,e,c,v])}ok('comprar e vender de volta não dá lucro',!ruim.length,JSON.stringify(ruim));
 ruim=[];for(const k in g.LJ)for(const r of g.LJ[k].r){if(g.ITJ[r.it].f)continue;for(const cheio of[.1,.5,.9]){for(const i in g.ITJ)for(const l in T)T[l].e[i]=g.ITJ[i].m*cheio;let c=g.taxaJ(k,r);for(const i in r.ins)c+=Math.min(...Object.keys(T).filter(l=>g.LJ[l].v.includes(i)).map(l=>g.cobJ(l,i,r.ins[i])),1e9);for(const l in T)T[l].e[r.it]=g.ITJ[r.it].m*cheio*.5;const v=Math.max(...Object.keys(T).filter(l=>g.LJ[l].b.includes(r.it)).map(l=>g.pagJ(l,r.it,Math.min(r.q,20))));if(v>=c*1.6)ruim.push([k,r.it,cheio,c,v])}}ok('encomendar para revender não vira máquina de dinheiro',!ruim.length,JSON.stringify(ruim));for(const k in g.LJ)T[k].e={...g.LJ[k].ini}}
// ferramentas
S.fer.machado=0;S.din=300;g.abreLj('ferr');ok('compra machado de ferro novo',bt('c:machado')&&S.fer.machado&&S.fd.machado===500&&!bt('c:machado'));S.fd.machado=100;S.inv.ferro=2;S.inv.cabo=2;S.inv.minerio=9;S.inv.carvao=9;g.abreLj('ferr',2);ok('a forja também conserta',/Consertar/.test(tx())&&!!document.querySelector('#pn [data-vp="r_machado"]'));
S.fer.picareta=0;S.din=100;S.inv.ferro=2;S.inv.cabo=1;g.abreLj('ferr',2);ok('encomenda a picareta: material e mão de obra',bt('e:4')&&!S.fer.picareta&&(g.prontas(),S.fer.picareta)&&S.inv.ferro===0&&S.inv.cabo===0&&S.din===85,S.din);ok('sem material não encomenda',!bt('e:4'));
// trabalho
S.din=0;g.abreLj('merc',3);S.ene=100;T.merc.e.galho=8;g.abreLj('merc',3);const h0=S.h;ok('trabalha no mercado',bt('t:0')&&!!g.LJF);q(90);ok('recebe pela peça e passa meia hora',S.din===3&&!g.LJF&&S.tj.merc===1&&S.h>h0+.45,S.din+' '+S.h);S.tj.merc=6;g.abreLj('merc',3);ok('no máximo 6 por dia',!bt('t:0'));S.tj.merc=0;S.ene=5;g.abreLj('merc',3);ok('cansado não trabalha',!bt('t:0'));S.ene=100;g.abreLj('merc',3);bt('t:0');g.fecha();q(5);ok('sair do balcão para o serviço',!g.LJF);
S.din=130;g.abreLj('carp',3);ok('carpinteiro pede licença',!bt('t:0')&&bt('lic:0')&&S.din===10&&bt('t:0'));q(90);g.fecha();
// entregas
S.h=9;S.qe=null;T.ferr.e.minerio=0;T.mina.e.minerio=40;S.ent=null;const L=g.pedidosJ(),i=L.findIndex(p=>p.de==='mina'&&p.it==='minerio');ok('o ferreiro pede minério',i>=0&&L.length<=3,JSON.stringify(L));g.abreLj('mina',3);S.din=0;ok('pega a carga',bt('g:'+i)&&S.ent&&S.ent.pa==='ferr'&&T.mina.e.minerio===32);vai(...g.LJP.ferr);ok('botão de entregar',/Entregar a carga: Ferreiro/.test(t()||''),t()+JSON.stringify([S.eu,!!S.ent,g.acoes().map(a=>a.t),document.querySelector('#painel')?.hidden]));g.atual?g.atual.f():(g.fecha(),g.entregaJ());ok('entrega e recebe',!S.ent&&S.din===26&&T.ferr.e.minerio===8,S.din);
S.ent={de:'carp',pa:'merc',it:'galho',n:8,pg:8,ate:0};S.din=0;g.entregaJ();ok('atrasada paga metade',S.din===4);
// sociedade
S.din=600;g.abreLj('carp',3);ok('compra 20% por $560',bt('s:0')&&S.soc.carp&&S.din===40);ok('primeira encomenda do dia sem taxa',g.taxaJ('carp',g.LJ.carp.r[0])===6&&(S.inv.madeira=4,g.encomJ('carp',0),g.taxaJ('carp',g.LJ.carp.r[0])===9));bt('p:cabo');ok('escolhe o que a loja faz primeiro',S.soc.carp.pri==='cabo');
S.soc.carp.ct=200;S.soc.carp.d=S.dia-7;T.carp.lu=200;S.din=0;S.h=7;g.horaJ();ok('recebe a parte da semana',S.din===40,S.din);S.soc.carp.d=S.dia-7;S.soc.carp.ct=10;S.din=0;g.horaJ();ok('quem não ajuda não recebe',S.din===0);g.abreLj('carp',3);ok('vende a parte por 60%',bt('ss:0')&&!S.soc.carp&&S.din===336);g.fecha();
// 30 dias sem jogador
for(const k in g.LJ)T[k].e={...g.LJ[k].ini};{let ped=0,neg=0;g.at_[0]=0;const par={};for(let d=0;d<30;d++)for(let h=0;h<24;h++){S.h=h;S.dia=100+d;g.horaJ();if(h===12)for(const k in T){if(!T[k].ok)par[k]=(par[k]||0)+1}if(!h)for(const k in g.LJ)for(const i in g.LJ[k].povo)ped+=g.LJ[k].povo[i];if(Object.values(T).some(l=>Object.values(l.e).some(e=>e<0||!isFinite(e))))neg=1}const pc=g.at_[0]/ped;ok('30 dias sem jogador: nenhum estoque negativo',!neg);ok('sozinha a cidade atende de 65% a 92% do povo',pc>.65&&pc<.92,(pc*100).toFixed(0)+'% paradas '+JSON.stringify(par)+JSON.stringify(Object.fromEntries(Object.entries(T).map(([k,l])=>[k,l.e]))))}
S.h=9;for(const k in g.LJ)T[k].e={...g.LJ[k].ini};const a=JSON.stringify(T.carp.e);g.lojasFora(500);ok('jogo fechado: trabalha até 3 dias e para',S.h===9&&JSON.stringify(T.carp.e)!==a);
g.salvar();ok('fica salvo',!!JSON.parse(localStorage.mare_v1).lj.carp);delete S.lj;delete S.soc;delete S.qe;q(40);g.abreLj('merc');ok('jogo salvo antigo abre',S.lj.merc.e.peixe>0);g.fecha();
S.h=11;vai(-18.6,182);q(30);ok('carpinteiro no lugar',g.LJG[0].g.visible);S.h=22;q(3);ok('de noite ele vai embora',!g.LJG[0].g.visible);
ok('pilhas seguem o estoque',(g.ljS().carp.e.tabua=0,q(40),g.LJM.p[0].L.every(m=>!m.visible))&&(g.ljS().carp.e.tabua=60,q(40),g.LJM.p[0].L.every(m=>m.visible)));
return R}"""
FOTO=r"""async i=>{const g=__g,S=g.S;S.h=11;S.mont=false;g.gzM.fill(255);const v=[[20,203,.9],[21,206,2.2],[14,197,2.8],[-13,-102,3.14],[17,206,1.2]][i];if(v){g.fecha();S.eu.x=v[0];S.eu.z=v[1];S.eu.r=v[2];g.cam&&0}else{S.din=400;Object.assign(S.inv,{madeira:8,tabua:9,cabo:2,ferro:3,minerio:5});g.abreLj(i<9?'carp':'ferr',(i-5)%4)}for(let k=0;k<14;k++)g.quadro(1/30);g.pinta(.03);return 1}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);R=await pg.evaluate(JS)
        for t,c,x in R:print('ok ' if c else 'RUIM',t,x if not c or len(x)<90 else '')
        print(sum(c for _,c,_ in R),'de',len(R),e)
        if len(sys.argv)>1:
            for i in range(11):
                await pg.evaluate(FOTO,i);await pg.screenshot(path=f'{sys.argv[1]}/lj{i}.png')
        await b.close()
asyncio.run(main())
