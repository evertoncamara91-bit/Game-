# frota: jogo novo, compras, avaria, água, reparos, naufrágio, reboque, porão, balas, navio inimigo, rendição, save antigo
import asyncio,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import pt
from playwright.async_api import async_playwright
PRE="()=>{const g=__g,S=g.S;window.__para=true;const q=(n,d=.03)=>{for(let i=0;i<n;i++)g.quadro(d)},$=i=>document.getElementById(i);"
AB="const embarca=(z)=>{S.bordo={x:0,z,r:0,l:1};document.body.classList.add('bordo','leme')};"
T=[
("jogo novo começa sem barco","g.S.fr.l.length=0;S.fr.at=-1;S.din=40;S.meta=0;g.comeca();q(20);return S.fr.l.length===0&&!S.bordo"),
("sem barco: nada de subir a bordo no cais","S.eu.x=6;S.eu.z=264.5;q(30);return !g.acoes||!JSON.stringify(g.acoes().map(a=>a.t)).includes('Subir a bordo')"),
("$40 não compra o botinho","g.acFr('compra:bote');return S.fr.l.length===0&&S.din===40"),
("compra o botinho e ele aparece no cais","S.din=160;g.acFr('compra:bote');q(10);return S.din===10&&S.fr.at===0&&g.C.k==='bote'&&Math.abs(S.nav.x-6)<1"),
("sobe no botinho pela ação","S.eu.x=6;S.eu.z=264.5;S.eu.r=0;q(20);const a=g.acoes().find(a=>a.t==='Subir a bordo');if(!a)return 'sem ação';a.f();return 'espera'"),
("está sentado no botinho","q(20);return !!S.bordo&&g.nauA().k==='bote'"),
("rema e anda","const a=[S.nav.x,S.nav.z];g.CAM.yaw=0;g.J.y=1;q(300);g.J.y=0;return Math.hypot(S.nav.x-a[0],S.nav.z-a[1])>15||[S.nav.x-a[0],S.nav.z-a[1],g.NAU.v]"),
("botinho sem canhão: botão escondido",AB+"q(20);return document.body.classList.contains('semcanhao')&&getComputedStyle($('arma')).display==='none'"),
("troca pelo barco de uma vela","Object.assign(S.nav,{x:6,z:268});S.bordo=null;document.body.classList.remove('bordo','leme');S.din=1000;g.acFr('compra:barco');g.acFr('usa:1');q(5);return S.fr.at===1&&S.fr.l[0].st==='doca'&&g.C.k==='barco'"),
("instala canhão no barco","g.acFr('canh:');g.acFr('canh:');return g.nauA().n===1&&S.din===540"),
("barco navega",AB+"embarca(-2.7);Object.assign(S.nav,{x:-30,z:330,r:g.VTO.a+Math.PI*.2});g.CAM.yaw=S.nav.r;const a=[S.nav.x,S.nav.z];g.J.y=1;q(200);g.J.y=0;return Math.hypot(S.nav.x-a[0],S.nav.z-a[1])>20||g.NAU.v"),
("troca a bala","const a=g.nauA(),m=a.mu;g.trocaB();return a.mu!==m"),
("atira e gasta bala","g.zeraI();const a=g.nauA(),k='b'+a.mu,n=a[k];window.__n=n;$('arma').click();return 'espera'"),
("gastou uma bala","const a=g.nauA(),n=a['b'+a.mu];return n===window.__n-1||[window.__n,n]"),
("recarga impede segundo tiro","const a=g.nauA(),k='b'+a.mu,n=a[k];$('arma').click();q(5);return a[k]===n"),
("casco furado enche de água","const a=g.nauA();a.c=40;a.a=0;q(300);return a.a>.5&&a.a<8||a.a"),
("balde tira água","const a=g.nauA();a.a=30;g.zeraBld();g.acFr('balde');return a.a<=26.5"),
("tapa um furo por vez e gasta madeira","const a=g.nauA();S.prof={};a.c=45;a.fu=[[1,0,1,.9,0],[-1,0,1,.9,0]];S.inv.madeira=9;g.fimF(a.fu[0]);return g.furosA(a).length===1&&S.inv.madeira===7&&a.c>45||[a.c,S.inv.madeira]"),
("carpinteiro gasta menos madeira","const a=g.nauA();S.prof.carp=1;g.fimF(a.fu[1]);return g.furosA(a).length===0&&S.inv.madeira===6||[a.c,S.inv.madeira]"),
("porão respeita o limite","const a=g.nauA();a.p={};S.inv.madeira=500;for(let i=0;i<30;i++)g.acFr('poe:madeira');return a.p.madeira===100&&S.inv.madeira===400||a.p.madeira"),
("painel do barco abre no mar","$('barco').click();q(1);const o=g.temPainel()==='barco'&&$('pn').textContent.includes('Casco');g.fecha();return o"),
("fora do porto o estaleiro não conserta","const a=g.nauA();S.nav.x=20;S.nav.z=345;a.c=50;S.din=900;g.acFr('rev:');return a.c===50&&S.din===900"),
("no porto a revisão conserta","Object.assign(S.nav,{x:6,z:270});const a=g.nauA();g.acFr('rev:');return a.c===100&&a.v===100&&S.din<900"),
("troca de vela","const a=g.nauA(),d=S.din;g.acFr('vela:3');return a.vt===3&&S.din<d"),
("vende a carga do porão","const a=g.nauA(),d=S.din;a.p={rum:10};g.acFr('vporao:');return a.p.rum===0&&S.din===d+85"),
("naufrágio com seguro salva metade","const a=g.nauA();a.p={rum:20};a.sg=0;S.din=500;g.acFr('seg:1');Object.assign(S.nav,{x:-30,z:340});S.bordo||(S.bordo={x:0,z:-2.7,r:0,l:1});a.c=0;a.a=99.9;q(20);return 'espera'"),
("depois do naufrágio está em terra, sem barco","q(5);return !S.bordo&&S.fr.at===-1&&S.fr.l[1].st==='fundo'&&S.fr.l[1].p.rum===10&&g.praias().some(p=>Math.hypot(p[0]-S.eu.x,p[1]-S.eu.z)<2)||[!!S.bordo,S.fr.at,S.fr.l[1].st,S.fr.l[1].p,S.eu.x,S.eu.z,!!g.praias]"),
("reboque traz de volta avariado","S.din=500;g.acFr('reboca:1');return S.fr.at===1&&S.fr.l[1].c===25&&S.din===470"),
("vender pede dois toques","const n=S.fr.l.length;g.acFr('vende:0');const m=S.fr.l.length;g.acFr('vende:0');return m===n&&S.fr.l.length===n-1&&S.fr.at===0"),
("compra o navio médio","S.din=4000;g.acFr('compra:medio');g.acFr('usa:1');q(5);return g.C.k==='medio'&&g.nauA().n===6"),
("inimigo aparece e persegue",AB+"embarca(-8.24);Object.assign(S.nav,{x:-40,z:350,r:1.2});S.h=10;let ok=0;for(let i=0;i<30&&!ok;i++)ok=g.criaI('barco');const d=Math.hypot(g.INI.x-S.nav.x,g.INI.z-S.nav.z);q(500);const e=Math.hypot(g.INI.x-S.nav.x,g.INI.z-S.nav.z);return ok&&e<d||[ok,d,e,g.INI.st]"),
("ele atira e acerta às vezes","const a=g.nauA();a.c=100;a.v=100;let m=0;for(let k=0;k<14;k++){if(g.INI.st!=='caca')break;Object.assign(g.INI,{x:S.nav.x+Math.sin(S.nav.r+1.57)*28,z:S.nav.z+Math.cos(S.nav.r+1.57)*28,r:S.nav.r,v:0,rc:0});q(3);m++}return 'espera'"),
("dano recebido","q(60);const a=g.nauA();return a.c<100||a.v<100||a.m.some(m=>m<100)||[a.c,a.v]"),
("bala penetrante fura casco dele","g.INI.st==='caca'||g.criaI('medio');g.INI.st='caca';g.nauA().mu='p';g.INI.c=g.INI.vl=100;for(let k=0;k<4;k++){Object.assign(g.INI,{x:S.nav.x+Math.sin(S.nav.r+1.57)*30,z:S.nav.z+Math.cos(S.nav.r+1.57)*30,r:S.nav.r,v:0,rc:9});g.NAU.rc=0;g.CAM.yaw=S.nav.r+1.57;$('arma').click();q(2)}return 'espera'"),
("casco dele caiu","q(60);return g.INI.c<100||[g.INI.c,g.INI.vl,g.INI.st]"),
("rendição dele: saque entra no porão","g.INI.st==='caca'||g.criaI('medio');g.INI.carga={acucar:10,rum:5,tecido:0,especiaria:0};g.nauA().p={};g.rendeI();q(260);if(g.temPainel()!=='rend')return 'painel '+g.temPainel()+g.INI.st;g.acRend('saque');return g.nauA().p.acucar===10&&g.INI.st==='afunda'"),
("some depois de afundar","q(400);return !g.INI.st"),
("minha rendição: oferecer metade",AB+"for(let i=0;i<30&&g.INI.st!=='caca';i++)g.criaI('barco');const a=g.nauA();a.c=8;a.a=0;a.p={especiaria:20};q(3);const c=g.acoes().find(x=>/bandeira/.test(x.t));if(!c)return 'sem ação';c.f();q(200);if(g.temPainel()!=='rend')return g.temPainel();g.acRend('metade');return a.p.especiaria===10&&g.INI.st==='foge'"),
("reboque pelo painel no mar","g.zeraI();S.din=1000;g.abre('barco');g.acFr('reb');return 'espera'"),
("rebocado até o cais","q(5);return !S.bordo&&Math.abs(S.nav.x-6)<2&&S.din===700||[S.bordo,S.nav.x,S.din]"),
("save antigo ganha o navio","return 'velho'"),
]
async def main():
    async with async_playwright() as p:
        b,pg,errs=await pt.abre(p);ruim=[]
        for n,js in T:
            if n.startswith('save antigo'):
                await pg.evaluate("()=>{const s=JSON.parse(JSON.stringify(__g.S));delete s.fr;delete s.prof;s.bordo=null;s.meta=1;window.onpagehide=null;__g.S.fr=undefined;localStorage.setItem('mare_v1',JSON.stringify(s));window.__v=JSON.stringify(s)}")
                v=await pg.evaluate("window.__v");c=pg.context;p2=await c.new_page()
                await p2.add_init_script("localStorage.setItem('mare_v1',"+__import__('json').dumps(v)+")")
                p2.on("pageerror",lambda e:errs.append(str(e)));await p2.goto("http://localhost:8771/index.html#debug");await p2.wait_for_function("window.pronto===true",timeout=90000)
                r=await p2.evaluate("()=>{const S=__g.S;return S.fr.l.length===1&&S.fr.l[0].k==='medio'&&S.fr.at===0&&S.meta===3||[S.fr,S.meta]}")
            else:
                r=await pg.evaluate(PRE+js+"}")
                if r=='espera':await pg.wait_for_timeout(4200 if 'aufr' in n else 1600);r=True
            print('ok ' if r is True else 'RUIM',n,'' if r is True else r,flush=True)
            if r is not True:ruim.append(n)
        print(len(T)-len(ruim),'de',len(T),errs);await b.close()
asyncio.run(main())
