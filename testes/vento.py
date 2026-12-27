import sys,asyncio;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from pt import *
# velas (abrem ao subir ou suspender, recolhem ao atracar ou descer), vento, maré e correnteza
async def main():
    async with async_playwright() as p:
        b,pg,errs=await abre(p);L=[]
        async def ev(js): return await pg.evaluate("async()=>{const g=__g,S=g.S,N=S.nav,q=(n,d=1/30)=>{for(let i=0;i<n;i++)g.quadro(d)},esp=n=>new Promise(r=>setTimeout(r,n)),lar=()=>g.VELA.map(m=>m.scale.y.toFixed(2)).join(' ');window.__para=true;"+js+"}")
        async def foto(): await pg.evaluate(FOTO);await pg.wait_for_timeout(120);await pg.screenshot(path='/tmp/v.png');L.append(Image.open('/tmp/v.png').convert('RGB').copy())
        await ev("g.comeca();S.h=10;S.eu.x=6;S.eu.z=258;q(20)");print('em terra, recolhidas',await ev("return lar()"))
        await ev("S.bordo={x:-2.2,z:-2.3,r:0,l:0};q(90)");print('a bordo, abertas',await ev("return lar()"))
        await ev("S.bordo.l=1;g.CAM.d=34;g.CAM.pit=.36;g.CAM.yaw=N.r;q(60)");await foto()
        print('no mar',await ev("g.J.y=1;q(420);return [N.x|0,N.z|0,g.NAU.v.toFixed(1),lar()]"));await foto()
        print('soltou o guia no mar aberto',await ev("Object.assign(N,{x:-40,z:340});g.J.y=1;q(60);g.J.y=0;q(300);const z=[N.x,N.z];q(150);return [g.NAU.v.toFixed(2),lar(),'deslizou em 5 s',Math.hypot(N.x-z[0],N.z-z[1]).toFixed(2)]"));await foto()
        print('voltou ao cais',await ev("Object.assign(N,{x:6,z:270,r:Math.PI/2});g.NAU.vj=1;g.NAU.v=0;q(150);return [lar(),document.querySelector('#aviso').textContent,!!g.saida()]"));await foto()
        print('suspendeu',await ev("g.J.y=1;q(100);g.J.y=0;return lar()"))
        print('desceu',await ev("q(60);S.bordo=null;S.eu.x=6;S.eu.z=258;q(120);return lar()"))
        print('velocidade por angulo do vento',await ev("S.bordo={x:0,z:-8.24,r:0,l:1};const o=[];for(const h of [2,9,17])for(const d of [0,1.05,1.57,2.3,3.14]){S.dia=3;S.h=h;q(1);for(let i=0;i<200;i++)g.quadro(.05);const a=g.VTO.a+d;let m=0;for(let i=0;i<200;i++){Object.assign(N,{x:-40,z:360,r:a});g.CAM.yaw=a;g.J.y=1;g.quadro(1/30)}o.push(h+'h vento '+g.VTO.f.toFixed(2)+' angulo '+Math.round(d*57)+': '+g.NAU.v.toFixed(1))}g.J.y=0;return o.join('\\n')"))
        print('mare e correnteza em um dia',await ev("const o=[];for(let h=0;h<25;h+=3){S.dia=4;S.h=h%24;for(let i=0;i<150;i++)g.quadro(.05);o.push(h+'h mare '+g.MR.n.toFixed(2)+' baia '+g.corre(-40,340).map(v=>v.toFixed(2))+' rio '+g.corre(g.rioX?g.rioX(120):0,120).map(v=>v.toFixed(2))+' onda '+g.aguaU.a.value.toFixed(2))}return o.join('\\n')"))
        w,h=L[0].size;o=Image.new('RGB',(w*2,h*2));[o.paste(m,(i%2*w,i//2*h)) for i,m in enumerate(L)];o.save('/tmp/vento.jpg',quality=88);print('erros',errs);await b.close()
asyncio.run(main())
