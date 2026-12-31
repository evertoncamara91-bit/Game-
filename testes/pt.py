import asyncio, os, sys, json
from PIL import Image
W,H=844,390
from playwright.async_api import async_playwright
# menus novos: a ação fica na ficha do item; procurar pelo nome antigo abre a ficha certa
ACHA="()=>{__g.capT&&__g.capT(1e9);__g.S.cvo=1;const q=document.querySelector.bind(document);document.querySelector=s=>q(s)||(/^(#pn )?\\[data-/.test(s)&&__g.achaMN?__g.achaMN(s.replace('#pn ','')):null)}"
FOTO="()=>{const c=__g.R.domElement;__g.R.render(__g.den?__g.casa:__g.scene,__g.cam);let i=document.getElementById('foto');if(!i){i=new Image();i.id='foto';i.style.cssText='position:absolute;inset:0;width:100%;height:100%;pointer-events:none';c.after(i)}i.src=c.toDataURL('image/jpeg',.9);return i.decode()}"
async def abre(p,movel=True,w=W,h=H):
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--use-fake-device-for-media-stream","--use-fake-ui-for-media-stream","--autoplay-policy=no-user-gesture-required"])
    c=await b.new_context(viewport={"width":w,"height":h},has_touch=movel,is_mobile=movel,device_scale_factor=1.5)
    pg=await c.new_page();errs=[];pg.on("pageerror",lambda e:(errs.append((e.stack or str(e))[:700]),print('ERR',(e.stack or str(e))[:700])));pg.on("console",lambda m:print("C",m.text[:500]) if m.type=="error" and 'ERR_FAILED' not in m.text else None)
    async def route(r):
        u=r.request.url;i=u.find("three@0.160.0/");path=__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"node_modules/three/")+u[i+14:]
        if i>0 and os.path.exists(path):await r.fulfill(path=path,content_type="application/javascript")
        else:await r.abort()
    await c.route("https://cdn.jsdelivr.net/**",route);await c.route("https://fonts.googleapis.com/**",lambda r:r.abort())
    await pg.goto("http://localhost:8771/index.html#debug");await pg.wait_for_function("window.pronto===true",timeout=90000);await pg.evaluate(ACHA)
    await pg.evaluate("()=>{const g=__g;if(!g.S.fr.l.length){g.S.fr.l.push(g.novaNau('medio'));g.noCais(0);g.S.meta=2}}")   # testes começam com o navio
    return b,pg,errs
async def main():
    async with async_playwright() as p:
        b,pg,errs=await abre(p);C=json.load(open(sys.argv[1]));L=[]
        for i,(js,n) in enumerate(C):
            if js=='INICIO': await pg.wait_for_timeout(600);await pg.evaluate("()=>{window.__para=true;for(let i=0;i<4;i++)__g.quadro(.03)}")
            else: await pg.evaluate("n=>{const g=__g,S=g.S;window.__para=true;"+js+";for(let i=0;i<n;i++)g.quadro(.03)}",n)
            await pg.evaluate(FOTO);f=f'/tmp/pt{i}.png';await pg.screenshot(path=f);L.append(Image.open(f).convert('RGB'))
        w,h=L[0].size;k=2;o=Image.new('RGB',(w*k,h*((len(L)+1)//k)))
        for i,m in enumerate(L):o.paste(m,(i%k*w,i//k*h))
        o.thumbnail((2200,2600));o.save(sys.argv[2],quality=88);print(errs);await b.close()
if __name__=='__main__': asyncio.run(main())
