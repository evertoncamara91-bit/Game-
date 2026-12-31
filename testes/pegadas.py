# Pegadas: quem corre marca o chão, o outro vê a mesma pisada no mesmo ponto, e quem entra no meio recebe as que restam. Uso: python3 testes/pegadas.py [foto.png]
import sys,asyncio,os,subprocess,time
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from pt import *
R=[]
def ok(t,c,x=''):R.append(bool(c));print('ok ' if c else 'RUIM',t,'' if c else x)
async def main():
    br=subprocess.Popen(['node',D+'/correio.mjs']);time.sleep(1.5)
    try:
        async with async_playwright() as p:
            A=await abre(p);B=await abre(p);C=await abre(p);a,b,c=A[1],B[1],C[1]
            for q,n in((a,'Everton'),(b,'Zeca'),(c,'Nara')):
                await q.evaluate("n=>{const g=__g;g.ROT.on=0;window.__para=true;g.comeca();g.S.cli={k:'sol',h:9999};g.S.chuva=0;g.S.h=11;g.S.ini=g.S.dia+9;g.S.per={...(g.S.per||g.FICHA()),nome:n};g.JJB.splice(0,9,'ws://localhost:8790');window.gira=(k=3)=>{for(let i=0;i<k;i++)g.quadro(1/30);g.corpoTeste()};window.poe=(x,z,r)=>{const S=g.S;S.mont=false;S.bordo=null;S.cav.x=-190;S.cav.z=-190;Object.assign(S.eu,{x,z,r});g.CAM.yaw=r;gira(4)};gira(4)}",n)
            # um trecho reto de chão mole, sem casa nem pedra no caminho
            x,z=await a.evaluate("""()=>{const g=__g;for(const p of g.praias())for(let k=2;k<9;k++){const x=p[0],z=p[1]-k;let o=1;for(let i=-4;i<20&&o;i++)if(!g.moleP(x+i,z))o=0;if(o)return[x,z]}return[0,0]}""")
            await a.evaluate("([x,z])=>poe(x,z,Math.PI/2)",[x,z]);await b.evaluate("([x,z])=>poe(x-2,z-4,Math.PI/2)",[x,z])
            for q in(a,b):await q.evaluate("__g.entraJJ('polvo99')")
            async def segue(n=8,k=3):
                for _ in range(n):
                    for q in(a,b):await q.evaluate(f"gira({k})")
                    await a.wait_for_timeout(125)
            await a.wait_for_timeout(1500);await segue(10)
            await a.evaluate("()=>{__g.J.y=.3;gira(40);__g.J.y=0;gira(10)}");ok('andar devagar não marca',await a.evaluate("__g.PGL.length")==0)
            await a.evaluate("__g.J.y=1");await segue(26);await a.evaluate("__g.J.y=0");await segue(10)
            L="__g.PGL.filter(p=>!p.sa&&p.t<__g.PGVD).map(p=>[p.x,p.z,p.r,p.l].join()).sort()";m=await a.evaluate(L);o=await b.evaluate(L);ok('correr marca o chão, e só ficam as três últimas',len(m)==3,len(m));ok('o outro vê as mesmas pisadas, no mesmo ponto',m==o,[len(m),len(o),m[:2],o[:2]])
            ok('as outras apagaram de verdade',await a.evaluate("[...__g.pgM.geometry.attributes.ida.array].filter(v=>v>0).length")==3)
            ok('pé direito e esquerdo se alternam',await a.evaluate("__g.PGL.filter(p=>!p.sa).sort((a,b)=>a.o-b.o).every((p,i,L)=>!i||p.l!==L[i-1].l)"))
            await c.evaluate("([x,z])=>{poe(x-3,z-4,Math.PI/2);__g.entraJJ('polvo99')}",[x,z])
            for _ in range(14):
                await c.evaluate("gira(2)");await segue(1)
            n=await c.evaluate(L);ok('quem entra no meio vê as que ainda estão no chão',n==m,[len(n),len(m)])
            if len(sys.argv)>1:
                await a.evaluate("()=>{const g=__g;g.CAM.yaw+=2.5;gira(30)}");await a.evaluate(FOTO.replace("__g.R.render(__g.den?__g.casa:__g.scene,__g.cam)","__g.pinta(.03)"));await a.screenshot(path=sys.argv[1]);await a.evaluate("document.getElementById('foto')?.remove()")
            await a.evaluate("()=>{const g=__g,n=g.PGL.reduce((m,p)=>Math.max(m,p.o),0);g.noCais&&0;const c=g.pierN()[20];poe(c[0],c[1],Math.PI);window.n0=n;g.J.y=1;gira(24);g.J.y=0}");ok('tábua do cais não marca',await a.evaluate("__g.PGL.reduce((m,p)=>Math.max(m,p.o),0)===window.n0"),await a.evaluate("[__g.PGL.length,window.n0]"))
            await a.evaluate("()=>{for(const p of __g.PGL)p.t=__g.PGVD;gira(12)}");ok('some com o tempo',await a.evaluate("__g.PGL.every((p,i)=>__g.pgM.geometry.attributes.ida.array[i]===0)"))
            ok('sem erro',not(A[2]or B[2]or C[2]),A[2]+B[2]+C[2]);print(sum(R),'de',len(R))
    finally:br.kill()
asyncio.run(main())
