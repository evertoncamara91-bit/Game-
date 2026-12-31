# Caderno de amigos: dois jogadores de verdade, por um correio local. Uso: python3 testes/amigos.py [pasta das fotos]
import sys,asyncio,os,subprocess,time
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from pt import *
R=[];F=sys.argv[1] if len(sys.argv)>1 else None
def ok(t,c,x=''):R.append((t,bool(c)));print('ok ' if c else 'RUIM',t,x if not c else '',flush=True)
async def main():
    br=subprocess.Popen(['node',D+'/correio.mjs'],stdout=subprocess.DEVNULL);time.sleep(1.5)
    try:
        async with async_playwright() as p:
            A=await abre(p);B=await abre(p);a,b=A[1],B[1];n=[0]
            await a.context.add_init_script("window.__jjb=['ws://localhost:8790']");await b.context.add_init_script("window.__jjb=['ws://localhost:8790']")
            async def prep(q,nome):
                await q.evaluate("n=>{const g=__g;window.__para=true;g.S.per=g.FICHA({...g.sorteiaC_(n==='Rita'?1:0),nome:n});g.poeConj(g.S.per,n==='Rita'?0:3);g.comeca();g.vesteEU();g.S.cli={k:'sol',h:9999};g.S.chuva=0;window.gira=(k=3)=>{for(let i=0;i<k;i++)g.quadro(1/30);g.corpoTeste()};gira(4)}",nome)
            for q,m in((a,'Nando'),(b,'Rita')):
                await q.reload();await q.wait_for_function("window.pronto===true",timeout=90000);await prep(q,m)
            e=lambda q,s:q.evaluate(s);w=lambda ms:a.wait_for_timeout(ms)
            async def foto(q,m):
                if F:await e(q,"()=>__g.pinta&&__g.pinta(.03)");await e(q,FOTO.replace("__g.R.render(__g.den?__g.casa:__g.scene,__g.cam)","__g.pinta(.03)"));await w(500);await q.screenshot(path=f'{F}/am_{m}.png')
            async def segue(k=6):
                for _ in range(k):
                    for q in(a,b):await e(q,"gira(2)")
                    await w(130)
            async def toca(q,s):await q.locator(s).first.click();await w(180)
            await w(900);ok('a cabecinha aparece no jogo',await e(a,"!__g.btF.hidden&&getComputedStyle(__g.btF).display!=='none'"))
            v=await e(a,"(()=>{const r=q=>document.querySelector(q).getBoundingClientRect(),c=r('#cab'),d=r('#din');return[c.right<=d.left,c.width,c.left>r('#st').right]})()");ok('ela fica ao lado do dinheiro, sem encostar',v[0]and v[1]<40 and v[2],v)
            await toca(a,'#cab');ok('abre o caderno vazio',await e(a,"!__g.CADA.hidden&&/Ninguém ainda/.test(__g.CADA.textContent)"));await toca(a,'[data-f=fecha]');ok('e fecha',await e(a,"__g.CADA.hidden"))
            # se encontram
            await e(a,"__g.entraJJ('polvo77')");await w(1200);await e(b,"__g.entraJJ('polvo77')");await w(2000)
            for q,z in((a,0),(b,2.6)):await q.evaluate("z=>{const S=__g.S;S.bordo=null;S.mont=false;[S.eu.x,S.eu.z]=__g.praias()[40];S.eu.z-=z;S.eu.r=0;gira(6)}",z)
            await segue(30);await toca(a,'#cab');await toca(a,'[data-f="aba:re"]');ok('quem ficou perto entra em Recentes',await e(a,"/Rita/.test(__g.CADA.textContent)&&!!document.querySelector('#cad [data-f^=\"pede:\"]')"),await e(a,"__g.CADA.textContent"));await foto(a,'recentes');await toca(a,'[data-f=fecha]')
            # pedido durante a luta espera
            P="[...__g.JPS.values()][0]";await e(b,"()=>{__g.S.arm.sel='punho';__g.sacarJ();gira(4)}");await e(a,f"__g.pedeAm({P})");await w(1500);ok('com a arma na mão o aviso espera',await e(b,"__g.cxAM.hidden&&__g.FJ.av.length===1"))
            await e(b,"()=>{__g.sacarJ();gira(20)}");await w(1200);ok('acabou a luta, aparece no alto',await e(b,"!__g.cxAM.hidden&&/Nando/.test(__g.cxAM.textContent)&&/conversar/.test(__g.cxAM.textContent)&&__g.cxAM.getBoundingClientRect().top<15"))
            v=await e(b,"(()=>{const r=q=>document.querySelector(q).getBoundingClientRect(),m=r('#amj');return[m.left-r('#st').right,r('#cab').left-m.right,m.height]})()");ok('sem encostar nos vizinhos',v[0]>=0 and v[1]>=0 and v[2]<56,v);await foto(b,'pedido')
            await toca(b,'#amj .s');await w(1500);am=f"__g.amigoJ({P})&&[...__g.CTA.values()][0].am===1";ok('deu check: amigos dos dois lados',await e(a,am)and await e(b,am));ok('e a voz liga',await e(b,"__g.VOZ.on===1"));ok('o aviso some',await e(b,"__g.cxAM.hidden"))
            for q in(a,b):await e(q,"__g.VOZ.on&&__g.ligaVz()")
            await w(2500);ok('os dois se veem online fora da sala também',await e(a,"[...__g.CTA.values()][0].on===1")and await e(b,"[...__g.CTA.values()][0].on===1"))
            await toca(b,'#cab');await toca(b,'[data-f="aba:am"]');ok('na mesma sala: Ir até lá',await e(b,"/Nesta sala/.test(__g.CADA.textContent)&&!!document.querySelector('[data-f^=\"ate:\"]')"));await toca(b,'[data-f=fecha]')
            # mensagem
            await toca(a,'#cab');await toca(a,'[data-f^="abre:"]');await foto(a,'opcoes');await toca(a,'.kd [data-f^="fala:"]');await a.fill('#cad input','Bora <b>pescar</b>?');await a.keyboard.press('Enter');await w(1200)
            ok('a mensagem chega e avisa',await e(b,"!__g.cxAM.hidden&&/Bora <b>pescar/.test(__g.cxAM.textContent)&&/1/.test(__g.btF.textContent)"),await e(b,"[__g.cxAM.textContent,__g.btF.textContent]"));await foto(b,'recado')
            ok('quem mandou recebeu a confirmação',await e(a,"[...__g.CTA.values()][0].out.length===0"))
            await toca(b,'#amj [data-f=nota]');ok('tocar no aviso abre a conversa',await e(b,"document.querySelector('.km')?.textContent==='Bora <b>pescar</b>?'"));await b.fill('#cad input','rascunho');await a.fill('#cad input','Anda!');await a.keyboard.press('Enter');await w(1000);ok('recado novo não apaga o que se escreve',await e(b,"document.querySelector('#cad input').value==='rascunho'&&document.querySelectorAll('.km').length===2&&document.activeElement.tagName==='INPUT'"));await foto(a,'conversa')
            await b.fill('#cad input','');await b.keyboard.press('Escape');await toca(a,'[data-f=fecha]')
            # grupo e troca de sala
            await toca(b,'#cab');await toca(b,'[data-f="aba:am"]');await toca(b,'[data-f^="abre:"]');await toca(b,'[data-f^="grupo:"]');await w(900);ok('grupo dos dois lados',await e(a,"[...__g.CTA.values()][0].gr===1")and await e(b,"/Seu grupo/.test(__g.CADA.textContent)"));await foto(b,'grupo');await toca(b,'[data-f=fecha]');await w(5200)
            await e(b,"()=>{__g.entraJJ('outrasala')}");await w(3600);await segue(2);await toca(a,'#cab');await toca(a,'[data-f="aba:am"]');ok('em outra sala: Jogar junto',await e(a,"!!document.querySelector('[data-f^=\"junto:\"]')"),await e(a,"__g.CADA.textContent"))
            await toca(a,'[data-f^="junto:"]');await w(1800);await segue(2)
            ok('vai para a sala dela',await e(a,"__g.JJ.sala==='outrasala'"),await e(a,"__g.JJ.sala"));await w(1500);await segue(4);ok('e chega no cais',await e(a,"__g.pierN().some(p=>Math.hypot(p[0]-__g.S.eu.x,p[1]-__g.S.eu.z)<2)"));ok('se veem lá',await e(a,"__g.JPS.size===1"))
            await e(a,"__g.saiJJ()");await w(3500);await e(b,"()=>{__g.FF.chama([...__g.CTA.keys()][0])}");await w(1500);ok('chamar para cá: o convite aparece',await e(a,"!__g.cxAM.hidden&&/jogar junto/.test(__g.cxAM.textContent)"),await e(a,"__g.FJ.av"));await toca(a,'#amj .s');await w(2000);await segue(2);ok('check leva para lá',await e(a,"__g.JJ.sala==='outrasala'"))
            await e(a,"__g.saiJJ()");await e(b,"__g.saiJJ()");await w(3500);await e(a,"()=>{__g.FF.junto([...__g.CTA.keys()][0])}");await w(3000);await segue(3);ok('amigo sem sala: abre uma e os dois se encontram',await e(a,"__g.JJ.sala.length>12")and await e(a,"__g.JJ.sala")==await e(b,"__g.JJ.sala"),[await e(a,"__g.JJ.sala"),await e(b,"__g.JJ.sala")])
            await e(a,"()=>{__g.saiJJ();__g.S.arm.sel='punho';__g.sacarJ();gira(4);__g.FF.junto([...__g.CTA.keys()][0])}");await w(500);ok('lutando não troca de sala',await e(a,"/luta/.test(document.querySelector('#aviso').textContent)&&!__g.JJ.on"));await e(a,"()=>{__g.sacarJ();gira(10)}")
            # offline: ela fecha o jogo, ele escreve e fecha também; ela abre e recebe
            await e(b,"__g.saiJJ()");await b.goto('about:blank');await w(1200);ok('quem fecha o jogo fica offline',await e(a,"[...__g.CTA.values()][0].on===0"));await toca(a,'#cab');await toca(a,'[data-f="aba:am"]');await foto(a,'offline');await toca(a,'[data-f^="fala:"]');await a.fill('#cad input','Deixei peixe na mesa');await a.keyboard.press('Enter');await w(700);ok('diz que ficou guardada',await e(a,"/Guardada até Rita entrar/.test(__g.CADA.textContent)"));await foto(a,'guardada')
            await a.goto('about:blank');await w(500);await b.goto('http://localhost:8771/index.html#debug');await b.wait_for_function("window.pronto===true",timeout=90000);await prep(b,'Rita');await w(2500);ok('a mensagem espera por ela mesmo com ele fora',await e(b,"[...__g.CTA.values()][0].log.some(m=>/peixe/.test(m.x))"));ok('os amigos continuam guardados',await e(b,"[...__g.CTA.values()][0].am===1&&[...__g.CTA.values()][0].gr===1"))
            await a.goto('http://localhost:8771/index.html#debug');await a.wait_for_function("window.pronto===true",timeout=90000);await prep(a,'Nando');await w(3000);ok('ele volta e vê que ela recebeu',await e(a,"[...__g.CTA.values()][0].out.length===0&&[...__g.CTA.values()][0].on===1"),await e(a,"[...__g.CTA.values()].map(c=>[c.out,c.on])"));ok('sem repetir a mensagem',await e(b,"[...__g.CTA.values()][0].log.filter(m=>/peixe/.test(m.x)).length===1"))
            # desfazer, pedir de novo de longe, recusar
            await e(a,"()=>{__g.FF.tira([...__g.CTA.keys()][0])}");await w(1200);ok('desfazer vale para os dois',await e(b,"[...__g.CTA.values()][0].am===0&&Object.keys(__g.AMJ).length===0")and await e(a,"Object.keys(__g.AMJ).length===0"))
            await e(a,"()=>{__g.FF.pede([...__g.CTA.keys()][0])}");await w(1500);ok('pedido de longe chega',await e(b,"[...__g.CTA.values()][0].am===3&&__g.FJ.av.some(a=>a.k==='a')"));await e(b,"()=>{for(let i=0;i<60;i++)__g.tickF(.5)}");ok('sem resposta, o aviso some e o pedido espera em Mensagens',await e(b,"__g.cxAM.hidden&&[...__g.CTA.values()][0].am===3"));await toca(b,'#cab');await toca(b,'[data-f="aba:me"]');ok('está lá',await e(b,"!!document.querySelector('[data-f^=\"aceita:\"]')"));await foto(b,'mensagens');await toca(b,'[data-f^="nega:"]');await w(500);ok('agora não: nada muda',await e(b,"[...__g.CTA.values()][0].am===0"));await toca(b,'[data-f=fecha]')
            await e(a,"()=>{__g.FF.desiste([...__g.CTA.keys()][0]);__g.FF.pede([...__g.CTA.keys()][0])}");await w(1500);await e(b,"()=>{__g.FF.aceita([...__g.CTA.keys()][0])}");await w(1200);ok('aceitar de longe vale para os dois',await e(a,"[...__g.CTA.values()][0].am===1")and await e(b,"[...__g.CTA.values()][0].am===1"))
            await e(a,"()=>{const w=__g.FJ.ws[0],c=[...__g.CTA.values()][0],t=new TextEncoder().encode(c.top);w.manda(new Uint8Array([0x30,t.length+4,0,t.length,...t,65,9]))}");await w(400);ok('recado estragado é ignorado',await e(a,"__g.FJ.ws[0].ok===1"))
            ok('sem erro',not(A[2]or B[2]),(A[2]+B[2])[:3]);await A[0].close();await B[0].close()
    finally:br.kill()
    print(sum(c for _,c in R),'de',len(R),[t for t,c in R if not c])
asyncio.run(main())
