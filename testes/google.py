# O jogo montado como vai para os jogadores: travas do navegador, entrada com Google pela tela e modo Deus fechado. Uso: python3 testes/google.py [foto.png]
import asyncio,os,re,sys,subprocess,time,signal,shutil,urllib.request
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from playwright.async_api import async_playwright
class Q:  # as travas proíbem o eval que o playwright usa por dentro: fala direto com o navegador
    def __init__(s,q,c):s.q=q;s.c=c;s.er=[]
    def __getattr__(s,k):return getattr(s.q,k)
    async def evaluate(s,js):
        if re.match(r'(async)?\(\)=>',js):js='('+js+')()'
        r=await s.c.send('Runtime.evaluate',{'expression':js,'awaitPromise':True,'returnByValue':True})
        if 'exceptionDetails' in r:raise Exception(str(r['exceptionDetails'])[:600])
        return r['result'].get('value')
    async def espera(s,js,t=150):
        for _ in range(t*2):
            try:
                if await s.evaluate(js):return
            except Exception:pass
            await asyncio.sleep(.5)
        raise Exception('demorou: '+js)
R=[];P='http://localhost:8797'
def ok(t,v,x=''):R.append(bool(v));print('ok  ' if v else 'RUIM',t,x if not v else '')
async def main():
    shutil.rmtree('/tmp/dg-g',ignore_errors=True);G=subprocess.Popen(['node',D+'/google_falso.mjs']);v=['GOOGLE_ID:id','GOOGLE_SEGREDO:sg','GOOGLE_AUTH:http://localhost:8798/auth','GOOGLE_TOKEN:http://localhost:8798/token']
    s=subprocess.Popen(['node_modules/.bin/wrangler','dev','--cwd','..','--port','8797','--persist-to','/tmp/dg-g',*sum([['--var',x] for x in v],[]),'--show-interactive-dev-session=false'],cwd=D+'/../servidor',env={**os.environ,'DBG':'1','CI':'1','WRANGLER_SEND_METRICS':'false'},stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True)
    try:
        for _ in range(180):
            try:urllib.request.urlopen(P+'/api/vivo');break
            except Exception:time.sleep(1)
        async with async_playwright() as p:
            b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
            async def novo():
                cx=await b.new_context(viewport={'width':844,'height':390},has_touch=True,is_mobile=True);await cx.add_init_script("window.VP=[];document.addEventListener('securitypolicyviolation',e=>VP.push(e.violatedDirective+' '+e.blockedURI));window.__srv=location.origin");q=await cx.new_page();q=Q(q,await cx.new_cdp_session(q));q.on('pageerror',lambda e:q.er.append(str(e)));return q
            async def pronto(q):await q.espera("window.pronto===true")
            a=await novo();r=await a.goto(P+'/#debug');h=r.headers;ok('travas no ar',"script-src 'self' 'sha256" in h.get('content-security-policy','') and h.get('x-frame-options')=='DENY',h);await pronto(a);await a.wait_for_timeout(2500)
            ok('o jogo abre inteiro com as travas',await a.evaluate("VP")==[] and not a.er,[await a.evaluate("VP"),a.er])
            r=await a.evaluate("async()=>{const s=document.createElement('script');s.textContent='window.ruim=1';document.body.append(s);let f=0;try{await fetch('https://example.com/?roubo=1')}catch(e){f=1}await new Promise(k=>setTimeout(k,500));return[window.ruim||0,f,VP.length]}");ok('código de fora não roda e nada sai para outro site',r[0]==0 and r[1]==1 and r[2]>=2,r)
            async def conta(q):await q.espera("!!__g.CTV.g",20);await q.evaluate("__g.fechaF()");await q.wait_for_timeout(1200);await q.evaluate("__g.abreCad('co')");await q.wait_for_timeout(1200)
            await conta(a);ok('a tela oferece o Google',await a.evaluate("document.querySelectorAll('[data-f=ctgo]').length")==1,await a.evaluate("document.querySelector('#cadr').innerText"))
            if len(sys.argv)>1:await a.screenshot(path=sys.argv[1])
            await a.evaluate("document.querySelector('[data-f=ctgo]').click()");await a.wait_for_timeout(1500);await pronto(a);await a.espera("!!document.querySelector('form.kct')",30);ok('voltou do Google pedindo o nome, sem aviso no endereço','gok' not in a.url and await a.evaluate("__g.CTV.op")=='nome',a.url)
            
            if len(sys.argv)>1:await a.wait_for_timeout(2500);await a.screenshot(path=sys.argv[1].replace('.png','2.png'))
            await a.evaluate("()=>{const f=document.querySelector('form.kct');f.elements.u.value='Everton';f.requestSubmit()}");await a.wait_for_timeout(2000);ok('entrou com a conta nova',await a.evaluate("[__g.CTU.u,!!__g.CTU.token,__g.CTU.g]")==['everton',True,1],await a.evaluate("[JSON.stringify(__g.CTU),__g.CTV.ms]"))
            
            await a.goto(P+'/?x#debug#dono');await pronto(a);await conta(a);ok('não existe mais campo de dono',await a.evaluate("document.querySelectorAll('[data-ct=dono]').length")==0 and not await a.evaluate("__g.MUND.dono"))
            c=await novo();await c.goto(P+'/#debug');await pronto(c);await conta(c);await c.wait_for_timeout(500);await c.evaluate("document.querySelector('[data-f=ctgo]').click()");await c.wait_for_timeout(3000);await c.espera("!!__g.CTU.u",60);ok('outro aparelho, mesmo Google: mesma conta',await c.evaluate("__g.CTU.u")=='everton',await c.evaluate("JSON.stringify(__g.CTU)"));ok('sem erro',not a.er and not c.er,[a.er,c.er])
    finally:
        os.killpg(s.pid,signal.SIGTERM);G.kill()
    print(sum(R),'de',len(R))
asyncio.run(main())
