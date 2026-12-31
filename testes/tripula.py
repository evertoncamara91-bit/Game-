# Tripulação e avaria: água por furo, furo tapado um a um, mastro erguido no mar, âncora, marujos trabalhando, e o amigo vendo tudo. Uso: python3 testes/tripula.py
import sys,asyncio,os,subprocess,time
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from pt import *
import re
PRE=re.search(r'PRE="""(.*?)"""',open(D+'/navios.py').read(),re.S)[1]
R=[]
def ok(t,c,x=''):R.append(bool(c));print('ok ' if c else 'RUIM',t,'' if c else x)
async def main():
    br=subprocess.Popen(['node',D+'/correio.mjs']);time.sleep(1.5)
    try:
        async with async_playwright() as p:
            A=await abre(p);B=await abre(p);a,b=A[1],B[1];await a.evaluate(PRE,'Everton');await b.evaluate(PRE,'Zeca')
            e=lambda pg,j,*x:pg.evaluate("k=>{const g=__g,S=g.S;"+j+"}",*x)
            for n,alvo in ((1,360),(3,120),(6,60)):
                r=await e(a,"const A=usa('medio');A.c=95;A.fu=[];for(let i=0;i<k;i++)A.fu.push([i%2?1:-1,-.6,i-3,.9,0]);A.a=0;q(300);return 1000/A.a",n);ok(f'{n} furo(s) enche em perto de {alvo} s',abs(r-alvo)<alvo*.12,r)
            r=await e(a,"const A=usa('medio');A.c=95;A.fu=[[1,2.6,0,.9,0]];q(200);return g.vazaA(A,g.NAU.F,g.C)");ok('furo alto não bebe água',r==0,r)
            r=await e(a,"const A=usa('medio');A.c=0;A.a=0;for(let i=0;i<30*26&&A.st!=='fundo';i++)g.quadro(1/30);return A.st");ok('casco zerado afunda o jogador',r=='fundo',r)
            await a.wait_for_timeout(2600)
            for k in('bote','barco','caravela','medio','nau','explora','combate','corvo','carrasco'):
                r=await e(a,"const A=usa(k);S.inv.madeira=20;A.c=60;q(3);const L=g.furosA(A);let n=0;for(const f of L){if(!g.C.senta){S.bordo.x=f[0]*g.C.ox*.6;S.bordo.z=Math.max(g.C.z0,Math.min(g.C.z1,f[2]))}q(1);const x=g.acoesBd([]).find(x=>/Tapar/.test(x.t));if(x){x.f();n++}}q(3);return[L.length,n,g.furosA(A).length,A.c]",k);ok(k+': tapa todos os furos',r[0]>1 and r[1]==r[0] and r[2]==0 and r[3]<=80,r)
            r=await e(a,"usa('medio');const A=g.nauA();A.fu=[[1,0,1,.9,0]];S.bordo.l=1;g.avT2('casco');const n0=!!g.furoP();S.bordo.l=0;S.bordo.x=1.5;S.bordo.z=1;q(2);g.avT2('casco');q(100);return[n0,g.furosA(A).length]");ok('botão do furo: só ao lado dele, em 2,4 s',r==[False,0],r)
            r=await e(a,"const A=usa('nau');S.inv.madeira=9;S.inv.corda=9;A.m[0]=0;q(150);S.bordo.x=0;S.bordo.z=g.C.mz[0]-.9;g.NAU.v=0;q(2);const x=g.acoesBd([]).find(x=>/Erguer/.test(x.t));x&&x.f();q(5);return[!!x,A.m[0],g.C.MT[0].visible]");ok('mastro caído volta de pé no mar',r==[True,35,True],r)
            r=await e(a,"const A=usa('medio');S.inv.madeira=0;S.trp={c:1,a:1,p:2};S.luneta=1;A.c=95;A.fu=[[1,-.2,1,.9,0]];A.a=30;q(420);const o=g.C0MJ.mj;return[A.tr,A.a,o.map(m=>m.rem.e.a).join(),o.some(m=>m.py>8)]");ok('balde, martelo e vigia no mastro',r[0][:1]=='b' and 'm' in r[0] and 'V' in r[0] and r[1]<30 and 'shovel-dig' in r[2] and 'fixing-kneeling' in r[2] and r[3],r)
            r=await e(a,"const A=g.nauA();S.inv.madeira=4;q(30*8);return[g.furosA(A).length,S.inv.madeira]");ok('o apoio tapa o furo com madeira',r==[0,3],r)
            r=await e(a,"const A=usa('medio',-20,360,0);g.NAU.v=9;g.ancora(1);const z=S.nav.z;q(150);const v=g.NAU.v,d=S.nav.z-z,c=A.c;S.bordo.l=1;g.rumo(0);q(120);const w=g.NAU.v;g.solta();g.ancora(0);S.bordo.l=1;g.rumo(S.nav.r);q(150);const u=g.NAU.v;g.solta();return[v,d,c,w,u]");ok('âncora prende de tranco, segura e solta',r[0]<.05 and r[1]<9 and r[2]<100 and r[3]<.2 and r[4]>2,r)
            # dois jogadores
            for pg in(a,b):await pg.evaluate("()=>{window.__para=true;__g.entraJJ('tripula77')}")
            async def segue(n=8):
                for _ in range(n):
                    for pg in(a,b):await pg.evaluate("()=>{for(let i=0;i<6;i++)__g.quadro(1/30)}")
                    await a.wait_for_timeout(180)
            await segue(22);await a.evaluate("()=>{const p=[...__g.JPS.values()][0];__g.pedeAm(p)}");await segue(8);await b.evaluate("()=>__g.respAm(1)");await segue(14)
            await a.evaluate("()=>{const A=usa('medio',-20,352,.4);__g.S.trp={c:1,a:1,p:2};__g.S.inv.madeira=0;__g.S.luneta=1;A.c=95;A.a=40;A.fu=[[1,-.2,1,.9,0],[-1,-.2,-1,.9,0]]}")
            await b.evaluate("()=>{const S=__g.S;S.bordo=null;S.fr.at=-1;Object.assign(S.eu,{x:-20,z:345})}");await segue(28)
            r=await b.evaluate("()=>{const p=[...__g.JPS.values()][0],m=p.mj||[];return[p.A&&p.A.tr,m.filter(o=>o.g.visible).length,m.map(o=>o.rem.e.a).join()]}");ok('o amigo de fora vê os marujos trabalhando',r[1]==4 and 'shovel-dig' in r[2] and 'fixing-kneeling' in r[2],r)
            await a.evaluate("()=>__g.ancora(1)");await segue(26);r=await b.evaluate("()=>{const p=[...__g.JPS.values()][0];return[p.A.an,!!(p.anM&&p.anM.visible)]}");ok('e vê a âncora na água',r==[1,True],r)
            await b.evaluate("()=>__g.sobeCJ([...__g.JPS.values()][0])");await segue(26);r=await b.evaluate("()=>[!!__g.CAJ,__g.C0MJ.mj.filter(o=>o.g.visible).length]");ok('a bordo, vê os mesmos marujos',r==[True,4],r)
            await a.evaluate("()=>{__g.S.trp=null}");r=await b.evaluate("()=>{const g=__g,S=g.S,A=g.nauA();S.inv.madeira=9;const f=g.furosA(A)[0];S.bordo.l=0;S.bordo.x=f[0]*1.5;S.bordo.z=f[2];const x=g.acoesBd([]).find(x=>/Tapar/.test(x.t));x&&x.f();return[!!x,g.furosA(A).length]}");await segue(16);z=await a.evaluate("()=>__g.furosA(__g.nauA()).length");ok('tripulante tapa o furo do navio do amigo',r[0] and z==1,[r,z])
            await b.evaluate("()=>__g.ancora(0)");await segue(10);z=await a.evaluate("()=>__g.nauA().an");ok('tripulante recolhe a âncora',z==0,z)
            await a.evaluate("()=>{const g=__g;g.S.trp=null}")
            z=0
            for _ in range(14):
                await a.evaluate("()=>{const g=__g,N=g.S.nav;for(let i=0;i<80&&g.INI.st!=='caca';i++)g.criaI('medio');N.r=0;Object.assign(g.INI,{x:N.x+45,z:N.z,r:0,v:0,rc:-1});g.NAU.v=0;g.poeAv_(.1)}");await segue(1);z=max(z,await b.evaluate("()=>document.body.classList.contains('segura')?1:0"))
            ok('tripulante recebe o aviso Segura!',z==1,z)
            await b.evaluate("()=>__g.firme()");await segue(4);z=await a.evaluate("()=>__g.sgT_()");ok('e segurando, protege o navio todo',z>0,z)
            print(sum(R),'de',len(R),A[2]+B[2])
    finally:br.kill()
asyncio.run(main())
