import asyncio,sys;sys.argv=[sys.argv[0]]+sys.argv[1:];sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from pt import *
async def main():
    async with async_playwright() as p:
        b,pg,errs=await abre(p);L=[]
        async def ev(js): return await pg.evaluate("async()=>{const g=__g,S=g.S,q=(n,d=.033)=>{for(let i=0;i<n;i++)g.quadro(d)},esp=n=>new Promise(r=>setTimeout(r,n));window.__para=true;"+js+"}")
        async def foto(nome):
            await pg.evaluate(FOTO);await pg.screenshot(path='/tmp/x.png');L.append(Image.open('/tmp/x.png').convert('RGB'))
        await ev("g.comeca();S.eu.x=-1;S.eu.z=196;S.h=9;S.fome=S.sede=95;g.CAM.tq=1e12;q(5)")
        # anda de verdade: do começo até a ponta do cais
        r=await ev("""const alvo=[[2,200],[5.5,222],[6,240],[6,263]];const L=[];for(const [x,z] of alvo){let n=0;while(Math.hypot(S.eu.x-x,S.eu.z-z)>1.2&&n++<900){g.CAM.yaw=Math.atan2(x-S.eu.x,z-S.eu.z);g.J.y=1;q(1)}L.push([S.eu.x.toFixed(1),S.eu.z.toFixed(1),n])}g.J.y=0;q(20);return [L,g.atual&&g.atual.t,S.meta]""");print('andou',r)
        r=await ev("g.segura=true;q(20);g.segura=false;await esp(1500);q(20);return [S.bordo,S.meta,g.atual&&g.atual.t]");print('bordo',r);await ev("g.CAM.yaw=1.2;g.CAM.d=13;g.CAM.pit=.4;q(40)");await foto('conves')
        # anda no convés até o timão: escada
        r=await ev("""const L=[];const ir=(x,z)=>{let n=0;while(Math.hypot(S.bordo.x-x,S.bordo.z-z)>.35&&n++<400){g.CAM.yaw=Math.atan2(x-S.bordo.x,z-S.bordo.z)+S.nav.r;g.J.y=.8;q(1)}L.push([S.bordo.x.toFixed(2),S.bordo.z.toFixed(2),g.hN(S.bordo.x,S.bordo.z),n])};ir(0,3.2);ir(0,9);ir(2.1,-2.8);ir(2.1,-6);ir(.9,-8);g.J.y=0;q(15);return [L,g.atual&&g.atual.t]""");print('convés',r)
        r=await ev("g.segura=true;q(12);g.segura=false;q(30);return [S.bordo,document.body.className,g.atual&&g.atual.t,S.meta]");print('timao',r);await foto('timao')
        r=await ev("""g.CAM.tq=0;let n=0;const T=[];const ir=(x,z,d=14,m=1800)=>{let n=0;while(Math.hypot(S.nav.x-x,S.nav.z-z)>d&&n++<m){g.CAM.yaw=Math.atan2(x-S.nav.x,z-S.nav.z);g.rumo(g.CAM.yaw);q(1)}T.push([S.nav.x|0,S.nav.z|0,(n*.033).toFixed(1)+'s','v',g.NAU.v.toFixed(1)])};ir(40,290);window.__ir=ir;window.__T=T;return T""");print('navega',r);await ev("g.CAM.yaw=S.nav.r+.5;g.CAM.d=44;g.CAM.pit=.3;g.CAM.tq=1e12;q(12)");await foto('vela')
        await ev("g.CAM.yaw=S.nav.r+1.4;g.CAM.d=32;g.CAM.pit=.25;q(3);g.J.y=0;document.getElementById('arma').click();await esp(400);q(14)");await foto('canhao')
        r=await ev("await esp(1500);q(60);g.J.y=0;g.CAM.tq=0;__T.length=0;__ir(34,336,8);g.J.y=0;q(160);return [__T,g.NAU.v,g.atual&&g.atual.t,S.meta,S.din]");print('ilha',r);await ev("g.CAM.yaw=S.nav.r-.6;g.CAM.d=40;g.CAM.pit=.35;g.CAM.tq=1e12;q(20)");await foto('ilha')
        r=await ev("g.segura=true;q(20);g.segura=false;await esp(1500);q(20);return [S.bordo,S.eu,g.alt(S.eu.x,S.eu.z)]");print('desceu',r)
        r=await ev("""const [x,z]=g.BAU;let n=0;while(Math.hypot(S.eu.x-x,S.eu.z-z)>1.9&&n++<900){g.CAM.yaw=Math.atan2(x-S.eu.x,z-S.eu.z);g.J.y=1;q(1)}g.J.y=0;q(10);return [n,g.atual&&g.atual.t]""");print('bau',r);await ev("g.CAM.yaw=2.6;g.CAM.d=15;g.CAM.pit=.35;g.CAM.tq=1e12;q(25)");await foto('bau')
        r=await ev("g.segura=true;q(50);g.segura=false;q(20);return [S.fez.bau,S.din,S.meta]");print('abriu',r)
        r=await ev("""const N=S.nav;let n=0;while(!(g.atual&&/bordo/.test(g.atual.t))&&n++<900){g.CAM.yaw=Math.atan2(N.x-S.eu.x,N.z-S.eu.z);g.J.y=1;q(1)}g.J.y=0;const a=g.atual&&g.atual.t;g.segura=true;q(20);g.segura=false;await esp(1500);q(10);g.timaoOn();q(10);return [n,a,S.bordo]""");print('volta a bordo',r)
        # rio acima
        r=await ev("__T.length=0;g.CAM.tq=0;__ir(80,300,12);__ir(62,262,10);const R=z=>86+24*Math.sin(z/48)+9*Math.sin(z/19);for(let z=240;z>=20;z-=10)__ir(R(z),z,7,500);return __T");print('rio',r[:4],r[-5:]);await ev("g.solta();g.CAM.yaw=S.nav.r+.4;g.CAM.d=36;g.CAM.pit=.4;g.CAM.tq=1e12;q(20)");await foto('rio')
        await ev("S.nav.x=6;S.nav.z=270;S.nav.r=Math.PI/2;g.NAU.v=0;S.h=20.5;g.CAM.yaw=2.7;g.CAM.d=50;g.CAM.pit=.3;q(90)");await foto('noite')
        w,h=L[0].size;o=Image.new('RGB',(w*2,h*((len(L)+1)//2)))
        for i,m in enumerate(L):o.paste(m,(i%2*w,i//2*h))
        o.thumbnail((2200,2600));o.save('/tmp/nav.jpg',quality=88);print(errs);await b.close()
asyncio.run(main())
