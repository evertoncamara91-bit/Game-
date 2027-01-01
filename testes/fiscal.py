# O fiscal do servidor: preços em dia com o jogo, dinheiro inventado é cortado, item inventado volta, jogo honesto passa. Uso: python3 testes/fiscal.py [grava]
import sys,asyncio,os,subprocess,json,time
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from pt import *
R=[]
def ok(t,v,x=''):R.append(bool(v));print('ok  ' if v else 'RUIM',t,x if not v else '')
async def main():
    for e in ['','-wal','-shm']:
        if os.path.exists('/tmp/dg-f.db'+e):os.remove('/tmp/dg-f.db'+e)
    s=None
    try:
        async with async_playwright() as p:
            b,a,er=await abre(p);t=json.dumps(await a.evaluate("__g.TABP()"),ensure_ascii=False,indent=0,sort_keys=True).replace('\n','');f=D+'/../servidor/precos.mjs';t='// gerado por testes/fiscal.py grava: preços do jogo para o fiscal\nexport default '+t+';\n'
            if 'grava' in sys.argv:open(f,'w',encoding='utf8').write(t)
            ok('preços do servidor em dia (se não: python3 testes/fiscal.py grava)',os.path.exists(f) and open(f,encoding='utf8').read()==t)
            s=subprocess.Popen(['node','node.mjs'],cwd=D+'/../servidor',env={**os.environ,'PORTA':'8793','BANCO':'/tmp/dg-f.db','ORIGENS':'http://localhost:8771'},stdout=subprocess.DEVNULL);time.sleep(1.5)
            cx=await b.new_context(viewport={'width':844,'height':390});await cx.route("https://cdn.jsdelivr.net/**",lambda r:r.fulfill(path=D+"/node_modules/three/"+r.request.url.split("three@0.160.0/")[1],content_type="application/javascript"));await cx.add_init_script("window.__srv='http://localhost:8793'");q=await cx.new_page();e2=[];q.on('pageerror',lambda e:e2.append(str(e)))
            async def pronto():await q.wait_for_function("window.pronto===true",timeout=120000)
            await q.goto('http://localhost:8771/index.html#debug');await pronto()
            await q.evaluate("()=>{window.__para=true;__g.ROT.on=0;__g.comeca();__g.S.per={...(__g.S.per||__g.FICHA()),nome:'Fis'};for(let i=0;i<5;i++)__g.quadro(.03)}")
            r=await q.evaluate("()=>{const d=__g.S.din;const b=document.createElement('button');b.dataset.t='1';document.querySelector('#pn').append(b);b.click();b.remove();return[d,__g.S.din]}");ok('botão de teste não dá nada no site',r[0]==r[1],r)
            r=await q.evaluate("async()=>{const g=__g;const r=await g.svP('cria',{u:'fiscalx',s:'senha-boa-1'});Object.assign(g.CTU,{u:r.u,token:r.token,r:0});localStorage.setItem('mare_conta',JSON.stringify(g.CTU));g.S.din=300;g.salvar_();await g.mandaSv(1);return[g.CTU.r,g.S.din]}");ok('jogo honesto entra inteiro',r==[1,300],r)
            r=await q.evaluate("async()=>{const g=__g;g.S.din+=800;g.S.inv.ferro+=10;g.salvar_();await g.mandaSv();return[g.CTU.r,g.S.din]}");ok('ganho normal passa',r==[2,1100],r)
            r=await q.evaluate("async()=>{const g=__g;g.S.din=5000000;g.salvar_();await g.mandaSv();const b=await g.svP('busca',{token:g.CTU.token});return[g.S.din,JSON.parse(JSON.parse(b.d).mare_v1).din]}");ok('cinco milhões inventados são cortados no aparelho e no servidor',r[0]==r[1] and r[0]<21000,r)
            await q.evaluate("()=>{const g=__g;for(let i=0;i<9;i++)g.S.fr.l.push(g.novaNau('combate'));g.S.inv.ferro=9000;g.S.din=0;g.salvar_();g.mandaSv()}");await q.wait_for_timeout(2500);await pronto()
            r=await q.evaluate("[__g.S.fr.l.length,__g.S.inv.ferro,__g.S.din]");ok('navios e ferro inventados: o jogo volta ao ponto conferido',r[0]<3 and r[1]<30 and r[2]>1000,r)
            r=await q.evaluate("async()=>{const g=__g;g.S.din=-50;g.S.vida=100;g.S.inv.ferro=-3;localStorage.setItem('mare_v1',JSON.stringify(g.S));await g.mandaSv();const b=JSON.parse(JSON.parse((await g.svP('busca',{token:g.CTU.token})).d).mare_v1);return[b.din,b.inv.ferro]}");ok('número negativo vira zero',r==[0,0],r)
            ok('sem erro',not er and not e2,[er,e2]);await b.close()
    finally:
        if s:s.kill()
    print(sum(R),'de',len(R))
asyncio.run(main())
