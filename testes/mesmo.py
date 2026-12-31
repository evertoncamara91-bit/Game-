# Mesmo mundo: relógio, tempo, vento, ondas, tripulação e inimigo. Uso: python3 testes/mesmo.py [foto.jpg]
import sys,asyncio,os,subprocess,time
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from pt import *
R=[];F=[]
def ok(t,c,x=''):R.append((t,bool(c)));print('ok ' if c else 'RUIM',t,x)
P="[...__g.JPS.values()][0]"
async def main():
    br=subprocess.Popen(['node',D+'/correio.mjs']);time.sleep(1.5)
    try:
        async with async_playwright() as p:
            A=await abre(p);B=await abre(p);a,b=A[1],B[1]
            for q,n in((a,'Everton'),(b,'Zeca')):
                await q.evaluate("n=>{const g=__g;g.ROT.on=0;window.__para=true;g.comeca();g.S.per={...(g.S.per||{bb:5,cc:0x2b1c14}),nome:n};g.JJB.splice(0,9,'ws://localhost:8790');window.gira=(k=3)=>{for(let i=0;i<k;i++)g.quadro(1/30);g.corpoTeste()};gira(4)}",n)
            async def segue(n=6,k=3,ps=120):
                for _ in range(n):
                    for q in(a,b):await q.evaluate(f"gira({k})")
                    await a.wait_for_timeout(ps)
            async def foto(q):
                await q.evaluate(FOTO.replace("__g.R.render(__g.den?__g.casa:__g.scene,__g.cam)","__g.pinta(.03)"));await q.screenshot(path='/tmp/mm.png');await q.evaluate("document.getElementById('foto')?.remove()");F.append(Image.open('/tmp/mm.png').convert('RGB'))
            await a.evaluate("()=>{const S=__g.S;S.dia=9;S.h=14;__g.poeC_('sol',9);__g.entraJJ('polvo88')}");await a.wait_for_timeout(1200)
            await b.evaluate("()=>{const S=__g.S;S.dia=2;S.h=22;__g.poeC_('temporal',3);__g.aguaU.t.value=500;__g.entraJJ('polvo88')}");await b.wait_for_timeout(2500);await segue(16)
            v="(()=>{const g=__g,S=g.S;return [S.h,S.cli.k,S.chuva,g.VTO.a,g.VTO.f,g.aguaU.t.value,g.horaM_(),g.estacao_(),S.dia]})()"
            async def par():
                x,y=await asyncio.gather(a.evaluate(v),b.evaluate(v));return x,y
            x,y=await par();ok('mesma hora',abs(x[0]-y[0])<.12,[x[0],y[0]]);ok('mesmo tempo no céu',x[1]==y[1]=='sol' and y[2]==0,[x[1],y[1]]);ok('mesma estação e mesmo vento',x[7]==y[7] and abs(x[6]-y[6])<.15,[x[6],y[6]]);ok('mesma onda',abs(x[5]-y[5])<.6,[x[5],y[5]]);ok('o dia de cada um não muda',y[8]in(2,3) and x[8]==9,y[8])
            await a.evaluate("__g.poeC_('temporal',3)");await segue(18);x,y=await par();ok('começou a chover nos dois',y[1]=='temporal' and y[2]>0,y[:3])
            await b.evaluate("()=>{__g.S.h=6}");await segue(16);x,y=await par();ok('quem dormiu volta para a hora de todos',abs(x[0]-y[0])<.12,[x[0],y[0]])
            await a.evaluate("()=>{for(let i=0;i<40;i++)__g.passa_(.25,true)}");await segue(18);x,y=await par();ok('vira a noite junto',abs(x[0]-y[0])<.15 and abs(x[6]-y[6])<.3,[x[0],y[0],x[6],y[6]]);await a.evaluate("__g.poeC_('sol',40)")
            # amigos
            await b.evaluate(f"__g.pedeAm({P})");await a.wait_for_timeout(700);await a.evaluate("__g.cxAM.querySelector('.s').click()");await segue(6);am=f"__g.amigoJ({P})";ok('amigos',await a.evaluate(am) and await b.evaluate(am))
            for k in('medio','bote','nau'):
                await a.evaluate("k=>{const g=__g,S=g.S;S.fr.l=[Object.assign(g.novaNau(k),{st:'mar'})];S.fr.at=0;S.bordo=null;gira(2);Object.assign(S.nav,{x:60,z:330,r:.6});S.bordo={x:0,z:g.CLS[k].lz,r:0,l:1};dispatchEvent(new KeyboardEvent('keydown',{code:'KeyS'}));gira(6);dispatchEvent(new KeyboardEvent('keyup',{code:'KeyS'}));g.NAU.v=0;Object.assign(S.nav,{x:60,z:330,r:.6});gira(2)}",k)
                await b.evaluate("k=>{const g=__g,S=g.S;S.fr.l=[Object.assign(g.novaNau('barco'),{st:'mar'})];S.fr.at=0;gira(2);Object.assign(S.nav,{x:-60,z:330,r:0});}",k);await segue(8);await b.evaluate("k=>{const g=__g,S=g.S,n=[...g.JPS.values()][0].nI,w=g.CLS[k].ox+2.2;S.eu.x=n[1]+w*Math.cos(n[3]);S.eu.z=n[2]-w*Math.sin(n[3]);gira(2)}",k);await segue(1)
                t=await b.evaluate("(()=>{const g=__g;return g.acoes().map(x=>x.t)})()")
                ok(k+': aparece subir no navio do amigo',any('Subir no navio de Everton'==i for i in t),t)
                await b.evaluate(f"__g.sobeCJ({P})");await b.wait_for_timeout(1300);await segue(8)
                q=await b.evaluate("(()=>{const g=__g,S=g.S;return [!!g.CAJ,!!S.bordo,S.nav.x,S.nav.z,g.nauA().k,g.eu.position.toArray()]})()");w=await a.evaluate("[__g.S.nav.x,__g.S.nav.z]");ok(k+': está a bordo, no mesmo lugar',q[0] and q[1] and q[4]==k and abs(q[2]-w[0])<.3 and abs(q[3]-w[1])<.3,q)
                r=await a.evaluate(f"(()=>{{const o={P}.o.g;return [o.visible,...o.position.toArray()]}})()");ok(k+': o capitão vê o tripulante no convés',r[0] and max(abs(i-j) for i,j in zip(r[1:],q[5]))<.6,[r,q[5]])
                if k=='medio':
                    await a.evaluate("()=>{const g=__g;g.CAM.d=16;g.CAM.yaw=g.S.nav.r+2.6;gira(10)}");await foto(a);await b.evaluate("()=>{const g=__g;g.CAM.d=16;g.CAM.yaw=g.S.nav.r+2.6;gira(10)}");await foto(b)
                    # navega: o tripulante vai junto e continua no convés
                    await b.evaluate("()=>{__g.S.bordo.x=.8;__g.S.bordo.z=2.9}")
                    for i in range(26):
                        await a.evaluate("()=>{dispatchEvent(new KeyboardEvent('keydown',{code:'KeyW'}));gira(5)}");await b.evaluate("gira(3)");await a.wait_for_timeout(90)
                    await a.evaluate("()=>{dispatchEvent(new KeyboardEvent('keyup',{code:'KeyW'}));__g.NAU.v=0;__g.CRZ_=0}")
                    q=await b.evaluate("[__g.S.nav.x,__g.S.nav.z,__g.S.bordo&&__g.S.bordo.x,__g.S.bordo&&__g.S.bordo.z,__g.S.fr.l[0].c]");ok('navega junto',q[2] is not None and abs(q[0]-60)+abs(q[1]-330)>4 and abs(q[2]-.8)<.05,q)
                    await b.evaluate("__g.timaoOn&&__g.timaoOn()");ok('o timão é do capitão',await b.evaluate("!__g.S.bordo.l"))
                    await a.evaluate("()=>{const n=__g.S.fr.l[0];n.a=60;n.c=95}");await segue(14);z=await b.evaluate("__g.nauA().a");ok('tripulante vê a água entrando',abs(z-60)<8,z)
                    await b.evaluate("()=>{for(let i=0;i<5;i++){__g.zeraBld();__g.avT2('agua')}}");await segue(12);z=await a.evaluate("__g.S.fr.l[0].a");ok('e ajuda a tirar',z<45,z);ok('o barco dele não muda',await b.evaluate("__g.S.fr.l[0].a===0&&__g.S.fr.l[0].k==='barco'"))
                    n=await a.evaluate("__g.S.fr.l[0].bp");await b.evaluate("()=>{const g=__g;g.CAM.yaw=g.S.nav.r+Math.PI/2;g.NAU.rc=0;g.bordadaJ();gira(4)}");await segue(12);ok('tiro do tripulante gasta a bala do navio',await a.evaluate("__g.S.fr.l[0].bp")<n)
                    s=await b.evaluate("(()=>{const o=JSON.parse(localStorage.mare_v1);__g.S.t;return 1})()")
                    # inimigo
                    await a.evaluate("()=>{const g=__g,S=g.S;for(let i=0;i<30&&!g.INI.st;i++)g.criaI_('medio');g.INI.x=S.nav.x+34;g.INI.z=S.nav.z;gira(4)}");await segue(10)
                    i=await a.evaluate("[__g.INI.st,__g.INI.x,__g.INI.z,__g.INI.c]");j=await b.evaluate("[__g.INI.st,__g.INI.x,__g.INI.z,!!__g.JIN]");ok('o tripulante vê o navio inimigo',j[3] and i[0]==j[0]=='caca' and abs(i[1]-j[1])+abs(i[2]-j[2])<3,[i,j])
                    for _ in range(3):
                        await b.evaluate("()=>{const g=__g,I=g.INI;g.CAM.yaw=Math.atan2(I.x-g.S.nav.x,I.z-g.S.nav.z);g.NAU.rc=0;g.bordadaJ()}");await segue(10,4)
                    i2=await a.evaluate("[__g.INI.c,__g.INI.vl]");ok('e o tiro dele machuca o inimigo',i2[0]<i[3] or i2[1]<100,i2)
                    await a.evaluate("()=>{__g.INI.st='';gira(2)}");await a.evaluate("__g.someI&&__g.someI()");await segue(8);ok('inimigo some dos dois',await b.evaluate("!__g.INI.st&&!__g.JIN"))
                await b.evaluate("()=>{const S=__g.S;__g.salvaT&&0;S.bordo=null;gira(3)}");await segue(3);q=await b.evaluate("(()=>{const g=__g;return [!!g.CAJ,g.nauA()&&g.nauA().k,g.S.nav.x]})()");ok(k+': ao descer o barco dele volta',not q[0] and q[1]=='barco' and abs(q[2]+60)<1.5,q)
            # cais: os dois no mesmo lugar
            await a.evaluate("()=>{__g.S.bordo=null;__g.noCais(0);gira(4)}");await b.evaluate("()=>{const S=__g.S;__g.noCais(0);S.eu.x=6;S.eu.z=262;gira(4)}");await segue(6);ok('dois barcos no cais: só o meu aparece',await b.evaluate(f"!{P}.nv.visible"))
            # some quem é dono
            await a.evaluate("()=>{const S=__g.S;Object.assign(S.nav,{x:60,z:330,r:0});S.bordo={x:0,z:__g.CLS.nau.lz,r:0,l:1};gira(3)}");await b.evaluate("()=>{const S=__g.S;S.eu.x=66;S.eu.z=330;gira(2)}");await segue(8);await b.evaluate(f"__g.sobeCJ({P})");await b.wait_for_timeout(1300);await segue(5);ok('subiu na nau',await b.evaluate("!!__g.CAJ"))
            ok('salvar a bordo do amigo guarda o meu lugar',await b.evaluate("(()=>{__g.salvar_&&__g.salvar_();const o=JSON.parse(localStorage.mare_v1);return !o.bordo&&Math.abs(o.nav.x-60)>5})()"))
            await a.evaluate("__g.saiJJ()");await b.wait_for_timeout(900);await b.evaluate("gira(6)");ok('capitão saiu do jogo: ninguém fica preso',await b.evaluate("!__g.CAJ&&!__g.S.bordo&&__g.nauA().k==='barco'"))
            ok('sozinho, o relógio volta a ser o meu',await b.evaluate("new Promise(r=>setTimeout(()=>r(__g.JPS.size===0&&!__g.chefeJ()),300))"))
            ok('sem erro',not(A[2]or B[2]),(A[2]+B[2])[:3])
            if len(sys.argv)>1:
                w,h=F[0].size;o=Image.new('RGB',(w*2,h));[o.paste(m,(i*w,0)) for i,m in enumerate(F[:2])];o.thumbnail((1700,800));o.save(sys.argv[1],quality=86)
    finally:br.kill()
    print(sum(c for _,c in R),'de',len(R),[t for t,c in R if not c])
asyncio.run(main())
