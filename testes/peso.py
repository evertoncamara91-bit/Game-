import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from pt import *
async def main():
    async with async_playwright() as p:
        b,pg,errs=await abre(p)
        print(await pg.evaluate("""()=>{const g=__g,S=g.S,o={};window.__para=true;g.comeca();S.h=10;const m=(n,x,z,y,d=15)=>{S.eu.x=x;S.eu.z=z;g.CAM.yaw=y;g.CAM.d=d;g.CAM.pit=.4;g.CAM.tq=1e12;for(let i=0;i<30;i++)g.quadro(.03);g.R.render(g.scene,g.cam);const r=g.R.info.render;o[n]=[r.calls,r.triangles];const t=performance.now();for(let i=0;i<60;i++)g.quadro(.016);o[n].push(((performance.now()-t)/60).toFixed(2)+'ms conta')};m('rancho',0,6,3.14);m('rancho sul',-20,60,3.14);m('vila',2,190,0);m('vila2',0,215,3.1);m('cais',6,250,3.1);m('cais mar',6,250,0);S.bordo={x:0,z:-8.2,r:0,l:1};m('navio',6,250,1.57,34);return JSON.stringify(o)}"""))
        await b.close()
asyncio.run(main())
