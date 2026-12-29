# Moinho, taverna, panos, cana, preço do armazém e empregados da fazenda. Uso: python3 testes/fazenda.py
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]);window.__para=true;g.comeca();const q=(n=3)=>{for(let i=0;i<n;i++)g.quadro(1/30)},t=()=>g.atual&&g.atual.t;S.gado.length=0;S.bic.length=0;S.cli={k:'sol',h:9999};S.chuva=0;S.h=10;q(30);for(const k in S.inv)S.inv[k]=0;
const vai=(x,z)=>{S.mont=false;S.cav.x=-190;S.cav.z=-190;S.eu.x=x;S.eu.z=z;S.ene=S.fome=S.sede=100;q(12)};
for(const [k,n] of [['moi','Moinho e padaria'],['tav','Balcão da taverna'],['pan','Casa de panos']]){vai(...g.LJP[k]);ok('balcão: '+n,t()===n&&Math.hypot(S.eu.x-g.LJP[k][0],S.eu.z-g.LJP[k][1])<1.2,t()+' '+S.eu.x.toFixed(1)+' '+S.eu.z.toFixed(1));g.abreLj(k,0);ok('vende algo: '+k,document.querySelectorAll('#pn [data-lj^="c:"]').length>2);g.fecha()}
// todo item tem nome e desenho
{const f=[];for(const k in S.inv)if(!g.NOME[k]||!g.IC[k]&&!['s_feijao','s_abobora','m_mandioca','m_tomate','m_cafe'].includes(k))f.push(k);ok('todo item tem nome e desenho',!f.length,f.join())}
{const f=[];for(const k in g.LJ){const L=g.LJ[k];for(const i of [...L.v,...L.b,...L.r.map(r=>r.it),...L.r.flatMap(r=>Object.keys(r.ins)),...Object.keys(L.ini),...Object.keys(L.povo)])if(!g.ITJ[i])f.push(k+':'+i);for(const i of L.b)if(!(g.ITJ[i].p>0))f.push(k+' paga '+i)}ok('toda loja conhece o preço do que mexe',!f.length,f.join())}
// armazém
S.vd={};S.inv.milho=60;const v1=g.valA('milho',10),d0=S.din;g.abre('arm');document.querySelector('#pn [data-v=milho]').click();ok('vende tudo e o preço cai',S.inv.milho===0&&S.din-d0<8*60&&S.din-d0>8*60*.55&&g.valA('milho',10)<v1*.75,(S.din-d0)+' '+v1+' '+g.valA('milho',10));g.fecha();for(let i=0;i<6;i++){S.dia++;g.armT()}ok('o preço volta em poucos dias',g.valA('milho',10)>=v1-3,g.valA('milho',10));
// cana
S.roca=[{s:1,g:0,w:0,x:20,z:20},{s:1,g:0,w:0,x:24,z:20}];g.refazRoca();S.inv.m_cana=1;S.cult='cana';g.planta(S.roca[0]);ok('planta cana',S.roca[0].c==='cana'&&S.inv.m_cana===0);S.roca[0].g=.6;g.verRoca();q(2);S.roca[0].g=1;g.colhe(S.roca[0]);ok('colhe cana',S.inv.cana>4,S.inv.cana);
// empregados
S.din=1000;let L=null;for(let x=70;x<150&&!L;x+=5)for(let z=10;z<120&&!L;z+=5)if(!g.naoCasa(x,z,7,5))L=[x,z];g.fincaC('sede',...L,0);const o=S.cas[0];o.et=5;o.bau=[{t:'P',it:{}},{t:'G',it:{}}];g.refazCas();vai(...g.saidaM(o));g.atual.f();q(8);{const [x,z]=g.locS(o,0,.9);S.eu.x=x;S.eu.z=z;q(12)}ok('fala com os empregados na sede',t()==='Falar com os empregados',t());g.abre('emp');ok('carroceiro precisa de carroça',document.querySelector('[data-ef=car]').disabled);g.clicaF('lav');g.clicaF('vaq');S.inv.carroca=1;g.clicaF('car');ok('contrata os três',S.emp.lav&&S.emp.vaq&&S.emp.car&&S.inv.carroca===0);g.fecha();
Object.assign(S.roca[0],{s:2,g:1,c:'feijao',w:0});Object.assign(S.roca[1],{s:2,g:.3,c:'cafe',w:0});S.gado.push({x:-20,z:0,r:0,id:1,leite:true,cor:0});S.bic.push({k:'Sheep',x:0,z:0,r:0,hx:0,hz:0,la:1,gd:0});S.emp.car=0;const d1=S.din;g.diaF();ok('paga o dia',d1-S.din===35);ok('lavrador colhe, planta e rega',g.temF_('feijao')>1&&S.roca[0].s===2&&S.roca[0].g<1&&S.roca[1].w===1,g.temF_('feijao'));ok('vaqueiro guarda leite e lã',g.temF_('leite')===2&&g.temF_('la')===2);S.emp.car=1;const d2=S.din;g.diaF();ok('carroceiro vende na cidade',S.din>d2-60&&g.temF_('leite')<=0,S.din-d2);S.din=10;g.diaF();ok('sem pagamento eles vão embora',!S.emp.lav&&!S.emp.vaq&&!S.emp.car);
g.saiS();g.salvar();ok('fica salvo',!!JSON.parse(localStorage.mare_v1).emp);delete S.emp;delete S.vd;g.diaF();q(5);ok('jogo salvo antigo abre',true);
return R}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);R=await pg.evaluate(JS)
        for t,c,x in R:print('ok ' if c else 'RUIM',t,x if not c or len(x)<90 else '')
        print(sum(c for _,c,_ in R),'de',len(R),e);await b.close()
asyncio.run(main())
