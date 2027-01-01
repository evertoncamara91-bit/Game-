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
            await a.evaluate("()=>{__g.S.mont=false;gira(4)}");await segue();ok('apeou',await b.evaluate("(()=>{const p=[...__g.JPS.values()][0];return p.cv.g.visible&&!p.o.mm&&p.o.g.position.y<p.cv.g.position.y+.5})()"))
            # cada embarcação
            for k in('bote','barco','caravela','medio','nau','explora','combate'):
                await a.evaluate("k=>{const g=__g,S=g.S;S.bordo=null;S.fr.l=[Object.assign(g.novaNau(k),{st:'mar'})];S.fr.at=0;Object.assign(S.nav,{x:40,z:330,r:1});S.bordo={x:0,z:g.CLS[k].lz+.7,r:0};g.vesteN&&g.vesteN(k);gira(6)}",k)
                await b.evaluate("()=>{const g=__g,S=g.S;S.bordo=null;S.eu.x=40;S.eu.z=300}");await segue(7)
                v=await b.evaluate("k=>{const p=[...__g.JPS.values()][0],N=p.nv&&p.nv.position;return N?[p.nv.visible&&p.cs[k].g.visible,Math.hypot(N.x-40,N.z-330),p.o.g.position.distanceTo(N),p.er||0]:0}",k);ok('embarcação '+k,v and v[0] and v[1]<4 and v[2]<16 and not v[3],v)
                if k in('bote','medio'):
                    await b.evaluate("k=>{const g=__g,c=g.cam;const p=[...g.JPS.values()][0].nv.position,d=k==='bote'?7:28;c.position.set(p.x-d,p.y+d*.45,p.z-d*.6);c.lookAt(p.x,p.y+(k==='bote'?.8:6),p.z);c.updateMatrixWorld()}",k);F.append(await foto(2 if k=='bote' else 3))
            r=await b.evaluate("()=>{const g=__g,v=[...g.JPS.values()][0].nv;g.pinta(1);g.pinta(1);let n=0,t=0;v.traverse(o=>{if(o.isMesh&&!o.isSkinnedMesh&&o.material.isMeshLambertMaterial){t++;if(!('GIZN' in (o.material.defines||{})))n++}});return[n,t]}");ok('navio do amigo sem o risco do mar por cima',r[0]==0 and r[1]>5,r)
            await a.evaluate("()=>{__g.S.bordo=null;__g.S.fr.at=-1;gira(3)}");await segue();ok('desceu do navio',await b.evaluate("![...__g.JPS.values()][0].nv.visible"))
            # amigo: convite de perto, aceitar
            await a.evaluate("()=>{const S=__g.S;S.bordo=null;[S.eu.x,S.eu.z]=__g.praias()[40];S.eu.r=Math.PI;S.vida=100;gira(6)}");await b.evaluate("()=>{const S=__g.S;S.bordo=null;S.vida=100;[S.eu.x,S.eu.z]=__g.praias()[40];S.eu.z-=2.6;S.eu.r=0;gira(6)}");await segue()
            ok('de perto aparece o convite',await b.evaluate("__g.acoes().some(x=>/^Conversar com Everton/.test(x.t))"))
            await b.evaluate("()=>{__g.S.arm.sel='punho';__g.sacarJ();gira(4)}");await b.wait_for_timeout(1100);ok('com arma na mão o microfone aparece',await b.evaluate("getComputedStyle(__g.bVz).display!=='none'&&document.body.classList.contains('armado')"))
            await b.evaluate("()=>{const g=__g;g.bVz.click();g.sacarJ();gira(2)}");await a.wait_for_timeout(900)
            ok('o outro recebe o convite',await a.evaluate("!__g.cxAM.hidden&&/Zeca/.test(__g.cxAM.textContent)"));Q=[await foto(6)]
            await a.evaluate("__g.cxAM.querySelector('.s').click()");await a.wait_for_timeout(1500)
            am="__g.amigoJ([...__g.JPS.values()][0])";ok('amigos dos dois lados',await a.evaluate(am) and await b.evaluate(am));ok('amizade fica guardada',await a.evaluate("Object.values(JSON.parse(localStorage.mare_ami)).length===1"))
            ok('estranho não ganha voz nem convite sozinho',await c.evaluate("__g.JPS.size===0&&__g.bVz.hidden"))
            # voz: liga sozinha dos dois lados quando aceita
            await segue(4);ok('voz liga sozinha ao aceitar',await a.evaluate("__g.VOZ.on===1&&!__g.bVz.hidden") and await b.evaluate("__g.VOZ.on===1"));nv="(()=>{const v=[...__g.JPS.values()][0].vz;return v&&v.ok?[v.pc.connectionState,v.nv||0,v.q?v.q.gain.value:-1]:0})()"
            for _ in range(14):
                await segue(4);v=await b.evaluate(nv)
                if v and v[1]>7:break
            ok('a voz chega no amigo',v and v[1]>7 and v[2]>.8,v)
            for _ in range(20):
                await segue(2);v=await a.evaluate(nv)
                if v and v[1]>7:break
            ok('e ele responde',v and v[1]>7,v);Q.append(await foto(7))
            await b.evaluate("()=>{const S=__g.S;S.eu.x-=38;gira(4)}");await segue(8);v=await b.evaluate(nv);ok('longe fica baixo',v and 0<=v[2]<.15,v);await b.evaluate("()=>{const S=__g.S;S.eu.x+=38;gira(4)}")
            await a.evaluate("__g.ligaVz()");await b.evaluate("__g.ligaVz()");await a.wait_for_timeout(2500);await segue(3);ok('desligar solta o microfone e fecha a voz',await a.evaluate("!__g.VOZ.st&&![...__g.JPS.values()][0].vz"))
            ok('já amigos: de perto dá para religar a voz, e não aparece soco',await b.evaluate("(()=>{const L=__g.acoes().map(x=>x.t);return L.some(t=>/^Conversar com Everton/.test(t))&&!L.some(t=>/soco/.test(t))})()"))
            await a.evaluate("()=>{const p=[...__g.JPS.values()][0];p._u=p.u;p.u='';__g.abreJJ()}");ok('avisa que o outro está com o jogo antigo',await a.evaluate("/jogo antigo/.test(__g.cxJJ.textContent)"));await a.evaluate("()=>{const p=[...__g.JPS.values()][0];p.u=p._u;__g.cxJJ.hidden=true}")
            # luta
            await b.evaluate("()=>{const S=__g.S,g=__g;g.kitT();S.arm.sel='revolver';S.arm.p.revolver=6;g.sacarJ();gira(20);const P=[...g.JPS.values()][0];g.CAM.yaw=Math.atan2(P.x-S.eu.x,P.z-S.eu.z);S.eu.r=g.CAM.yaw;g.MI.p=-.05;gira(12)}");await segue()
            ok('o outro vê a arma na mão',await a.evaluate("(()=>{const p=[...__g.JPS.values()][0];return p.W&&p.W.revolver&&p.W.revolver.visible})()"))
            await a.evaluate("()=>{const g=__g,P=[...g.JPS.values()][0];g.CAM.yaw=Math.atan2(P.x-g.S.eu.x,P.z-g.S.eu.z)+.4;g.CAM.d=5;gira(20)}");A_=a
            async def fotoa(n):
                f=f'/tmp/jj{n}.png';await a.evaluate(FOTO.replace("__g.R.render(__g.den?__g.casa:__g.scene,__g.cam)","__g.pinta(.03)"));await a.screenshot(path=f);await a.evaluate("document.getElementById('foto')?.remove()");return Image.open(f).convert('RGB')
            Q.append(await fotoa(8))
            v0=await a.evaluate("__g.S.vida");mira="()=>{const g=__g,S=g.S,n=g.alvJ().find(n=>n.rem),c=g.cam;for(let i=0;i<14;i++){const x=n.x-c.position.x,z=n.z-c.position.z,y=n.g.position.y+1.05-c.position.y;g.CAM.yaw=Math.atan2(x,z);g.MI.p=Math.atan2(y,Math.hypot(x,z));g.MI.cd=0;g.quadro(1/30)}const q=S.arm.p.revolver;g.atiraJ();return [q,S.arm.p.revolver,g.MI.alvo&&!!g.MI.alvo.rem]}"
            m=await b.evaluate(mira);await a.wait_for_timeout(700);await a.evaluate("gira()");v1=await a.evaluate("__g.S.vida");ok('tiro tira vida do outro',v1<v0-15,[v0,v1,m]);ok('quem atira não perde vida',await b.evaluate("__g.S.vida")>90)
            await a.evaluate("__g.S.vida=100");n0=await a.evaluate("[...__g.JPS.values()][0].ja.length")
            for arma in('carabina','espingarda','sabre','punho'):
                await a.evaluate("()=>{__g.S.vida=400;gira(2)}");await b.evaluate("k=>{const g=__g,S=g.S;S.arm.sel=k;if(k in S.arm.p)S.arm.p[k]=2;g.MI.on=true;g.MI.gs=0;g.MI.rec=0;gira(8)}",arma);await segue(5)
                if arma in('sabre','punho'):await b.evaluate("()=>{const g=__g,S=g.S,n=g.alvJ().find(n=>n.rem);S.eu.x=n.x;S.eu.z=n.z-1.2;g.CAM.yaw=0;S.eu.r=0;g.MI.cd=0;g.atiraJ();for(let i=0;i<40;i++)g.quadro(1/30)}")
                else:await b.evaluate(mira.replace('.p.revolver','.p.'+arma))
                await a.wait_for_timeout(700);await a.evaluate("gira()");v=await a.evaluate("__g.S.vida");ok(arma+' machuca',v<397,v)
                if arma in('carabina','sabre'):await segue(3);Q.append(await fotoa(9))
            # derrubar
            await a.evaluate("()=>{__g.S.vida=20;__g.S.din=500}");x0=await a.evaluate("[__g.S.eu.x,__g.S.eu.z]");await b.evaluate("__g.fereJ(60)");await a.wait_for_timeout(1800);x1=await a.evaluate("[__g.S.eu.x,__g.S.eu.z]")
            ok('derrubado acorda em outra praia, sem perder dinheiro',abs(x0[0]-x1[0])+abs(x0[1]-x1[1])>20 and await a.evaluate("__g.S.vida===100&&__g.S.din===500"),[x0,x1]);await b.wait_for_timeout(500)
            await b.evaluate("__g.fereJ(60)");await a.wait_for_timeout(800);ok('logo que acorda ninguém machuca',await a.evaluate("__g.S.vida")==100)
            # canhão entre navios
            for q,z,r in((a,330,0),(b,330,0)):
                await q.evaluate("([x,z,r])=>{const g=__g,S=g.S;if(g.MI.on)g.sacarJ();S.fr.l=[Object.assign(g.novaNau('medio'),{st:'mar'})];S.fr.at=0;Object.assign(S.nav,{x,z,r});S.bordo={x:0,z:g.CLS.medio.lz+.7,r:0};g.vesteN('medio');gira(6)}",[40 if q is a else 5,z,r])
            await segue(10);c0=await a.evaluate("__g.S.fr.l[0].c")
            for _ in range(3):
                await b.evaluate("()=>{const g=__g;g.CAM.yaw=Math.PI/2;g.NAU.rc=0;g.CANH_?.forEach?.(c=>c.rec=0);g.bordadaJ();for(let i=0;i<60;i++)g.quadro(1/30)}");await segue(3)
            await a.wait_for_timeout(800);c1=await a.evaluate("__g.S.fr.l[0].c");ok('canhão fura o navio do outro',c1<c0,[c0,c1]);ok('quem atirou não fura o próprio',await b.evaluate("__g.S.fr.l[0].c")==100)
            for q in(a,b):await q.evaluate("()=>{const S=__g.S;S.bordo=null;S.fr.at=-1;gira(3)}")
            # recado estragado não derruba
            await a.evaluate("()=>{const w=__g.JJ.ws[0];w.manda(new Uint8Array([0x30,4,0,1,65,9]))}");await segue(2);ok('recado estranho é ignorado',await b.evaluate("__g.JJ.ws[0].ok"))
            # tela
            await b.evaluate("__g.abreJJ()");await b.wait_for_timeout(200);ok('tela mostra quem está',await b.evaluate("/Everton/.test(__g.cxJJ.textContent)&&/polvo77/.test(__g.cxJJ.textContent)"));F.append(await foto(4))
            # queda da conexão
            await a.evaluate("__g.JJ.ws[0].u.close()");await a.wait_for_timeout(3500);ok('volta sozinho quando a internet cai',await a.evaluate("__g.JJ.ws[0].ok"))
            await a.evaluate("__g.saiJJ()");await b.wait_for_timeout(1200);ok('quem sai some',await b.evaluate("__g.JPS.size")==0);await b.evaluate("()=>{__g.abreJJ();__g.saiJJ();__g.abreJJ()}");F.append(await foto(5))
            ok('sem erro',not(A[2]or B[2]or C[2]),(A[2]+B[2]+C[2])[:3])
            if len(sys.argv)>1:
                w,h=F[0].size;o=Image.new('RGB',(w*2,h*3));F=(Q if len(sys.argv)>2 else F)[:6];[o.paste(m,(i%2*w,i//2*h)) for i,m in enumerate(F)];o.thumbnail((1700,1300));o.save(sys.argv[1],quality=85)
    finally:br.kill()
    print(sum(c for _,c in R),'de',len(R),[t for t,c in R if not c])
asyncio.run(main())
