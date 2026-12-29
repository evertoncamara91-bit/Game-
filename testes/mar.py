import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from pt import *
async def main():
    async with async_playwright() as p:
        b,pg,errs=await abre(p)
        print(await pg.evaluate("""()=>{const g=__g,S=g.S;window.__para=true;g.comeca();S.bordo={x:0,z:-8.2,r:0,l:1};let s=7;const R=()=>(s=(s*16807)%2147483647)/2147483647;let pres=0,ruim=0,nan=0,px,pz,D=0,mx=0;for(let k=0;k<260;k++){S.fome=S.sede=S.ene=S.vida=90;px=S.nav.x;pz=S.nav.z;const a=R()*6.28;const m=.4+R()*.6;for(let i=0;i<110;i++){g.CAM.yaw=a;g.rumo(a,m);g.quadro(.033);if(isNaN(S.nav.x+S.nav.z+S.nav.r))nan++}if(g.preN(S.nav.x,S.nav.z,S.nav.r))ruim++;const d=Math.hypot(S.nav.x-px,S.nav.z-pz);D+=d;if(d<.4)pres++}g.J.y=0;
        // encalhado de proa na praia: sai?
        const sai=[];for(const [x,z,r] of [[-50,262,3.14],[34,336,0],[-130,315,-1.5],[90,60,1.2]]){Object.assign(S.nav,{x,z,r});g.NAU.v=0;for(let i=0;i<200;i++){g.CAM.yaw=r;g.rumo(r);g.quadro(.033)}const q=[S.nav.x,S.nav.z];const alvo=r+3.14;for(let i=0;i<700;i++){g.CAM.yaw=alvo;g.rumo(alvo);g.quadro(.033)}sai.push([q.map(v=>v|0),(Math.hypot(S.nav.x-q[0],S.nav.z-q[1]))|0])}g.J.y=0;return JSON.stringify({pres,ruim,nan,D:D|0,sai})}"""))
        # recarrega a bordo, com o jogo rodando de verdade e dedo no guia
        await pg.evaluate("()=>{const S=__g.S;Object.assign(S.nav,{x:6,z:280,r:1.57});S.bordo={x:0,z:-8.2,r:0,l:1};S.fez.bordo=S.fez.leme=1;S.per=__g.FICHA({nome:'Zé',bb:3});__g.salvar()}");await pg.reload();await pg.wait_for_function("window.pronto===true",timeout=90000);await pg.tap('#go');await pg.wait_for_timeout(1500)
        r=await pg.evaluate("()=>{const r=document.getElementById('joy').getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2,__g.S.nav.x,document.body.className]}");print(r)
        cd=await pg.context.new_cdp_session(pg);t=lambda k,x,y:cd.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':[] if k=='touchEnd' else [{'x':x,'y':y}]})
        await t('touchStart',r[0],r[1]);await t('touchMove',r[0],r[1]-40);await pg.wait_for_timeout(6000);print(await pg.evaluate("()=>[__g.S.nav.x,__g.S.nav.z,__g.NAU.v,__g.NAU.pano]"));await t('touchEnd',0,0);await pg.tap('#arma');await pg.wait_for_timeout(700);print(await pg.evaluate("()=>[__g.TI.length,__g.NAU.v]"))
        print(errs);await b.close()
asyncio.run(main())
