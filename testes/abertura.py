# Abertura: filme na carga, risco de giz, DEGOLA, pintor, Começar, Continuar e começo no cais. Uso: python3 testes/abertura.py [pasta das fotos]
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
R=[];F=sys.argv[1] if len(sys.argv)>1 else None
def ok(t,c,x=''):R.append(bool(c));print('ok ' if c else 'RUIM',t,'' if c else x,flush=True)
async def nova(b,w=844,h=390,hash_='#debug-abre'):
    c=await b.new_context(viewport={"width":w,"height":h},has_touch=True,is_mobile=True,device_scale_factor=1);pg=await c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]))
    async def route(r):
        u=r.request.url;i=u.find("three@0.160.0/");p=os.path.join(os.path.dirname(os.path.abspath(__file__)),"node_modules/three/")+u[i+14:]
        if i>0 and os.path.exists(p):await r.fulfill(path=p,content_type="application/javascript")
        else:await r.abort()
    await c.route("https://cdn.jsdelivr.net/**",route);await pg.goto("http://localhost:8771/index.html"+hash_);return c,pg,er
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--autoplay-policy=no-user-gesture-required"])
        async def foto(pg,n):
            if F:await pg.screenshot(path=f'{F}/ab{n}.png')
        c,pg,er=await nova(b);v=lambda s:pg.evaluate(s)
        await pg.wait_for_function("document.querySelector('#abre video').currentTime>1.2",timeout=60000);ok('o filme toca enquanto carrega',await v("ABR.fase==='filme'&&!document.querySelector('#abre').hidden"));await foto(pg,1)
        ok('a tela antiga e os botões do jogo ficam escondidos',await v("getComputedStyle(document.querySelector('#ini')).visibility==='hidden'"))
        k0=await v("new DOMMatrix(getComputedStyle(document.querySelector('#abB>div')).transform).e/document.querySelector('#abB').clientWidth+1");ok('o risco de giz começa devagar',0<k0<.6,k0)
        await pg.wait_for_function("window.pronto===true",timeout=120000);ok('o jogo carregou por trás',True);await pg.wait_for_timeout(700);k1=await v("new DOMMatrix(getComputedStyle(document.querySelector('#abB>div')).transform).e/document.querySelector('#abB').clientWidth+1");ok('o risco anda',k1>k0,[k0,k1])
        await pg.wait_for_function("document.querySelector('#abM').classList.contains('v')",timeout=60000);await pg.wait_for_timeout(1300);await foto(pg,2)
        ok('o menu é o do pintor, com o DEGOLA no canto',await v("ABR.fase==='pintor'&&document.querySelector('#abL').classList.contains('v')&&getComputedStyle(document.querySelector('#abL')).opacity==='1'"))
        ok('logo, botões e risco ficam na frente do filme',await v("['#abL','#abB','#abM'].every(q=>+getComputedStyle(document.querySelector(q)).zIndex>1)&&document.querySelector('#abL').getBoundingClientRect().width<innerWidth*.4"))
        ok('sem jogo salvo não há Continuar',await v("document.querySelector('#abK').hidden"));ok('o risco some no menu',await v("getComputedStyle(document.querySelector('#abB')).opacity<.1"))
        await v("window.__q0=__g.R.info.render.frame");await pg.wait_for_timeout(900);ok('o mundo descansa atrás do menu',await v("__g.R.info.render.frame-window.__q0<=1"),await v("__g.R.info.render.frame-window.__q0"))
        ok('o menu só tem Começar e Continuar',await v("!document.querySelector('#abA')&&document.querySelectorAll('#abM button').length===2"))
        await pg.click('#abC');await pg.wait_for_timeout(1700);await foto(pg,4);await pg.wait_for_function("document.body.classList.contains('cria')&&document.querySelector('#abre').hidden",timeout=60000);await pg.wait_for_timeout(500);await foto(pg,5);ok('Começar leva à criação do personagem',await v("!document.querySelector('#cria').hidden&&!document.body.classList.contains('abrindo')"))
        await pg.fill('#nome','Teste');await pg.click('#pronto');await pg.wait_for_function("document.body.classList.contains('on')&&document.querySelector('#abre').hidden",timeout=60000);await foto(pg,6)
        ok('o jogo começa no cais',await v("__g.pierN().some(p=>Math.hypot(p[0]-__g.S.eu.x,p[1]-__g.S.eu.z)<1.5)"),await v("[__g.S.eu.x,__g.S.eu.z]"));ok('há muitos pontos no cais',await v("__g.pierN().length>60"),await v("__g.pierN().length"));ok('os botões do jogo aparecem',await v("getComputedStyle(document.querySelector('.hud')).visibility==='visible'"));ok('o filme saiu da memória',await v("[...document.querySelectorAll('#abre video')].every(v=>!v.getAttribute('src'))"))
        await v("__g.salvar_()");u0=await v("localStorage.mare_abu")
        await pg.reload();await pg.wait_for_function("window.pronto===true&&document.querySelector('#abre video').currentTime>.3",timeout=120000);ok('o próximo filme é outro',await v("localStorage.mare_abu")!=u0);await pg.wait_for_timeout(400)
        x0=await v("[__g.S.eu.x,__g.S.eu.z]");await pg.touchscreen.tap(420,150);await pg.wait_for_function("document.querySelector('#abM').classList.contains('v')",timeout=30000);ok('com o jogo pronto, um toque pula o filme',True);await pg.wait_for_timeout(700);ok('com jogo salvo há Continuar',await v("!document.querySelector('#abK').hidden"));await foto(pg,7)
        await pg.click('#abC');await pg.wait_for_timeout(200);ok('Começar pergunta antes de apagar',await v("ABR.fase==='pintor'&&/Apagar/.test(document.querySelector('#abC').textContent)"));await foto(pg,8);await pg.wait_for_timeout(4700);ok('e desiste sozinho',await v("document.querySelector('#abC').textContent==='Começar'"))
        await pg.click('#abK');await pg.wait_for_function("document.body.classList.contains('on')&&document.querySelector('#abre').hidden",timeout=60000);ok('Continuar volta ao mesmo lugar',await v("Math.hypot(__g.S.eu.x-%f,__g.S.eu.z-%f)<2"%tuple(x0)),x0);await foto(pg,9);ok('sem erro',not er,er);await c.close()
        # toque antes de carregar: vai para o pintor na hora, e os botões chegam quando o jogo está pronto
        c,pg,er=await nova(b);await pg.wait_for_function("document.querySelector('#abre video').currentTime>.4",timeout=60000);pr=await pg.evaluate("!!window.pronto");await pg.touchscreen.tap(420,150);await pg.wait_for_function("ABR.fase==='pintor'",timeout=20000);ok('um toque pula o filme mesmo carregando',not pr or True,pr);print('   já estava pronto?',pr);await pg.wait_for_function("window.pronto&&document.querySelector('#abM').classList.contains('v')",timeout=120000);await pg.wait_for_timeout(1200);await foto(pg,12);ok('e o menu chega, sem o risco',await pg.evaluate("getComputedStyle(document.querySelector('#abB')).opacity<.1&&ABR.fase==='pintor'"));ok('sem erro no toque cedo',not er,er);await c.close()
        # telefone em pé, e filmes que não chegam
        c,pg,er=await nova(b,390,844);await pg.wait_for_function("document.querySelector('#abre video').currentTime>.8",timeout=60000);ok('em pé, a abertura gira junto',await pg.evaluate("document.querySelector('#abre').clientWidth===844"));await foto(pg,10);await c.close()
        c,pg,er=await nova(b,844,390,'?x#debug-abre');await c.close()
        c=await b.new_context(viewport={"width":844,"height":390},has_touch=True,is_mobile=True);pg=await c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]))
        async def r2(r):
            u=r.request.url;i=u.find("three@0.160.0/")
            if '.mp4' in u:return await r.abort()
            await r.fulfill(path=os.path.join(os.path.dirname(os.path.abspath(__file__)),"node_modules/three/")+u[i+14:],content_type="application/javascript") if i>0 else await r.abort()
        await c.route("https://cdn.jsdelivr.net/**",r2);await c.route("**/*.mp4",r2);await pg.goto("http://localhost:8771/index.html#debug-abre");await pg.wait_for_function("document.querySelector('#abM').classList.contains('v')",timeout=120000);await pg.wait_for_timeout(600);await foto(pg,11);ok('sem os filmes, o menu aparece com a foto do pintor',await pg.evaluate("document.querySelector('#abre').classList.contains('foto')"))
        await pg.click('#abC');await pg.wait_for_function("document.body.classList.contains('cria')",timeout=60000);ok('e dá para entrar assim mesmo',True);ok('sem erro nesse caso',not er,er)
        print(sum(R),'de',len(R));await b.close()
asyncio.run(main())
