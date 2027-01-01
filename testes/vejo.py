# O que o OUTRO jogador vê de quem está armado: andar, lado, correr, tiro, golpe, recarga, guardar. Uso: python3 testes/vejo.py
import sys,asyncio,os,subprocess,time
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from pt import *
src=open(D+'/empunho.py').read();INI=src.split('INI="""')[1].split('"""')[0]
R=[]
def ok(t,c,x=''):R.append(bool(c));print('ok ' if c else 'RUIM',t,x)
E_="""o=>{const a=o.av,q=a.arQ;return{r:o.g.rotation.y,x:o.g.position.x,z:o.g.position.z,ar:!!(a.ar&&a.ar.w>.5),cano:q?2*(q[1]*q[2]-q[3]*q[0]):0,pt:q?[2*(q[0]*q[1]-q[3]*q[2]),1-2*(q[0]*q[0]+q[2]*q[2]),2*(q[1]*q[2]+q[3]*q[0])]:0,co:a.ar?a.ar.co:0,g:a.ar?a.ar.g:0,pe:a.ar?a.ar.pe:0}}"""
async def main():
    br=subprocess.Popen(['node',D+'/correio.mjs']);time.sleep(1.5)
    try:
        async with async_playwright() as p:
            A=await abre(p);B=await abre(p);a,b=A[1],B[1]
            for q,n in((a,'Everton'),(b,'Zeca')):await q.evaluate(INI,n);await q.evaluate("()=>{__g.JJB.splice(0,9,'ws://localhost:8790')}")
            await a.evaluate("()=>{__g.entraJJ('Polvo 77')}");await a.wait_for_timeout(1500);await b.evaluate("()=>{__g.entraJJ('polvo77')}");await b.wait_for_timeout(2500)
            await b.evaluate("()=>{lugar();__g.S.eu.x=-17;__g.S.eu.z=147;q(3)}")
            for _ in range(60):
                await a.evaluate("q(2,.05)")
                if await b.evaluate("()=>{q(2,.05);const p=[...__g.JPS.values()][0];return !!(p&&p.o&&p.o.av)}"):break
                await a.wait_for_timeout(100)
            async def anda(n):
                L=[]
                for _ in range(n):
                    await a.evaluate("q(2,.05)");await b.evaluate("q(2,.05)");await a.wait_for_timeout(60)
                    L.append((await a.evaluate("()=>("+E_+")(__g.EU)"),await b.evaluate("()=>{const p=[...__g.JPS.values()][0],o=p.o,r=("+E_+")(o);r.id=p.e&&p.e.a;r.gs=p.gs||0;r.re=p.gg?p.gg[3]:-1;r.rec=p.e&&p.e.g?p.e.g[3]:-1;r.w=p.e&&p.e.w;return r}")))
                return L
            async def poe(k,x=0,y=0,yaw=2.2):
                await a.evaluate("([k,x,y,w])=>{lugar();arma(k);__g.CAM.yaw=w;q(10);__g.J.x=x;__g.J.y=y}",[k,x,y,yaw])
            dif=lambda u,v:abs((u-v+3.14159)%6.28318-3.14159)
            for nome,x,y,w in(('parado mirando',0,0,2.2),('andando mirando',0,.6,2.2),('de lado',.6,0,2.2+1.5708),('para trás',0,-.6,2.2),('correndo',0,1,2.2)):
                await poe('carabina',x,y,w);L=await anda(14);u,v=L[-1];ok('vê '+nome,v['ar'] and dif(u['r'],v['r'])<.25 and abs(u['cano']-v['cano'])<.2 and dif(u['pe'],v['pe'])<(.75 if nome=='parado mirando' else .3) and abs(u['g']-v['g'])<.3,[round(z,2) for z in(u['r'],v['r'],u['cano'],v['cano'],u['pe'],v['pe'])])
            await poe('carabina');await anda(10);await a.evaluate("()=>{__g.MI.cd=0;__g.atiraJ()}");m=0
            for _ in range(12):
                await a.evaluate("q(1,.016)");await a.wait_for_timeout(25);m=max(m,await b.evaluate("()=>{let m=0;for(let i=0;i<4;i++){q(1,.016);m=Math.max(m,[...__g.JPS.values()][0].o.av.ar.co)}return m}"))
            ok('vê o coice do tiro',m>.3,round(m,2))
            await a.evaluate("()=>{__g.S.arm.p.carabina=0;dispatchEvent(new KeyboardEvent('keydown',{code:'KeyR'}));dispatchEvent(new KeyboardEvent('keyup',{code:'KeyR'}))}");L=await anda(45);ok('vê recarregar',max(v['rec'] for _,v in L)>.3,[max(v['rec'] for _,v in L)])
            # costas e cintura (01/01/2027): uma longa e as pistolas a mais aparecem para o outro, e somem quando vão para a mão
            V="()=>[...__g.JPS.values()][0].vm.map(m=>[m.parent===[...__g.JPS.values()][0].o.b?'t':'q',...m.position.toArray().map(v=>+v.toFixed(2))].join())"
            await a.evaluate("()=>{lugar();const g=__g,S=g.S;if(g.MI.on)g.guarda();S.arm.tem=['revolver','precisao','faca'];S.arm.moc=[];S.arm.np=3;S.arm.sel='precisao'}");await anda(25);v=await b.evaluate(V);c=await a.evaluate("()=>__g.PISX.filter(m=>m.visible).length");ok('vê a longa, a faca e as pistolas guardadas',len(v)==4 and c==1,v)
            await a.evaluate("()=>{__g.sacar()}");await anda(25);w=await b.evaluate(V);ok('a longa sai das costas ao ir para a mão',len(w)==3,w);await a.evaluate("()=>{__g.guarda()}");await anda(20)
            for k in('espada','machadob'):
                await poe(k);await anda(10);await a.evaluate("()=>{__g.MI.cd=0;__g.golpe()}");L=await anda(14);ok('vê o golpe de '+k,max(v['gs'] for _,v in L)>.3,round(max(v['gs'] for _,v in L),2))
            await a.evaluate("()=>{__g.guarda()}");L=await anda(12);ok('vê guardar a arma',L[-1][1]['w']=='',L[-1][1]['w'])
            for nome,x,y in(('andando sem arma',0,.3),('correndo sem arma',0,1)):
                await a.evaluate("([x,y])=>{lugar();__g.J.x=x;__g.J.y=y}",[x,y]);L=await anda(12);u,v=L[-1];ok('vê '+nome,v['id']==('walk' if y<1 else 'run') and dif(u['r'],v['r'])<.25,v['id'])
            ok('sem erro',not A[2] and not B[2],A[2]+B[2]);await A[0].close();await B[0].close()
    finally:br.kill()
    print(sum(R),'de',len(R))
asyncio.run(main())
