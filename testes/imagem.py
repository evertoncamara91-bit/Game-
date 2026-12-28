import sys,asyncio;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from pt import *
# níveis da imagem: botão, descida automática, giro da tela, placa que falha, troca de cena
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(n,c,x='')=>R.push([c?'ok ':'FALHA',n,x]),q=(n)=>{for(let i=0;i<n;i++){g.quadro(1/30);g.pinta(1/30)}},esp=n=>new Promise(r=>setTimeout(r,n)),x=g.R.getContext(),cor=()=>{g.pinta(1/60);const b=new Uint8Array(4),w=x.drawingBufferWidth,h=x.drawingBufferHeight;let t=0;for(const [a,c] of [[.5,.5],[.2,.8],[.8,.3]]){x.readPixels(w*a|0,h*c|0,1,1,x.RGBA,x.UNSIGNED_BYTE,b);t+=b[0]+b[1]+b[2]}return t};window.__para=true;
const B=document.getElementById('img_');ok('começa em giz',g.GF.giz&&g.GF.modo==='giz',B.textContent);B.click();ok('começa automática, no bonito',g.GF.modo==='auto'&&g.GF.n===1,B.textContent);
const t=[];for(let i=0;i<5;i++){B.click();t.push(B.textContent+g.GF.n);await esp(5);ok('imagem não fica preta: '+B.textContent,cor()>60)}ok('botão passa pelos cinco',t.join()==='Imagem: leve0,Imagem: bonito1,Imagem: máximo2,Imagem: giz de cera0,Imagem: automática1',t.join());
g.comeca();S.per=S.per||{};S.h=10;S.chuva=0;q(5);ok('jogo aparece',cor()>60);
ok('desce sozinha',g.caiG()&&g.GF.n===0&&localStorage.getItem('mare_imga')==='0'&&!g.caiG());ok('leve aparece',cor()>60);
g.GF.modo='2';g.nivelG(2);ok('escolha do dono não desce',!g.caiG()&&g.GF.n===2);
S.eu.x=6;S.eu.z=228;q(6);ok('reflexo ligado na praia',g.RFX.k.value>.3&&!!g.RFX.t.value,g.RFX.k.value.toFixed(2));S.eu.x=-9;S.eu.z=45;q(40);ok('reflexo desligado longe da água',g.RFX.k.value===0);
const v=g.scene.children.filter(o=>o.visible).length;S.eu.x=6;S.eu.z=228;q(4);ok('sombra continua atualizando',g.R.shadowMap.autoUpdate);
S.chuva=2;q(4);ok('chuva',cor()>60);S.chuva=0;S.h=22;q(30);ok('noite',cor()>5);S.h=10;
S.eu.x=0;S.eu.z=-9.5;q(5);g.entra();await esp(900);q(20);ok('dentro de casa',g.den&&cor()>60);g.sai();await esp(900);q(5);ok('de volta para fora',!g.den&&cor()>60);
g.GF.pode=false;g.nivelG(2);ok('placa sem recurso fica no leve',g.GF.n===0&&cor()>60);ok('sem erro da placa',x.getError()===0);return R}"""
async def main():
    async with async_playwright() as p:
        b,pg,errs=await abre(p,w=500,h=240);av=[];pg.on("console",lambda m:av.append(m.text[:600]) if ('THREE' in m.text or 'WebGL' in m.text) else None)
        r=await pg.evaluate(JS);[print(*l) for l in r];await pg.set_viewport_size({"width":700,"height":330});await pg.wait_for_timeout(200)
        print(await pg.evaluate("()=>{const g=__g;g.GF.pode=true;g.nivelG(1);g.pinta(.01);g.pinta(.01);return ['girou',g.R.getContext().getError(),g.R.domElement.width]}"))
        await pg.reload();await pg.wait_for_function("window.pronto===true",timeout=90000);print('lembra do nível',await pg.evaluate("()=>document.getElementById('img_').textContent"))
        print(sum(l[0]=='ok ' for l in r),'de',len(r),errs,av[:4]);await b.close()
asyncio.run(main())
