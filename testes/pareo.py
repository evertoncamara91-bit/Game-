# Páreo com três jogadores: taxa, vagas, largada junta, chegada e prêmio. Uso: python3 testes/pareo.py [foto.jpg]
import sys,asyncio,os,subprocess,time
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from pt import *
R=[];F=[]
def ok(t,c,x=''):R.append((t,bool(c)));print('ok ' if c else 'RUIM',t,x)
async def main():
    br=subprocess.Popen(['node',D+'/correio.mjs']);time.sleep(1.5)
    try:
        async with async_playwright() as p:
            A=await abre(p);B=await abre(p);C=await abre(p);T=[A[1],B[1],C[1]];a,b,c=T
            for q,n in zip(T,('Everton','Zeca','Tom')):
                await q.evaluate("""n=>{const g=__g,S=g.S;g.ROT.on=0;window.__para=true;g.comeca();S.per={...(S.per||{bb:5,cc:0x2b1c14}),nome:n};S.din=100;S.h=10;S.gado.length=0;S.cli={k:'sol',h:9999};S.chuva=0;g.JJB.splice(0,9,'ws://localhost:8790');window.raia=7.6;window.dirige=1;
                 S.eu.x=g.GALD.x+2;S.eu.z=g.GALD.z-1.5;S.cav.x=-36;S.cav.z=128;let u=performance.now();window.vivo=setInterval(()=>{const n=performance.now();let k=Math.min(4,Math.floor((n-u)/33));if(!k)return;u+=k*33;while(k--){const K=g.K;if(window.dirige&&g.JC.e==='corre'){const s=g.sJ(S.cav.x,S.cav.z),[x,z]=g.posJ(s+5.5,window.raia);g.CAM.yaw=Math.atan2(x-S.cav.x,z-S.cav.z);K.KeyW=1;K.ShiftLeft=1;S.vig=100}else K.KeyW=K.ShiftLeft=0;g.quadro(1/30)}},16)}""",n)
            for q in T:
                await q.evaluate("__g.entraJJ('pareo1')");await a.wait_for_timeout(700)
            await a.wait_for_timeout(2500);ok('três na sala',all([await q.evaluate("__g.JPS.size")==2 for q in T]))
            await a.evaluate("()=>{const S=__g.S;S.eu.x=__g.GALD.x+1.2;S.eu.z=__g.GALD.z-1.2}");await a.wait_for_timeout(120);t=await a.evaluate("__g.acoes().map(x=>x.t)");ok('a pé, dá para falar com o cobrador',t[0]=='Falar com Seu Galdino',t)
            async def foto(q):
                await q.evaluate(FOTO.replace("__g.R.render(__g.den?__g.casa:__g.scene,__g.cam)","__g.pinta(.03)"));await q.screenshot(path='/tmp/mm.png');await q.evaluate("document.getElementById('foto')?.remove()");F.append(Image.open('/tmp/mm.png').convert('RGB'))
            await a.evaluate("()=>{const g=__g;g.CAM.yaw=Math.PI;g.CAM.d=8;g.abrePa()}");await a.wait_for_timeout(700);await foto(a)
            await b.evaluate("__g.abrePa();__g.tocaPa('n')");ok('dizer não não cobra',await b.evaluate("__g.S.din===100&&__g.cxPA.hidden&&!__g.PAR"))
            await a.evaluate("__g.tocaPa('s')");await a.wait_for_timeout(1300);ok('pagou a taxa e ocupou a vaga',await a.evaluate("__g.S.din===90&&__g.PAR.L.length===1"));ok('os outros ficam sabendo',await b.evaluate("!!__g.PAR&&!__g.PAR.meu&&__g.PAR.L.length===1") and await b.evaluate("/abriu um páreo/.test(document.querySelector('#aviso').textContent)"))
            for q in(b,c):await q.evaluate("()=>{__g.abrePa();__g.tocaPa('s')}")
            await a.wait_for_timeout(1500);L=[await q.evaluate("__g.PAR.L.map(l=>l[1]).sort().join()") for q in T];ok('cada um preenche uma vaga',set(L)=={'Everton,Tom,Zeca'},L);ok('todos pagaram',all([await q.evaluate("__g.S.din===90") for q in T]))
            await c.evaluate("__g.tocaPa('d')");await a.wait_for_timeout(1000);ok('desistir antes devolve a taxa e a vaga',await c.evaluate("__g.S.din===100") and await a.evaluate("__g.PAR.L.length===2"))
            await c.evaluate("()=>{__g.abrePa();__g.tocaPa('s')}");await a.wait_for_timeout(1200);await foto(c)
            await b.evaluate("window.raia=9.6");await c.evaluate("window.raia=11.4");await b.evaluate("__g.tocaPa('l')");await a.wait_for_timeout(2600)
            e=[await q.evaluate("[__g.JC.e,__g.JC.t,__g.S.mont,__g.PAR.st]") for q in T];ok('os três no partidor, montados',all(i[0]=='conta' and i[2] for i in e),e);ok('contagem igual',max(i[1] for i in e)-min(i[1] for i in e)<.5,[i[1] for i in e])
            r=[await q.evaluate("[__g.PAR.L.map(l=>l[2]).join(),__g.RIV.filter(o=>!o.fora_).length]") for q in T];ok('raias diferentes e só um cavalo da casa',len(set(i[0] for i in r))==1 and len(set(r[0][0].split(',')))==3 and all(i[1]==1 for i in r),r)
            await a.wait_for_timeout(6500);e=[await q.evaluate("[__g.JC.e,__g.JC.t,__g.JC.tot]") for q in T];ok('correm juntos',all(i[0]=='corre' and i[2]>15 for i in e),e)
            n=[await q.evaluate("__g.RIV.filter(o=>!o.fora_).map(o=>o.s)[0]") for q in T];ok('o cavalo da casa está no mesmo lugar para todos',max(n)-min(n)<6,n);v=await c.evaluate("[...__g.JPS.values()].map(p=>!!(p.cv&&p.cv.g.visible))");ok('vê os outros a cavalo',all(v),v);await c.evaluate("__g.CAM.d=13");await foto(c)
            for _ in range(80):
                await a.wait_for_timeout(1000);f=[await q.evaluate("__g.JC.e") for q in T]
                if not any(i in('conta','corre') for i in f):break
            await a.wait_for_timeout(1800);await foto(b);P_=[await q.evaluate("[__g.JC.pos,__g.S.din]") for q in T];pos=[i[0] for i in P_];ok('colocações diferentes',len(set(pos))==3 and all(1<=i<=4 for i in pos),P_)
            v=[await q.evaluate("document.querySelector('#aviso').textContent") for q in T];ok('o nome do campeão aparece para todos',all('venceu o páreo' in i for i in v) and not any(i[0].isdigit() for i in v),v)
            pr={1:55,2:15,3:0,4:0};ok('prêmio certo para cada um',all(i[1]==90+pr[i[0]] for i in P_),P_)
            await a.wait_for_timeout(11000);ok('o páreo termina para todos',all([await q.evaluate("!__g.PAR&&__g.JC.e===''") for q in T]))
            # dono some no meio
            await b.evaluate("()=>{const g=__g,S=g.S;S.mont=false;S.eu.x=g.GALD.x+2;S.eu.z=g.GALD.z-1.5;g.abrePa();g.tocaPa('s')}");await b.wait_for_timeout(900);d0=await c.evaluate("__g.S.din");await c.evaluate("()=>{const g=__g,S=g.S;S.mont=false;S.eu.x=g.GALD.x+2;S.eu.z=g.GALD.z-1.5;g.abrePa();g.tocaPa('s')}");await c.wait_for_timeout(900);await b.evaluate("__g.saiJJ()");await c.wait_for_timeout(2000);ok('quem abriu saiu: a taxa volta',await c.evaluate("__g.S.din")==d0 and await c.evaluate("!__g.PAR"),d0)
            # sozinho
            await b.evaluate("()=>{const g=__g,S=g.S;S.din=50;S.jq=null;S.mont=false;S.eu.x=g.GALD.x+2;S.eu.z=g.GALD.z-1.5;g.abrePa();g.tocaPa('s')}");await b.wait_for_timeout(1500);ok('sozinho larga na hora contra os três da casa',await b.evaluate("__g.JC.e==='conta'&&__g.S.din===40&&__g.RIV.every(o=>!o.fora_)"))
            ok('sem erro',not(A[2]or B[2]or C[2]),(A[2]+B[2]+C[2])[:3])
            if len(sys.argv)>1:
                w,h=F[0].size;o=Image.new('RGB',(w*2,h*2));[o.paste(m,(i%2*w,i//2*h)) for i,m in enumerate(F[:4])];o.thumbnail((1700,900));o.save(sys.argv[1],quality=86)
    finally:br.kill()
    print(sum(c for _,c in R),'de',len(R),[t for t,c in R if not c])
asyncio.run(main())
