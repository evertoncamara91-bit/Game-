# Tranca de dois dedos: encaixe da gazua, molas, giro, três gazuas por tranca e toque de verdade com dois dedos. Uso: python3 testes/tranca.py
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
R=[]
def ok(t,c,x=''):R.append(bool(c));print('ok ' if c else 'RUIM',t,'' if c else x)
AJ=r"""()=>{const g=__g,S=g.S;window.__para=true;g.comeca();S.gado.length=0;window.q=(n,dt=1/60)=>{for(let i=0;i<n;i++)g.quadro(dt)};window.ab=0;let id=0;window.nova=(k='cadeado',d=1.1,i='t'+id++)=>{S.inv.gazua=9;ab=0;g.abreGz(k,d,()=>ab++,i);q(1)};
window.entra=()=>{const G=g.GZN;G.dedo=true;let n=0;while(G.h>8&&n++<200)g.moveZ(0,2),q(1);n=0;while(G.px<200&&n++<200)g.moveZ(3,0),q(1)};
window.ir=i=>{const G=g.GZN;G.dedo=true;let n=0;while(Math.abs(G.px-G.P[i].x)>1.5&&n++<900){if(G.h>2)g.moveZ(0,2);g.moveZ(Math.max(-5,Math.min(5,(G.P[i].x-G.px)/1.05)),0);q(1)}return Math.abs(G.px-G.P[i].x)<=1.5};
window.sobe=(i,k=1)=>{const p=g.GZN.P[i];let n=0;while(p.h<p.r*k&&n++<900)g.moveZ(0,-1.2),q(1)};window.prende=i=>{const p=g.GZN.P[i];let n=0;while(!p.ok&&n++<500){if(p.h<p.r)g.moveZ(0,-.6);q(1)}return p.ok}}"""
REG=r"""()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]);
{const V=[];let bom=1;for(let k=0;k<60;k++){nova(['cadeado','porta','cofre'][k%3]);const P=g.GZN.P;V.push(P.map(p=>p.x.toFixed(0)+p.r.toFixed(0)+p.mo.toFixed(1)).join());if(P.length!==5||P.some((p,i)=>p.r<8||p.r>37||i&&p.x-P[i-1].x<54))bom=0;g.fecha();q(1)}ok('sempre cinco pinos, possíveis',bom);ok('cada tranca é de um jeito',new Set(V).size===60,new Set(V).size)}
nova('porta',1,'fixa');const a=JSON.stringify(g.GZN.P.map(p=>[p.x,p.r]));g.fecha();q(1);nova('porta',1,'fixa');ok('a mesma tranca guarda o lugar e a altura dos pinos',a===JSON.stringify(g.GZN.P.map(p=>[p.x,p.r])));ok('molas de forças diferentes',Math.max(...g.GZN.P.map(p=>p.mo))/Math.min(...g.GZN.P.map(p=>p.mo))>1.15);g.fecha();q(1);
// encaixe: nada atravessa
nova();let G=g.GZN;G.dedo=true;for(let i=0;i<60;i++)g.moveZ(5,0),q(1);ok('alta demais, bate na chapa e não entra',G.px<168,G.px);entra();ok('na altura certa entra pela boca',G.px>192,G.px);
{let ru=0,ct=0;const mo=[];for(let k=0;k<5000;k++){g.moveZ((Math.random()-.45)*16,(Math.random()-.55)*12);if(k%2)q(1);const H=g.GZN;if(!H||H!==G)break;if(H.cai)continue;ct++;if(H.px>192){const y=g.TZ.rep-H.h;for(const p of H.P){const d=Math.abs(p.x-H.px),yb=g.pontaZ(p);if(d<19&&d>8&&y<yb-.6)ru++,mo.push(['lado',d,y-yb,p.ok,p.h]);if(d<=8&&y<yb-1.6)ru++,mo.push(['ponta',y-yb,p.ok,p.h,H.ten])}if(!H.P.some(p=>Math.abs(p.x-H.px)<=8)&&y<g.TZ.te+2)ru++,mo.push(['teto',y]);for(const [x,yy] of g.hasteZ(H.px,H.h,H.ten))if(x>192&&x<H.px-14){if(yy>g.TZ.fu-1||yy<g.TZ.te+3)ru++,mo.push(['haste',yy,x-H.px,H.h]);for(const p of H.P)if(Math.abs(p.x-x)<13&&yy<g.pontaZ(p)+3)ru++,mo.push(['hp',yy-g.pontaZ(p),x-H.px,H.h,H.ten])}}}ok('mexendo ao acaso, a gazua nunca atravessa nada',ru===0&&ct>300,ru+' em '+ct+JSON.stringify(mo.slice(0,5)))}if(g.GZN)g.fecha();q(1);
// tensão
nova();G=g.GZN;entra();ir(0);sobe(0);q(60);ok('sem a chave de tensão o pino não prende',!G.P[0].ok);G.dedo=false;q(40);ok('soltou, a mola devolve o pino',G.P[0].h<.5);
g.apertaZ(true);ir(0);sobe(0,.5);const h1=G.P[0].h;q(20);ok('a mola empurra de volta',G.P[0].h<h1,[h1,G.P[0].h]);ok('com a tensão, prende',(sobe(0),prende(0)));ok('sem gastar gazua',S.inv.gazua===9);ir(1);sobe(1);ok('o segundo também',prende(1));G.dedo=false;q(20);ok('com a chave presa, os prontos ficam',g.okZ()===2);
g.apertaZ(false);q(20);ok('soltou a chave: tudo cai e recomeça',g.okZ()===0&&S.inv.gazua===9);g.apertaZ(true);ir(0);sobe(0);prende(0);ir(1);sobe(1,.9);g.apertaZ(false);q(20);ok('soltou com a gazua forçando: quebra',S.inv.gazua===8&&g.okZ()===0,S.inv.gazua);q(80);ok('a próxima começa do lado de fora',g.GZN&&!g.GZN.cai&&g.GZN.px<160);g.fecha();q(1);
{nova('cadeado',1,'mole');const P=g.GZN.P;P[0].mo=.7;P[1].mo=2;P[0].pr=P[1].pr=5;P[0].r=P[1].r=30;const ga=i=>{ir(i);let n=0;while(P[i].h<20&&n<900){g.moveZ(0,-1.5);q(1);n++}return n};g.apertaZ(true);entra();const m=ga(0),d=ga(1);ok('mola dura pede mais dedo',d>m*1.5,m+' x '+d);g.fecha();q(1)}
// três por tranca
nova('cadeado',1.3,'tres');for(let k=0;k<3;k++){if(!g.GZN)break;g.GZN.ten=0;entra();g.apertaZ(true);ir(2);for(let i=0;i<500&&g.GZN&&!g.GZN.cai;i++){g.moveZ(0,-30);q(1)}q(80)}ok('três quebradas encerram a tranca',!g.GZN&&S.inv.gazua===6,S.inv.gazua);g.abreGz('cadeado',1,()=>0,'tres');ok('com mais gazuas guardadas, só amanhã',!g.GZN);S.dia++;g.abreGz('cadeado',1,()=>0,'tres');ok('no dia seguinte deixa de novo',!!g.GZN);g.fecha();q(1);
// giro
const cheia=()=>{const r=cheia0();q(40);return r},cheia0=()=>{nova('porta',1.1);entra();g.apertaZ(true);for(let i=0;i<5;i++){ir(i);sobe(i);prende(i)}return g.okZ()===5};ok('prende os cinco',cheia());q(60);ok('não abre sozinha: faltam as bolinhas',!ab&&g.GZN);for(let i=0;i<400&&g.GZN&&g.GZN.gl<1;i++){g.giraZ(2,0);q(1)}q(30);ok('uma bolinha só não abre, e nada quebra',!ab&&g.GZN&&!g.GZN.cai&&S.inv.gazua===9);g.apertaZ(false);q(40);ok('soltar o dedo não perde nada',g.okZ()===5&&g.GZN.gl===1);for(let i=0;i<400&&g.GZN&&g.GZN.gr<1;i++){g.moveZ(0,2);q(1)}q(70);ok('as duas dentro dos círculos abrem',ab===1);
cheia();for(let i=0;i<30&&g.GZN&&!g.GZN.abre;i++){g.giraZ(40,40);q(1)}q(70);ok('com pressa também abre, sem quebrar',ab===1&&S.inv.gazua===9);
// mãos
const mao=(passo,tr,gi,at)=>{let fr=0,ganhou=0,gas=0,N=14;for(let k=0;k<N;k++){nova(['cadeado','porta','cofre'][k%3],[1.1,1,1.35][k%3]);let n=0,V=[],tm=0;while(g.GZN&&!ab&&n++<9000){const H=g.GZN;if(H.cai||H.abre){q(1);continue}g.apertaZ(true);H.dedo=true;if(H.px<190){if(H.h>8)g.moveZ(0,2);else g.moveZ(3,0);q(1);continue}const i=H.P.findIndex(p=>!p.ok);if(i<0){const v=gi*(.6+Math.random()*.8);g.giraZ(v,v*(.8+Math.random()*.4));q(1);continue}const p=H.P[i];if(Math.abs(H.px-p.x)>3&&p.h<.5){if(H.h>3)g.moveZ(0,2);g.moveZ(Math.max(-5,Math.min(5,(p.x-H.px)/1.05)),0)}else{V.push(p.h);if(V.length>at)V.shift();const e=p.r-V[0];if(H.ten>.55&&passo<3)H.des=1;if(H.des){H.dedo=false;if(H.ten<.1)H.des=0;q(1);continue}g.moveZ(0,(e>.5?-passo:e<-.5?passo*.7:0)*(Math.abs(e)<6?.4:1)+(tm=tm*.86+(Math.random()-.5)*tr*.5))}q(1)}ganhou+=ab;gas+=9-S.inv.gazua;fr+=n;if(g.GZN)g.fecha();q(1)}return[ganhou/N,gas/N,Math.round(fr/N/60)]};
const c=mao(.7,.4,.8,5),m=mao(1.6,1.7,1,10),b=mao(7,8,7,12);ok('mão calma abre',c[0]>.85,c);ok('mão média abre, mas demora',m[0]>=.35&&m[2]>c[2]*1.5,m);ok('mão bruta quase não abre',b[0]<.3,b);R.push([`calma ${c[0].toFixed(2)} (${c[1].toFixed(1)} gazuas), média ${m[0].toFixed(2)} (${m[1].toFixed(1)}), bruta ${b[0].toFixed(2)} (${b[1].toFixed(1)}); segundos: ${c[2]} e ${m[2]}`,1,'']);
// baús
S.inv.gazua=0;S.fez.bau=0;S.mont=false;S.bordo=null;S.eu.x=g.BAU[0]+1.6;S.eu.z=g.BAU[1];q(12);ok('o baú da ilha está trancado',g.atual&&g.atual.t==='Baú trancado',g.atual&&g.atual.t);if(g.atual)g.atual.f();ok('abre a tela da senha',/Baú trancado/.test(document.querySelector('#pn').textContent));const bt=v=>{const e=document.querySelector(`[data-sn="${v}"]`);if(!e||e.disabled)return 0;e.click();return 1};ok('sem gazua o botão fica apagado',!bt('gz'));g.fecha();
const se=S.cs.ilh?.se||null;S.inv.gazua=5;q(12);g.atual.f();ok('com gazua, abre o cadeado',bt('gz')&&g.GZN&&g.GZN.tipo==='cadeado');g.fecha();q(2);q(12);g.atual.f();const k=g.segC({bau:1,id:'ilh'});for(let i=0;i<3;i++)for(let j=0;j<k[i];j++)bt('m'+i);const d0=S.din;bt('ok');ok('a senha certa abre',S.din===d0+150&&S.fez.bau===1,[k,S.din-d0]);return R}"""
async def toque(p,w,h,nome):
    b,pg,e=await abre(p,True,w,h);c=await pg.context.new_cdp_session(pg);ev=pg.evaluate
    await ev("()=>{const g=__g;window.__para=true;window.__q=n=>{for(let i=0;i<n;i++)g.quadro(1/60)};g.comeca();g.S.gado.length=0;g.S.inv.gazua=5;window.__ab=0;g.abreGz('cadeado',1.1,()=>window.__ab=1,'toq');__q(3)}");await pg.wait_for_timeout(200)
    deita=await ev("()=>innerHeight>innerWidth");M=lambda a,b_:(-b_,a) if deita else (a,b_);P=lambda u,v:[w*(1-v),h*u] if deita else [w*u,h*v]
    te=P(.2,.6);o=P(.42,.6)
    async def T(k,pts):await c.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':[{'x':x[0],'y':x[1],'id':i} for i,x in pts]})
    await T('touchStart',[(0,te)]);await T('touchStart',[(0,te),(1,o)]);ok(nome+': dedo esquerdo segura a chave',await ev("__g.GZN.te"))
    async def mexe(dx,dy,n=1):
        nonlocal o
        m=M(dx,dy);o=[o[0]+m[0],o[1]+m[1]]
        await T('touchMove',[(0,te),(1,o)]);await ev(f'__q({n})')
    for _ in range(60):
        if await ev("__g.GZN.h")<6:break
        await mexe(0,3)
    for i in range(5):
        for _ in range(170):
            if _%2:await pg.wait_for_timeout(6)
            d=await ev("i=>{const G=__g.GZN;return G?[G.P[i].x-G.px,G.h,G.px]:null}",i)
            if not d or abs(d[0])<4:break
            if d[1]>3 and d[2]>170:await mexe(0,3);continue
            await mexe(max(-11,min(11,d[0]/1.05)),0)
        for _ in range(300):
            d=await ev("i=>{const G=__g.GZN,p=G&&G.P[i];return G?[p.r-p.h,p.ok]:null}",i)
            if not d or d[1]:break
            if d[0]>.5:await mexe(0,-1.6 if d[0]>3 else -.9)
            else:await ev('__q(2)')
        for _ in range(60 if i<4 else 0):
            if (o[0]<=w*.41 if deita else o[1]>=h*.59):break
            await mexe(0,5)
    await ev('__q(40)')
    ok(nome+': os cinco pinos presos com dois dedos',await ev("__g.okZ()")==5,await ev("__g.okZ()"))
    await T('touchEnd',[]);await ev('__q(30)');ok(nome+': soltou os dedos e os pinos ficam',await ev("__g.okZ()")==5)
    te=P(.25,.3);o=P(.75,.3);await T('touchStart',[(0,te)]);await T('touchStart',[(0,te),(1,o)])
    if len(sys.argv)>1:await ev('__q(9)');m=M(0,60);te=[te[0]+m[0],te[1]+m[1]];await T('touchMove',[(0,te),(1,o)]);await ev('__q(3)');await pg.screenshot(path=sys.argv[1]+('1' if deita else '0')+'.png')
    for _ in range(110):
        if await ev("!__g.GZN||!!__g.GZN.abre"):break
        m=M(0,2);te=[te[0]+m[0],te[1]+m[1]];o=[o[0]+m[0],o[1]+m[1]];await T('touchMove',[(0,te),(1,o)]);await ev('__q(1)')
    await T('touchEnd',[]);await ev('__q(90)');ok(nome+': arrastou as bolinhas e abriu',await ev("__ab")==1,await ev("()=>JSON.stringify(__g.GZN&&{ok:__g.okZ(),t:__g.GZN.ten,l:__g.GZN.gl,r:__g.GZN.gr})"));ok(nome+': sem erro',not e,e);await b.close()
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);await pg.evaluate(AJ)
        for t,c,x in await pg.evaluate(REG):ok(t,c,x)
        await b.close();await toque(p,844,390,'deitado');await toque(p,390,844,'em pé');print(sum(R),'de',len(R),e)
if __name__=="__main__":asyncio.run(main())
