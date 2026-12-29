# Fogo e comida: fogueira de montar, fogão a lenha, panela e pratos. Uso: python3 testes/fogo.py [pasta para fotos]
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]);window.__para=true;g.comeca();const q=(n=3)=>{for(let i=0;i<n;i++)g.quadro(1/30)},esp=t=>new Promise(r=>setTimeout(r,t)),t=()=>g.atual&&g.atual.t;S.gado.length=0;S.bic.length=0;S.chuva=0;S.cli={k:'sol',h:9999};S.h=9;q();
const vai=(x,z,r=0)=>{S.mont=false;S.cav.x=-190;S.cav.z=-190;S.eu.x=x;S.eu.z=z;S.eu.r=r;S.ene=100;q(9)},bt=k=>{const b=document.querySelector(`#pn [data-vp="${k}"]`);if(!b||b.disabled)return false;b.click();return true},tx=()=>document.querySelector('#pn').textContent,cria=()=>{g.abre('alf');document.querySelector('#pn [data-aba="1"]').click();const c=document.querySelector('#pn [data-cat=fogo]');if(c.getAttribute('aria-expanded')!=='true')c.click()};
const F=()=>{if(!g.atual)throw Error(JSON.stringify([S.eu,S.fgs,g.acoes().map(a=>a.t),R.filter(r=>!r[1])]));return g.atual.f()};const zera=()=>{for(const k in S.inv)S.inv[k]=0};
let L=null;for(let x=-6;x<14&&!L;x+=2)for(let z=8;z<18&&!L;z+=2){vai(x,z);if(g.lugarFg())L=[x,z]}ok('achou lugar no campo',L,L);
zera();cria();ok('sem material não monta',!bt('f_fogueira'));g.fecha();S.inv.galho=20;S.inv.pedra=12;
S.chuva=2;cria();ok('na chuva não monta',!bt('f_fogueira')&&/chovendo/.test(tx()));g.fecha();S.chuva=0;
S.eu.x=6;S.eu.z=250;q(2);ok('no cais não monta',g.naoFg()==='sem lugar aqui',g.naoFg());vai(...L);
cria();ok('monta a fogueira: 5 gravetos e 4 pedras',bt('f_fogueira')&&S.fgs.length===1&&S.inv.galho===15&&S.inv.pedra===8);g.fecha();const f=S.fgs[0];q(3);
ok('fogo aceso, com a chama no meio das pedras',Math.hypot(g.FGM[0].ch.position.x,g.FGM[0].ch.position.z)<.01&&f.h>2&&g.FGM.length===1&&g.FGM[0].ch.visible,f.h);ok('não nasce em cima da pessoa',Math.hypot(f.x-S.eu.x,f.z-S.eu.z)>1.2);
{const lx=S.eu.x,lz=S.eu.z;S.h=22;ok('ilumina à noite',g.luzFg(S.eu,16)&&g.luzFg({x:f.x+3,z:f.z},16)[0]===f.x);S.h=9}
vai(f.x+1.3,f.z);ok('botão da fogueira',t()==='Usar a fogueira',t());F();S.fome=30;S.inv.peixe=2;g.fecha();g.abreF(f);ok('peixe no espeto gasta um graveto e fica pronto na fogueira',bt('g_epeixe')&&(g.assa(),S.inv.p_assado===1)&&S.inv.peixe===1&&S.inv.galho===14,S.inv.p_assado);
S.fome=100;S.inv.madeira=5;g.fecha();g.abreF(f);ok('de barriga cheia também dá para assar e guardar',bt('g_epeixe')&&S.inv.peixe===0);g.assa();S.inv.peixe=1;let h=f.h;ok('graveto alimenta',bt('g_lgalho')&&Math.abs(f.h-h-.5)<.01);h=f.h;ok('madeira alimenta 6 h',bt('g_lmadeira')&&Math.abs(f.h-h-6)<.01);bt('g_lmadeira');ok('não passa de 12 h',f.h===12&&!bt('g_lmadeira'),f.h);ok('na fogueira não tem panela',!document.querySelector('#pn [data-vp^=g_p]'));g.fecha();
g.passa(3);ok('o tempo gasta a lenha',Math.abs(f.h-9)<.01,f.h);S.chuva=1;q(2);ok('chuva apaga',f.h===0&&!g.FGM[0].ch.visible);g.abreF(f);ok('na chuva não acende',!bt('g_lmadeira'));g.fecha();S.chuva=0;vai(f.x+1.3,f.z);ok('botão muda para acender',t()==='Acender a fogueira',t());g.abreF(f);S.fome=20;ok('apagada não assa',!bt('g_epeixe'));g.fecha();
S.inv.galho=20;S.inv.pedra=20;vai(L[0]+9,L[1]+2);const mont=()=>{cria();const r=bt('f_fogueira');g.fecha();return r};let n=0;for(let i=0;i<14&&S.fgs.length<3;i++){vai(L[0]-14+i*4,L[1]+(i%3)*5);if(mont())n++}ok('no máximo três',S.fgs.length===3&&g.naoFg()==='já tem 3',S.fgs.length);
let p=S.inv.pedra;g.abreF(S.fgs[2]);ok('desmanchar devolve as pedras',bt('g_desm')&&S.fgs.length===2&&g.FGM.length===2&&S.inv.pedra===p+4);q(2);
// casa
zera();S.pan=null;S.fgo=0;vai(0,-9.5);g.entra();await esp(900);q(6);ok('dentro de casa',g.den);const fog=()=>g.PO.find(o=>/fogão/.test(typeof o.t==='function'?o.t():o.t));ok('fogão apagado pede lenha',fog().t()==='Pôr lenha no fogão',fog().t());fog().f();ok('sem lenha não acende',!bt('g_lmadeira')&&/Falta uma panela/.test(tx()));g.fecha();
S.inv.madeira=2;fog().f();ok('acende com madeira',bt('g_lmadeira')&&S.fgo===6&&S.inv.madeira===1);g.fecha();Object.assign(S.inv,{peixe:1,mandioca:1,feijao:2,milho:1,leite:1});fog().f();ok('sem panela não cozinha',!bt('g_pmarmita'));g.fecha();
S.pan={d:300,m:300};fog().f();ok('ensopado',bt('g_pensopado')&&(g.assa(),S.inv.ensopado===1)&&S.inv.peixe===0&&S.fgo>5);ok('marmita',bt('g_pmarmita')&&(g.assa(),S.inv.marmita===1)&&S.inv.feijao===0);ok('canjica',bt('g_pcanjica')&&(g.assa(),S.inv.canjica===1)&&S.fgo>4);ok('panela gasta',S.pan.d===297);Object.assign(S.inv,{milho:1,leite:1});S.fgo=0;g.fecha();fog().f();ok('fogo apagado não cozinha',!bt('g_pcanjica'));S.inv.galho=1;g.fecha();fog().f();ok('um graveto dá um prato',bt('g_lgalho')&&bt('g_pcanjica')&&S.fgo>=1.4&&S.fgo<=2);{let k=0;while(S.fgi.some(i=>i.h>0)&&k++<40)g.passa(.05);ok('e a lenha basta para ele',S.fgi.every(i=>i.h<=0),k)}g.assa();
S.pan.d=1;Object.assign(S.inv,{milho:1,leite:1});S.fgo=6;g.fecha();fog().f();bt('g_pcanjica');ok('a panela fura e para de cozinhar',S.pan.d===0&&/Falta uma panela/.test(tx()));g.fecha();g.sai();await esp(900);q(3);
S.fome=20;g.abre('alf');{const a=document.querySelector('#pn [data-aba="0"]');a.click()}{const b=document.querySelector('#pn [data-u=ensopado]');b&&b.click()}ok('comer o ensopado: 65',Math.abs(S.fome-85)<1,S.fome);g.fecha();
S.inv.minerio=1;S.inv.carvao=1;g.abre('forja');ok('conserta a panela',bt('g_cpan')&&S.pan.d===270&&S.inv.minerio===0,JSON.stringify(S.pan));S.pan=null;S.din=89;g.fecha();g.abre('forja');ok('sem dinheiro não compra',!bt('g_panela'));S.din=100;g.fecha();g.abre('forja');ok('compra por $90',bt('g_panela')&&S.din===10&&S.pan.d===300);S.pan=null;S.inv.ferro=2;g.fecha();g.abre('forja');{const b=document.querySelector('#pn [data-r="5"]');b.click()}g.prontas();ok('forja com 2 ferros',S.pan&&S.inv.ferro===0);g.fecha();
S.pan=null;g.achaPn(1);ok('panela velha achada',S.pan&&S.pan.d===90);
{const n=S.fgs.length;g.salvar();ok('fica salvo',JSON.parse(localStorage.mare_v1).fgs.length===n&&JSON.parse(localStorage.mare_v1).pan.d===90)}
for(const k of['fgs','fgo','pan'])delete S[k];g.refazFg();q(5);g.abre('forja');g.fecha();g.abreF('fogao');g.fecha();ok('jogo salvo antigo abre sem erro',g.FGM.length===0);
return R}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);R=await pg.evaluate(JS)
        for t,c,x in R:print('ok ' if c else 'RUIM',t,x if not c or len(x)<90 else '')
        print(sum(c for _,c,_ in R),'de',len(R),e);await b.close()
asyncio.run(main())
