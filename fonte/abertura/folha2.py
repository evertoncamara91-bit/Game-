import sys;from base import *
async def main():
    async with async_playwright() as p:
        b,pg=await abre(p);L=[];N=sys.argv[2:] or await pg.evaluate("Object.keys(F.C).slice(10)")
        for n in N:
            await pg.evaluate("n=>F.vai(n)",n);s=await pg.evaluate("F.at.s")
            for k in range(4):L.append(img(await pg.evaluate("n=>{let u;for(let i=0;i<n;i++){const c=F.at;c.q&&c.q(F.t);F.passo(1/24);c.c(F.t);if(i==n-1)u=F.pinta(1/24)}return u}",max(1,int(s*24/4)-1))))
        W=480;h=int(W*L[0].height/L[0].width);o=Image.new('RGB',(W*4,h*len(N)))
        for i,m in enumerate(L):o.paste(m.resize((W,h)),(i%4*W,i//4*h))
        o.save(sys.argv[1],quality=86);print(N);await b.close()
asyncio.run(main())
