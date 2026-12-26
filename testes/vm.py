import asyncio,sys,json,base64,io,os
from PIL import Image
from playwright.async_api import async_playwright
async def go(F,sai,cols=3):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        pg=await b.new_page(viewport={'width':900,'height':700});pg.on("pageerror",lambda e:print("ERR",str(e)[:500]))
        async def r(route):
            u=route.request.url;i=u.find('three@');q=u[i:].split('/',1)[1].split('?')[0];await route.fulfill(path=__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"node_modules/three/")+q,content_type='text/javascript')
        await pg.route("**/*three@*/**",r);await pg.goto("http://localhost:8771/ver.html");await pg.wait_for_function("window.ok",timeout=60000);I=[]
        for f in F: I.append(Image.open(io.BytesIO(base64.b64decode((await pg.evaluate("a=>foto(...a)",f)).split(',')[1]))))
        await b.close()
    w,h=I[0].size;n=(len(I)+cols-1)//cols;o=Image.new('RGB',(w*cols,h*n))
    for i,m in enumerate(I): o.paste(m,(i%cols*w,i//cols*h))
    o.save(sai,quality=88);print(o.size)
if __name__=='__main__': asyncio.run(go(json.load(open(sys.argv[1])),sys.argv[2],int(sys.argv[3])))
