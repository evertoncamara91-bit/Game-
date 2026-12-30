import sys,asyncio,base64,io,os
sys.path.insert(0,'/home/claude/game-/testes')
from playwright.async_api import async_playwright
from PIL import Image
import socket,subprocess,time
def serve():
    k=socket.socket()
    if k.connect_ex(('127.0.0.1',8781)):
        subprocess.Popen(['python3','-m','http.server','8781','-d','/home/claude/esboco'],start_new_session=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
    k.close()
serve()
async def abre(p,w=844,h=390):
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    c=await b.new_context(viewport={"width":w,"height":h},has_touch=True,is_mobile=True,device_scale_factor=1.5);pg=await c.new_page()
    pg.on("pageerror",lambda e:print('ERR',(e.stack or str(e))[:600]));pg.on("console",lambda m:print("C",m.text[:300]) if m.type=="error" and 'ERR_FAILED' not in m.text else None)
    async def route(r):
        u=r.request.url;i=u.find("three@0.160.0/");path="/home/claude/game-/testes/node_modules/three/"+u[i+14:]
        if i>0 and os.path.exists(path):await r.fulfill(path=path,content_type="application/javascript")
        else:await r.abort()
    await c.route("https://cdn.jsdelivr.net/**",route)
    await pg.goto("http://localhost:8781/index.html#debug");await pg.wait_for_function("window.pronto===true",timeout=90000)
    await pg.wait_for_function("__g.movOk",timeout=60000)
    for f in ('palco.js','cenas.js','cenas2.js','atelie.js'):
        if os.path.exists(f):await pg.add_script_tag(path=f)
    await pg.evaluate("()=>{window.F.id={corre:'run',carrega:'push',martela:'rope-pull',acena:'greeting',cai:'death-a'}}")
    return b,pg
def img(u):return Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB')
