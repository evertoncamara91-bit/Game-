# Tranca de pinos: regras e toque de verdade, com o celular deitado e em pé. Uso: python3 testes/tranca.py
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
R=[]
def ok(t,c,x=''):R.append(bool(c));print('ok ' if c else 'RUIM',t,'' if c else x)
REG=r"""()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]);window.__para=true;g.comeca();const q=(n,dt=1/60)=>{for(let i=0;i<n;i++)g.quadro(dt)};S.gado.length=0;let abriu=0;const nova=(n=5,v=1.25)=>{S.inv.gazua=9;abriu=0;g.abreGz(n,v,()=>abriu++);q(1)},em=i=>{const G=g.GZN;G.dedo=true;G.h=0;G.px=G.P[i].x;g.moveZ(0,0)};
let bom=1;for(let k=0;k<60;k++){nova();if(g.GZN.P.some((p,i)=>p.r<8||p.r>44||i&&Math.abs(p.r-g.GZN.P[i-1].r)<3.9))bom=0;g.fecha()}ok('cada tranca nasce diferente e possível',bom);
nova();em(0);const p=g.GZN.P[0];while(p.h<p.r)g.moveZ(0,-1),q(1);q(10);ok('ainda não prende antes da hora',!p.ok);q(30);ok('segurar na linha prende o pino',p.ok);ok('a gazua não gastou',S.inv.gazua===9);
em(1);const p1=g.GZN.P[1];while(p1.h<p1.r*.6)g.moveZ(0,-1),q(1);g.GZN.dedo=false;q(40);ok('soltar o dedo desce o pino',p1.h<.5&&!p1.ok);
em(1);while(p1.h<p1.r+5)g.moveZ(0,-1),q(1);const t0=g.GZN.ten;q(8);ok('passar da linha entorta',g.GZN.ten>t0+.1);g.GZN.dedo=false;q(150);ok('descansar endireita',g.GZN.ten<.05&&S.inv.gazua===9,g.GZN.ten);
em(1);const x0=g.GZN.px;g.moveZ(0,-20);q(1);g.moveZ(200,0);ok('erguida, não pula para outro pino',g.GZN.px===x0);em(0);g.moveZ(0,-60);q(1);ok('pino pronto não atrapalha',g.GZN.h<=5&&g.GZN.P[0].ok);
em(1);for(let i=0;i<300&&S.inv.gazua===9;i++){g.moveZ(0,-30);q(1)}ok('forçar quebra e solta um pino',S.inv.gazua===8&&g.okZ()===0);q(80);ok('a próxima gazua entra sozinha',g.GZN&&!g.GZN.cai);S.inv.gazua=1;em(1);for(let i=0;i<300&&g.GZN&&S.inv.gazua;i++){g.moveZ(0,-30);q(1)}q(80);ok('sem gazua, a tela fecha',!g.GZN&&document.querySelector('#pn').hidden);
// três mãos: calma, média e bruta. passo = quanto o dedo treme
const mao=(passo,tremor)=>{let gasto=0,ab=0;for(let k=0;k<12;k++){nova();let n=0;while(g.GZN&&!abriu&&n++<5000){const G=g.GZN,p=G.P.find(p=>!p.ok);if(!p||G.cai||G.abre){q(1);continue}G.dedo=true;if(Math.abs(G.px-p.x)>6&&G.h<1)g.moveZ((p.x-G.px)/.88,0);else{const e=p.r-G.h;g.moveZ(0,(e>.6?-passo:e<-.6?passo*.8:0)+(Math.random()-.5)*tremor)}q(1)}ab+=abriu;gasto+=9-S.inv.gazua;if(g.GZN)g.fecha();q(1)}return[ab,gasto/12]};
const a=mao(.8,.8),b=mao(2,3.4),c=mao(9,16);ok('mão calma abre quase sem gastar',a[0]===12&&a[1]<.5,a);ok('mão média abre gastando pouco',b[0]>=10&&b[1]<4,b);ok('mão bruta gasta muito mais',c[1]>b[1]+1.5,c+' x '+b);R.push(['gazuas por cofre: calma '+a[1].toFixed(1)+', média '+b[1].toFixed(1)+', bruta '+c[1].toFixed(1),1,'']);
nova(3,.8);ok('serve para tranca de três pinos',g.GZN.P.length===3);g.fecha();q(2);ok('fechar limpa',!g.GZN);return R}"""
async def toque(p,w,h,nome):
    b,pg,e=await abre(p,True,w,h);c=await pg.context.new_cdp_session(pg);ev=pg.evaluate
    await ev("()=>{const g=__g;window.__para=true;window.__q=n=>{for(let i=0;i<n;i++)g.quadro(1/60)};g.comeca();g.S.gado.length=0;g.S.inv.gazua=5;window.__ab=0;g.abreGz(5,1.25,()=>window.__ab=1);__q(3)}");await pg.wait_for_timeout(200)
    deita=await ev("()=>innerHeight>innerWidth");M=lambda a,b_:(-b_,a) if deita else (a,b_)
    T=lambda k,x=None:c.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':[{'x':x[0],'y':x[1]}] if x else []})
    for i in range(5):
        o=[w/2,h/2];await T('touchStart',o)
        for _ in range(60):
            d=await ev("i=>{const G=__g.GZN;return G?[G.P[i].x-G.px,G.h]:null}",i)
            if not d or abs(d[0])<5:break
            v=max(-14,min(14,d[0]/.88));m=M(v,0);o=[o[0]+m[0],o[1]+m[1]];await T('touchMove',o);await ev('__q(2)')
        for _ in range(220):
            d=await ev("i=>{const G=__g.GZN;return G?[G.P[i].r-G.h,G.P[i].ok]:null}",i)
            if not d or d[1]:break
            if abs(d[0])>1:v=max(-2.6,min(2.6,-d[0]/.42));m=M(0,v);o=[o[0]+m[0],o[1]+m[1]];await T('touchMove',o);await ev('__q(2)')
            else:await ev('__q(4)')
        await T('touchEnd');await ev('__q(4)')
    await ev('__q(80)');ok(nome+': abre só com o dedo',await ev("__ab")==1,await ev("()=>JSON.stringify(__g.GZN&&{ok:__g.okZ(),t:__g.GZN.ten})"));ok(nome+': sem erro',not e,e);await b.close()
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p)
        for t,c,x in await pg.evaluate(REG):ok(t,c,x)
        await b.close();await toque(p,844,390,'deitado');await toque(p,390,844,'em pé');print(sum(R),'de',len(R),e)
asyncio.run(main())
