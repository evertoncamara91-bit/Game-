# Bolsa com espaço, desgaste, sacos no chão entre dois jogadores e o menu novo. Uso: python3 testes/bolsa.py [pasta das fotos]
import sys,asyncio,os,subprocess,time
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from pt import *
R=[];F=sys.argv[1] if len(sys.argv)>1 else None
def ok(t,c,x=''):R.append(bool(c));print('ok ' if c else 'RUIM',t,'' if c else x)
async def main():
    br=subprocess.Popen(['node',D+'/correio.mjs']);time.sleep(1.5)
    try:
        async with async_playwright() as p:
            A=await abre(p);B=await abre(p);a,b=A[1],B[1]
            for q,n in((a,'Everton'),(b,'Zeca')):
                await q.evaluate("n=>{const g=__g,S=g.S;g.capT(0);g.ROT.on=0;window.__para=true;g.comeca();S.cli={k:'sol',h:9999};S.chuva=0;S.h=11;S.ini=S.dia+9;S.per={...(S.per||g.FICHA()),nome:n};g.JJB.splice(0,9,'ws://localhost:8790');for(const k in S.inv)S.inv[k]=0;window.gira=(k=3)=>{for(let i=0;i<k;i++)g.quadro(1/30);g.corpoTeste()};window.poe=(x,z,r)=>{S.mont=false;S.bordo=null;S.cav.x=-190;S.cav.z=-190;Object.assign(S.eu,{x,z,r});gira(6)};gira(4)}",n)
            e=lambda q,j:q.evaluate("()=>{const g=__g,S=g.S;"+j+"}")
            ok('sem bolsa são 8 espaços',await e(a,"return g.capM()===8"))
            ok('números aprovados',await e(a,"return ['mochImp','embornal','alforje','mochila'].map(k=>g.BOLS[k].v).join()==='15,25,40,60'"))
            ok('madeira 2, tábua 2, pedra 2, bala quase nada',await e(a,"return g.pesM('madeira')===2&&g.pesM('tabua')===2&&g.pesM('pedra')===2&&g.pesM('bala')<.1&&g.pesM('peixe')===1"))
            await a.evaluate("poe(0,20,0)");await b.evaluate("poe(1.2,21,0)")
            ok('ganha até encher e o resto vai para o saco',await e(a,"g.ganha('madeira',6);return S.inv.madeira===4&&S.sac.length===1&&S.sac[0].it.madeira===2"),await e(a,"return JSON.stringify([S.inv.madeira,S.sac])"))
            ok('faz a mochila de fibra na aba Fazer',await e(a,"g.capT(99);S.inv.fibra=6;S.inv.galho=3;g.abre('alf');const x=document.querySelector('#pn [data-vp=f_mochImp]');x.click();g.capT(0);g.fecha();return S.bol.k==='mochImp'&&g.capM()===15&&S.inv.fibra===0&&g.fichaEu().ri>0"))
            await e(a,"g.novaBol('mochila')");ok('mochila de couro cabe 60',await e(a,"return g.capM()===60"))
            ok('surrada perde 10%, rasgada 25%',await e(a,"S.bol.d=60;const x=g.capM();S.bol.d=20;const y=g.capM();S.bol.d=100;return x===54&&y===45"))
            ok('tiro gasta e muda a ficha',await e(a,"for(let i=0;i<8&&g.estB()===0;i++)g.gastaBol(7);return g.estB()===1&&g.fichaEu().xus===1"))
            ok('conserta com tecido',await e(a,"S.inv.tecido=3;g.abre('alf');const x=document.querySelector('#pn [data-bolc=\"1\"]');x.click();g.fecha();return S.bol.d===100&&S.inv.tecido===0&&g.fichaEu().xus===0"))
            ok('jogo salvo de antes recebe a maior',await a.evaluate("()=>/j\\.bol===undefined/.test(document.documentElement.innerHTML)"))
            await e(a,"S.bol.d=50;g.poeBol()")
            for q in(a,b):await q.evaluate("__g.entraJJ('polvo77')")
            async def segue(n=8,k=3):
                for _ in range(n):
                    for q in(a,b):await q.evaluate(f"gira({k})")
                    await a.wait_for_timeout(125)
            await a.wait_for_timeout(1500);await segue(24)
            ok('o outro vê a mochila e que está surrada',await e(b,"const f=[...g.JPS.values()][0].f;return g.tiraR(f.ri)[0]==='mochila'&&f.xus===1"),await e(b,"return JSON.stringify([...g.JPS.values()].map(p=>p.f&&[p.f.ri,p.f.xus]))"))
            ok('o outro vê o saco no chão, no mesmo lugar',await e(b,"const s=g.todosSac()[0];return g.SACM.size===1&&s.it.madeira===2")and await e(a,"return S.sac[0].x")==await e(b,"return g.todosSac()[0].x"))
            await b.evaluate("()=>{const s=__g.todosSac()[0];poe(s.x+.6,s.z,0)}")
            t=await e(b,"return g.acoes&&g.atual?g.atual.t:''")
            ok('aparece Abrir o saco',t=='Abrir o saco',[t,await e(b,"const s=g.todosSac()[0];return JSON.stringify([s&&[s.x,s.z],S.eu.x,S.eu.z,S.mont,S.bordo,g.SACM.size,g.acoes().slice(0,4).map(a=>[a.t,a.d])])")])
            await e(b,"g.atual.f()");await segue(14)
            ok('quem abriu ficou com a madeira',await e(b,"return S.inv.madeira===2"),await e(b,"return S.inv.madeira"));ok('o saco sumiu para os dois',await e(a,"return g.todosSac().length===0")and await e(b,"return g.SACM.size===0"))
            ok('largar põe no chão',await e(a,"S.inv.pedra=3;g.largaM('pedra',2);return S.inv.pedra===1&&S.sac[0].it.pedra===2"))
            # os dois tentam pegar o mesmo
            await segue(8);await b.evaluate("()=>{const s=__g.todosSac()[0];poe(s.x+.6,s.z,0)}");await asyncio.gather(e(a,"const s=S.sac[0];S.eu.x=s.x;S.eu.z=s.z+.5;gira(6);g.atual.f()"),e(b,"g.atual.f()"));await segue(16)
            n=await e(a,"return S.inv.pedra")+await e(b,"return S.inv.pedra");ok('nada se duplica quando os dois pegam',n==3,n)
            ok('nenhuma receita passa de 60',await e(a,"const w=c=>Object.entries(c||{}).reduce((s,[k,n])=>s+n*g.pesM(k),0);const L=[...Object.values(g.REC).flat().map(r=>r.c),...Object.values(g.LJ).flatMap(l=>l.r||[]).map(r=>r.ins)];return L.filter(c=>w(c)>60).length===0"),await e(a,"const w=c=>Object.entries(c||{}).reduce((s,[k,n])=>s+n*g.pesM(k),0);return JSON.stringify([...Object.values(g.REC).flat().map(r=>r.c),...Object.values(g.LJ).flatMap(l=>l.r||[]).map(r=>r.ins)].filter(c=>w(c)>60))"))
            # menu: vivos na frente, apagados atrás, primeiro toque só escolhe
            await e(a,"g.capT(0);S.bol.d=100;Object.assign(S.inv,{madeira:3,galho:5,fibra:3,pedra:2,marmita:2,peixe:3,milho:2,bala:24});S.fome=40;S.arm.tem=['revolver'];g.abre('alf')")
            r=await e(a,"const q=s=>document.querySelector(s),n=S.inv.marmita;q('#pn [data-mnk=marmita]').click();const x=S.inv.marmita===n;q('#pn .mnf .ac').click();return[x,S.inv.marmita===n-1,S.fome>40]");ok('primeiro toque escolhe, o botão faz',all(r),r)
            r=await e(a,"document.querySelector('#pn [data-mna=\"4\"]').click();return[...document.querySelectorAll('#pn .mnl>button')].map(b=>b.classList.contains('fr'))");ok('o que dá para fazer vem na frente',any(r)and r==sorted(r),r)
            r=await e(a,"const S_=document.querySelector('#pn section'),b=S_.getBoundingClientRect(),o=[];for(let i=0;i<5;i++){document.querySelector(`#pn [data-mna=\"${i}\"]`).click();for(const x of S_.querySelectorAll('.mnt button,.mnf .ac,.qt button')){const c=x.getBoundingClientRect();if(c.width<30||c.height<34||c.right>b.right||c.bottom>b.bottom||x.scrollWidth>x.clientWidth+1)o.push([i,x.textContent,c.width|0,c.height|0])}}return o");ok('nenhum botão cortado ou pequeno',not r,r)
            if F:
                for i,n in((0,'comida'),(1,'material'),(2,'ferramenta'),(4,'fazer')):
                    await e(a,f"document.querySelector('#pn [data-mna=\"{i}\"]').click()");await a.wait_for_timeout(300);await a.screenshot(path=f'{F}/m_{n}.png')
                await e(a,"g.fecha();g.S.inv.madeira=12;g.S.inv.tabua=1;g.S.fila={};g.abre('banca')");await a.screenshot(path=f'{F}/m_banca.png')
            await e(a,"g.fecha();S.fila={};S.inv.madeira=8;g.abre('banca');document.querySelector('#pn [data-mnq=\"t\"]').click();document.querySelector('#pn .mnf .ac').click()")
            ok('manda fazer várias de uma vez',await e(a,"return g.filaB('banca').length===4&&S.inv.madeira===0"),await e(a,"return g.filaB('banca').length"))
            r=await e(a,"S.fila.banca[0].h=0;for(const k in S.inv)S.inv[k]=0;S.inv.pedra=29;g.desenha&&g.desenha();document.querySelector('#pn [data-mna=\"1\"]').click();const b=document.querySelector('#pn .mnf .ac');return[b.textContent,b.disabled]");ok('pronto, mas mochila cheia: não pega',r==['Mochila cheia',True],r)
            r=await e(a,"S.inv.pedra=0;document.querySelector('#pn [data-mna=\"1\"]').click();document.querySelector('#pn .mnf .ac').click();return[S.inv.tabua,g.filaB('banca').length]");ok('com espaço, pega e vai para a mochila',r==[3,3],r)
            ok('sem erro',not(A[2]or B[2]),A[2]+B[2]);print(sum(R),'de',len(R))
    finally:br.kill()
asyncio.run(main())
