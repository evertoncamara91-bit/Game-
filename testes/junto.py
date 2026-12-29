# Jogar junto: dois jogadores de verdade na mesma sala, por um correio local. Uso: python3 testes/junto.py [foto.jpg]
import sys,asyncio,os,subprocess,time
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from pt import *
R=[]
def ok(t,c,x=''):R.append((t,bool(c)));print('ok ' if c else 'RUIM',t,x)
async def main():
    br=subprocess.Popen(['node',D+'/correio.mjs']);time.sleep(1.5)
    try:
        async with async_playwright() as p:
            A=await abre(p);B=await abre(p);C=await abre(p);a,b,c=A[1],B[1],C[1]
            for q,n in((a,'Everton'),(b,'<b>Zeca</b>'),(c,'Intruso')):
                await q.evaluate("n=>{const g=__g;window.__para=true;g.comeca();g.S.per={...(g.S.per||{bb:5,cc:0x2b1c14}),nome:n};g.S.cli={k:'sol',h:9999};g.S.chuva=0;window.gira=(k=3)=>{for(let i=0;i<k;i++)g.quadro(1/30);g.corpoTeste()};window.gira(4)}",n)
                await q.evaluate("()=>{__g.JJB.splice(0,9,'ws://localhost:8790')}")
            await a.evaluate("()=>{__g.S.h=15.5;__g.entraJJ('Polvo 77')}");await a.wait_for_timeout(1500)
            ok('entra na sala',await a.evaluate("__g.JJ.sala==='polvo77'&&__g.JJ.ws.some(w=>w.ok)"))
            await b.evaluate("()=>{__g.S.h=3;__g.entraJJ('polvo77')}");await c.evaluate("()=>{__g.entraJJ('outrasala')}");await b.wait_for_timeout(2500)
            for q in(a,b):await q.evaluate("gira()")
            ok('um vê o outro',await a.evaluate("__g.JPS.size")==1 and await b.evaluate("__g.JPS.size")==1)
            ok('outra sala não vê',await c.evaluate("__g.JPS.size")==0)
            ok('nome chega limpo',await a.evaluate("[...__g.JPS.values()][0].nome")=='bZeca/b')
            ok('quem chega pega a hora do dia',abs(await b.evaluate("__g.S.h")-15.5)<.3 and abs(await a.evaluate("__g.S.h")-15.5)<.3)
            # lado a lado na praia
            await a.evaluate("()=>{const S=__g.S;[S.eu.x,S.eu.z]=__g.praias()[40];S.eu.r=Math.PI;__g.CAM.yaw=Math.PI;gira(6)}");
            async def segue(n=8,ps=120):
                for _ in range(n):
                    for q in(a,b):await q.evaluate("gira(2)")
                    await a.wait_for_timeout(ps)
            await segue();await b.evaluate("()=>{__g.vaiJP([...__g.JPS.values()][0])}")
            await b.wait_for_timeout(1500);await segue()
            d="(()=>{const o=[...__g.JPS.values()][0].o;return Math.hypot(o.g.position.x-__g.S.eu.x,o.g.position.z-__g.S.eu.z)})()"
            ok('ir até o amigo',await b.evaluate(d)<3.5,await b.evaluate(d))
            x="(()=>{const S=__g.S,e=__g.eu.position;return [e.x,e.y,e.z]})()";o="(()=>{const o=[...__g.JPS.values()][0].o.g.position;return [o.x,o.y,o.z]})()"
            pa,pb=await a.evaluate(x),await b.evaluate(o);ok('lugar igual nas duas telas',max(abs(i-j) for i,j in zip(pa,pb))<.08,[pa,pb])
            await b.evaluate("()=>{const g=__g,P=[...g.JPS.values()][0];g.CAM.yaw=Math.atan2(P.x-g.S.eu.x,P.z-g.S.eu.z);g.CAM.d=6;gira(25)}");await segue(2)
            async def foto(n):
                await b.evaluate("__g.pinta(.03)");f=f'/tmp/jj{n}.png';await b.evaluate(FOTO.replace("__g.R.render(__g.den?__g.casa:__g.scene,__g.cam)","__g.pinta(.03)"));await b.screenshot(path=f);return Image.open(f).convert('RGB')
            F=[await foto(0)]
            ok('nome aparece perto',await b.evaluate("[...document.querySelectorAll('#nomesj b')].some(e=>!e.hidden&&e.textContent==='Everton')"))
            # anda: o movimento e o lugar acompanham
            for i in range(14):
                await a.evaluate("()=>{window.onkeydown;dispatchEvent(new KeyboardEvent('keydown',{code:'KeyW'}));gira(4)}");await b.evaluate("gira(2)");await a.wait_for_timeout(110)
            ida=await b.evaluate("[...__g.JPS.values()][0].e.a");ok('anda com o movimento certo',ida and any(k in ida for k in('walk','run','jog')),ida)
            await a.evaluate("dispatchEvent(new KeyboardEvent('keyup',{code:'KeyW'}))");await segue(10)
            pa,pb=await a.evaluate(x),await b.evaluate(o);ok('parou no mesmo lugar',max(abs(i-j) for i,j in zip(pa,pb))<.1,[pa,pb])
            # cavalo
            await a.evaluate("()=>{const S=__g.S;S.cav.x=S.eu.x;S.cav.z=S.eu.z;S.cav.r=S.eu.r;S.mont=true;gira(6)}");await segue();ok('a cavalo',await b.evaluate("(()=>{const p=[...__g.JPS.values()][0];return p.cv&&p.cv.g.visible&&p.o.mm===1})()"));F.append(await foto(1))
            await a.evaluate("()=>{__g.S.mont=false;gira(4)}");await segue();ok('apeou',await b.evaluate("(()=>{const p=[...__g.JPS.values()][0];return !p.cv.g.visible&&!p.o.mm})()"))
            # cada embarcação
            for k in('bote','barco','caravela','medio','nau','explora','combate'):
                await a.evaluate("k=>{const g=__g,S=g.S;S.bordo=null;S.fr.l=[Object.assign(g.novaNau(k),{st:'mar'})];S.fr.at=0;Object.assign(S.nav,{x:40,z:330,r:1});S.bordo={x:0,z:g.CLS[k].lz+.7,r:0};g.vesteN&&g.vesteN(k);gira(6)}",k)
                await b.evaluate("()=>{const g=__g,S=g.S;S.bordo=null;S.eu.x=40;S.eu.z=300}");await segue(7)
                v=await b.evaluate("k=>{const p=[...__g.JPS.values()][0],N=p.nv&&p.nv.position;return N?[p.nv.visible&&p.cs[k].g.visible,Math.hypot(N.x-40,N.z-330),p.o.g.position.distanceTo(N),p.er||0]:0}",k);ok('embarcação '+k,v and v[0] and v[1]<4 and v[2]<16 and not v[3],v)
                if k in('bote','medio'):
                    await b.evaluate("k=>{const g=__g,c=g.cam;const p=[...g.JPS.values()][0].nv.position,d=k==='bote'?7:28;c.position.set(p.x-d,p.y+d*.45,p.z-d*.6);c.lookAt(p.x,p.y+(k==='bote'?.8:6),p.z);c.updateMatrixWorld()}",k);F.append(await foto(2 if k=='bote' else 3))
            await a.evaluate("()=>{__g.S.bordo=null;__g.S.fr.at=-1;gira(3)}");await segue();ok('desceu do navio',await b.evaluate("![...__g.JPS.values()][0].nv.visible"))
            # recado estragado não derruba
            await a.evaluate("()=>{const w=__g.JJ.ws[0];w.manda(new Uint8Array([0x30,4,0,1,65,9]))}");await segue(2);ok('recado estranho é ignorado',await b.evaluate("__g.JJ.ws[0].ok"))
            # tela
            await b.evaluate("__g.abreJJ()");await b.wait_for_timeout(200);ok('tela mostra quem está',await b.evaluate("/Everton/.test(__g.cxJJ.textContent)&&/polvo77/.test(__g.cxJJ.textContent)"));F.append(await foto(4))
            # queda da conexão
            await a.evaluate("__g.JJ.ws[0].u.close()");await a.wait_for_timeout(3500);ok('volta sozinho quando a internet cai',await a.evaluate("__g.JJ.ws[0].ok"))
            await a.evaluate("__g.saiJJ()");await b.wait_for_timeout(1200);ok('quem sai some',await b.evaluate("__g.JPS.size")==0);await b.evaluate("()=>{__g.abreJJ();__g.saiJJ();__g.abreJJ()}");F.append(await foto(5))
            ok('sem erro',not(A[2]or B[2]or C[2]),(A[2]+B[2]+C[2])[:3])
            if len(sys.argv)>1:
                w,h=F[0].size;o=Image.new('RGB',(w*2,h*3));[o.paste(m,(i%2*w,i//2*h)) for i,m in enumerate(F)];o.thumbnail((1700,1300));o.save(sys.argv[1],quality=85)
    finally:br.kill()
    print(sum(c for _,c in R),'de',len(R),[t for t,c in R if not c])
asyncio.run(main())
