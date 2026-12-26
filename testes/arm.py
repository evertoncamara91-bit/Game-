import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from pt import *
async def main():
    async with async_playwright() as p:
        b,pg,errs=await abre(p)
        async def ev(js): return await pg.evaluate("async()=>{const g=__g,S=g.S,q=(n,d=.033)=>{for(let i=0;i<n;i++)g.quadro(d)},esp=n=>new Promise(r=>setTimeout(r,n));window.__para=true;"+js+"}")
        r=await ev("g.comeca();S.din=100;g.CAM.tq=1e12;q(5);const [x,z]=g.ARMR.loc(1.25,4.9);let n=0;while(Math.hypot(S.eu.x-x,S.eu.z-z)>.7&&n++<900){g.CAM.yaw=Math.atan2(x-S.eu.x,z-S.eu.z);g.J.y=1;q(1)}g.J.y=0;q(10);const t=g.atual&&g.atual.t;g.segura=true;q(10);g.segura=false;return [n,t,document.querySelector('#pn h2')?.textContent]");print('loja',r)
        await pg.wait_for_timeout(1300);await pg.screenshot(path='/tmp/loja.png')
        await pg.tap('[data-w=alfanje]');await pg.wait_for_timeout(200);print(await ev("return [S.din,S.arm.tem,S.arm.sel,[...document.querySelectorAll('[data-w]')].map(b=>b.dataset.w+':'+b.disabled+':'+b.querySelector('.pr').textContent)]"))
        await pg.tap('[data-w=espada]',force=True);print('sem dinheiro',await ev("return [S.din,S.arm.tem]"))
        await pg.tap('#pn [data-f]');await ev("g.sacar();q(20)")
        # bandido treino perto
        for k in ['faca','porrete','cutelo','machadob','marreta','alfanje','sabre','espada']:
            r=await ev(f"g.BN.forEach(n=>g.scene.remove(n.g));g.BN.length=0;S.vida=100;if(!S.arm.tem.includes('{k}'))S.arm.tem.push('{k}');S.arm.sel='{k}';if(!g.MI.on)g.sacar();const X=g.juca.x-6,Z=g.juca.z-6;S.eu.x=X;S.eu.z=Z;g.CAM.yaw=.3;const n=g.mkBandido(X+.6,Z+2.6,{{treino:1}});let i=0,h=0;g.MI.fogo=true;while(!n.morto&&i++<600){{S.vida=100;const D=Math.hypot(n.x-S.eu.x,n.z-S.eu.z);g.CAM.yaw=Math.atan2(n.x-S.eu.x,n.z-S.eu.z);g.J.y=D>1.7?1:0;g.quadro(.033)}}g.J.y=0;g.MI.fogo=false;return ['{k}',(i*.033).toFixed(1)+'s',n.morto>0,n.vida]");print(r)
        r=await ev("g.BN.forEach(n=>g.scene.remove(n.g));g.BN.length=0;q(5);S.mont=true;const X=g.juca.x-6,Z=g.juca.z-6;S.cav.x=X;S.cav.z=Z;S.cav.r=0;q(5);if(!g.MI.on)g.sacar();g.CAM.yaw=0;const n=g.mkBandido(X+.5,Z+2,{treino:1});let i=0;g.MI.fogo=true;while(!n.morto&&i++<400){S.vida=100;g.quadro(.033)}g.MI.fogo=false;return ['cavalo',i,n.morto>0]");print(r)
        await pg.evaluate(FOTO);await pg.screenshot(path='/tmp/cav.png');print(errs);await b.close()
asyncio.run(main())
