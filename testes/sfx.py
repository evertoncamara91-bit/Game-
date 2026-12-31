# Gravações no lugar dos apitos: abrem, tocam na hora certa, na altura certa, e o outro jogador ouve. Uso: python3 testes/sfx.py
import sys,asyncio,os,subprocess,time
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from pt import *
R=[]
def ok(t,c,x=''):R.append(bool(c));print('ok ' if c else 'RUIM',t,'' if c else x)
async def main():
    br=subprocess.Popen(['node',D+'/correio.mjs']);time.sleep(1.5)
    try:
        async with async_playwright() as p:
            A=await abre(p);B=await abre(p);a,b=A[1],B[1]
            for q,n in((a,'Everton'),(b,'Zeca')):
                await q.evaluate("n=>{const g=__g;g.ROT.on=0;window.__para=true;g.comeca();g.S.cli={k:'sol',h:9999};g.S.chuva=0;g.S.h=11;g.S.ini=g.S.dia+9;g.S.gado.length=0;g.S.per={...(g.S.per||g.FICHA()),nome:n};g.JJB.splice(0,9,'ws://localhost:8790');window.gira=(k=3)=>{for(let i=0;i<k;i++)g.quadro(1/30)};window.limpa=()=>g.sfx.u=[];window.ouviu=()=>g.sfx.u||[];gira(3)}",n)
                await q.mouse.click(5,300);await q.evaluate("__g.sdA.ac&&__g.sdA.ac.resume()")
            await a.evaluate("gira(2)");await a.wait_for_timeout(2500)
            for _ in range(60):
                for q in(a,b):await q.evaluate("gira(3)")
                await a.wait_for_timeout(40)
            r=await a.evaluate("()=>{const g=__g;return[g.sdA.ac.state,Object.keys(g.sxTx||{}).length,Object.keys(g.sxTx).filter(k=>!(g.SXV[k]>0)),Object.keys(g.SXV).filter(k=>!g.sxTx[k]),Object.keys(g.SXD).filter(k=>g.SXD[k].length!==g.sxTx[k].length),Object.keys(g.SXD).length]}");ok('todas as gravações têm volume e abrem',r[0]=='running' and r[1]>90 and not r[2] and not r[3] and not r[4] and r[5]>84,r)
            r=await a.evaluate("()=>[__g.pisoS(6,240,0),__g.pisoS(-36,194,0),__g.pisoS(0,0,1),__g.pisoS(0,200,0)]");ok('cada chão tem o seu passo',r[1]=='passo_pedra' and r[2]=='passo_madeira' and r[3]=='passo_pedra',r)
            await a.evaluate("()=>{const g=__g;Object.assign(g.S.eu,{x:0,z:200});gira(2);limpa();g.J.y=.6;for(let i=0;i<60;i++)g.quadro(1/30);g.J.y=0}");r=await a.evaluate("ouviu()");ok('andar faz barulho de passo',sum('passo' in k for k in r)>=1,r)
            async def som(js,k):
                await a.wait_for_timeout(150);r=await a.evaluate("()=>{limpa();const g=__g,S=g.S;"+js+";return ouviu()}");ok('toca '+k,k in r,r)
            await som("g.silvo(1)",'silvo');await som("g.silvo(.62)",'silvo2');await som("g.tiroL('revolver',S.eu.x+20,S.eu.z)",'revolver');await som("g.tiroL('carabina',S.eu.x+120,S.eu.z)",'tirolonge')
            await som("S.h=6;g.levaTiro?g.levaTiro(3,{x:0,z:0}):g.sfx('dor')",'dor')
            # altura: o tiro bem acima do passo, e nada estoura
            r=await a.evaluate("""async()=>{const g=__g,C=g.sdA.ac,an=C.createAnalyser();an.fftSize=2048;g.sdA.e.connect(an);const u=new Float32Array(2048),mede=async(f,ms)=>{f();let m=0,t=performance.now();while(performance.now()-t<ms){an.getFloatTimeDomainData(u);for(const v of u)m=Math.max(m,Math.abs(v));await new Promise(r=>setTimeout(r,15))}await new Promise(r=>setTimeout(r,500));return m};for(const k in g.SXC)if(g.SXC[k])g.SXC[k].q.gain.cancelScheduledValues(0),g.SXC[k].q.gain.value=0;for(const k of 'vzamqc')if(g.AMB)g.AMB[k].gain.cancelScheduledValues(0),g.AMB[k].gain.value=0;await new Promise(r=>setTimeout(r,4500));const o={};o.nada=await mede(()=>{},300);for(const k of['passo_pedra','roupa','soco','carabina','trovao'])o[k]=await mede(()=>g.sfx(k),k==='trovao'?2500:400);o.muito=await mede(()=>{for(const k of['carabina','sniper','barril','mastro','trovao','fortecai'])g.sfx(k)},700);return o}""");print('   altura',{k:round(v,2) for k,v in r.items()});ok('tiro mais alto que passo, sem estourar',r['carabina']>r['passo_pedra']*2 and r['muito']<1.3,r)
            for q in(a,b):await q.evaluate("__g.entraJJ('polvo77')")
            await a.evaluate("()=>{Object.assign(__g.S.eu,{x:0,z:200})}");await b.evaluate("()=>{Object.assign(__g.S.eu,{x:4,z:203})}")
            for _ in range(16):
                for q in(a,b):await q.evaluate("gira(3)")
                await a.wait_for_timeout(125)
            await b.evaluate("limpa()");await a.evaluate("__g.sfxJ('machado',1)");await b.wait_for_timeout(500);r=await b.evaluate("ouviu()");ok('o amigo perto ouve o machado','machado' in r,r)
            await b.evaluate("limpa()");await a.evaluate("__g.J.y=1")
            for _ in range(14):
                for q in(a,b):await q.evaluate("gira(3)")
                await a.wait_for_timeout(125)
            await a.evaluate("__g.J.y=0");r=await b.evaluate("ouviu()");ok('o amigo ouve os meus passos',any('passo' in k for k in r),r)
            ok('sem erro',not A[2] and not B[2],[A[2][:3],B[2][:3]])
    finally:br.kill()
    print(sum(R),'de',len(R))
asyncio.run(main())
