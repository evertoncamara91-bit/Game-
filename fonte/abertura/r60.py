import sys,os,shutil;from base import *
O=os.environ.get('SAI','/home/claude/esboco/h');FPS=60
CUT=dict(lapis=(.3,2.7),geral=(.35,2.0),bordada=(.35,1.7),conves=(.6,1.9),vela=(.6,1.9),gavea=(.3,1.6),bala=(.2,1.4),agua=(.6,2.0),mastro=(.6,2.2),naufragio=(1.5,3.3),deriva=(.3,7.2),boca=(.3,1.0),cano=(.1,1.6),proa=(0,1.5),rasante=(.1,1.7),timao=(.2,1.7),popa=(.2,1.5),gurupes=(.1,1.5))
async def main():
    async with async_playwright() as p:
        b,pg=await abre(p)
        for n in sys.argv[1:]:
            d=f'{O}/{n}';shutil.rmtree(d,ignore_errors=True);os.makedirs(d)
            sv=lambda i,u:open(f'{d}/{i:04d}.jpg','wb').write(base64.b64decode(u.split(',')[1]))
            if n=='nasce':
                await pg.evaluate("()=>{const g=__g;g.S.h=12;g.S.chuva=0;g.quadro(.01);return F.at2.pintura()}")
                for i in range(-20,756):
                    u=await pg.evaluate("([k,t])=>{const e=x=>x<=0?0:x>=1?1:x*x*(3-2*x);F.at2.pinta(e((t-.15)/1.2),Math.min(1,Math.max(0,(t-.95)/2.9)));return F.at2.q(1/60,'recuo',k,t)}",[max(0,min(1,i/60/4.6)),i/60])
                    if i>=0:sv(i,u)
            elif n in('pintor','entra'):
                await pg.evaluate("()=>{const g=__g;g.S.h=12;g.S.chuva=0;g.quadro(.01)}")
                fr=sorted(os.listdir(O+'/deriva'))[-1]
                await pg.evaluate("u=>F.tela(u)",'data:image/jpeg;base64,'+base64.b64encode(open(f'{O}/deriva/{fr}','rb').read()).decode())
                q=lambda m,k,t:pg.evaluate("([m,k,t])=>F.at2.q(1/60,m,k,t)",[m,k,t])
                for i in range(20):await q('recuo',0,(i-20)/60)
                if n=='pintor':
                    for i in range(int(float(os.environ.get('SEG','12.6'))*60)):sv(i,await q('recuo',min(1,i/60/4.6),i/60))
                else:
                    for i in range(int(2.1*60)):sv(i,await q('entra',i/60/2.1,i/60))
            elif n=='cais':
                await pg.evaluate("()=>{const g=__g,S=g.S;F.limpa();F.A.g.visible=F.B.g.visible=false;S.h=8.6;g.poeC('sol',99);S.chuva=0;Object.assign(g.CLV,{n:0,r:0,f:0,mo:0});g.aguaU.a.value=1;S.eu.x=6;S.eu.z=246;S.eu.r=Math.PI;const q=F.eu2=g.corpo(g.FICHA({cab:2,ch:0,tp:1,c1:0xe6dcc6,c2:0x7a3d2e,c3:0x3a4a6a}),{},g.MAT);q.g.position.set(6,g.deck(6,246)??1,246);q.g.rotation.y=Math.PI;g.scene.add(q.g);g.AVS.add(q);q.fica=1;q.ato={id:'idle-a',v:1,solto:1};for(let i=0;i<40;i++)g.quadro(1/24)}")
                for i in range(270):sv(i,await pg.evaluate("i=>{const g=__g,S=g.S,t=i/60;F.sim(1000/60/1000);S.h=8.6;S.eu.x=6;S.eu.z=246;S.eu.r=Math.PI;g.quadro(1/60);g.eu.traverse(o=>o.visible=false);g.eu.position.set(6,g.deck(6,246)??1,246);g.scene.fog.far=260;const e=x=>x<=0?0:x>=1?1:x*x*(3-2*x);g.gzA=e((t-.3)/3.2);F.t=t;const k=e(t/4.4);F.cam(F.V(7.1-k*.5,g.eu.position.y+2.75-k*.3,252-k*1.1),F.V(5.6,g.eu.position.y+1.5,236),50,0);return F.pinta(1/60)}",i))
            else:
                await pg.evaluate("n=>F.vai(n)",n);a,z=CUT.get(n,(0,await pg.evaluate("F.at.s")));i=0
                for f in range(int(z*FPS)):
                    if f<a*FPS:await pg.evaluate("()=>{const c=F.at;c.q&&c.q(F.t);F.passo(1/60);c.c(F.t);__g.pinta(1/60)}" if f>a*FPS-4 else "()=>{const c=F.at;c.q&&c.q(F.t);F.passo(1/60)}")
                    else:sv(i,await pg.evaluate("F.q(1/60)"));i+=1
            print(n,len(os.listdir(d)),flush=True)
        await b.close()
asyncio.run(main())
