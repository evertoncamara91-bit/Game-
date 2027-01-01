# Jogo ligado ao servidor próprio: conta, jogo salvo em outro aparelho, sala e o mundo que o dono constrói, com física nos dois jogadores.
# Uso: python3 testes/servidor.py [foto.jpg]   (http://localhost:8771). O servidor sozinho: cd servidor && node teste.mjs node  e  node teste.mjs cloudflare
import asyncio,os,sys,subprocess,time,glob
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from pt import *
R=[]
def ok(t,v,x=''):R.append(bool(v));print('ok  ' if v else 'RUIM',t,x if not v else '')
BASE="n=>{window.__para=true;const g=__g,S=g.S;g.comeca();S.cli={k:'sol',h:9999};S.chuva=0;S.h=11;S.mont=false;S.band=S.dia+9;S.per={...(S.per||{bb:5,cc:0x2b1c14}),nome:n};window.gira=k=>{for(let i=0;i<k;i++){S.vida=S.fome=S.sede=100;g.quadro(1/30)}};window.vai=(x,z,r)=>{S.eu.x=x;S.eu.z=z;S.eu.r=r;g.CAM.yaw=r;gira(2);S.eu.x=x;S.eu.z=z;gira(1)};window.anda=(n,p)=>{g.J.y=1;for(let i=0;i<n;i++){if(p&&i%6===0)g.botaoP();gira(1)}g.J.y=0;gira(20);return[S.eu.x,S.eu.z,g.eu.position.y]};gira(4)}"
async def main():
    for f in glob.glob('/tmp/dg-jogo.db*'):os.remove(f)
    sv=lambda:subprocess.Popen(['node','node.mjs'],cwd=D+'/../servidor',env={**os.environ,'PORTA':'8793','BANCO':'/tmp/dg-jogo.db','CODIGO_DONO':'codigo-de-teste-123','MODO_DEUS':'ligado','ORIGENS':'http://localhost:8771'},stderr=subprocess.DEVNULL);s=sv();time.sleep(1.5)
    try:
        async with async_playwright() as p:
            async def novo(cx=None):
                b,pg,er=await abre(p);await pg.context.add_init_script("window.__srv='http://localhost:8793'");await pg.reload();await pg.wait_for_function("window.pronto===true",timeout=90000);return b,pg,er
            A=await novo();B=await novo();a,b=A[1],B[1];await a.evaluate(BASE,'Everton');await b.evaluate(BASE,'Zeca')
            async def segue(n=6,k=3,L=None):
                for _ in range(n):
                    for q in(L or(a,b)):await q.evaluate(f"gira({k})")
                    await a.wait_for_timeout(110)
            await segue(14);x,y=await a.evaluate("[__g.JJ.sala,__g.JPS.size]"),await b.evaluate("[__g.JJ.sala,__g.JPS.size]");ok('começou o jogo, os dois caem no mesmo mar aberto',x==y and x[0].startswith('mar') and x[1]==1,[x,y])
            # conta pela tela
            async def conta(q,op,u,s,r=None):
                await q.evaluate("op=>{const g=__g;g.CTV.op=op;document.querySelector('#cadr [data-f=\"aba:co\"]')?.click();if(!document.querySelector('form.kct')){g.abreCad('co')}}",op);await q.wait_for_selector('form.kct',timeout=8000,state='attached')
                await q.evaluate("([u,s,r])=>{const f=document.querySelector('form.kct');f.elements.u.value=u;f.elements.s.value=s;if(r)f.elements.r.value=r;f.requestSubmit()}",[u,s,r]);await q.wait_for_timeout(1500)
            await a.evaluate("__g.S.din=777");await conta(a,'cria','Everton','senha-boa-1');rec=await a.evaluate("__g.CTV.rec");ok('cria a conta pela tela e mostra o código de volta',len(rec)>10 and await a.evaluate("__g.CTU.u")=='everton',rec)
            if len(sys.argv)>1:await a.evaluate("()=>{window.__para=false}");await a.wait_for_timeout(500);await a.screenshot(path='/tmp/ct1.png');await a.evaluate("document.querySelector('[data-f=ctrec]').click()");await a.wait_for_timeout(300);await a.screenshot(path='/tmp/ct2.png');await a.evaluate("window.__para=true")
            await a.evaluate("async()=>{__g.CTV.rec='';__g.S.din=888;__g.salvar();await __g.mandaSv()}")
            C=await novo();c=C[1];await conta(c,'entra','everton','errada-errada');ok('senha errada avisa e não apaga o que foi escrito',await c.evaluate("[document.querySelector('#ctms').textContent,document.querySelector('form.kct').elements.u.value]")==['Nome ou senha errados.','everton'])
            await conta(c,'entra','everton','senha-boa-1');await c.wait_for_timeout(1500);await c.wait_for_function("window.pronto===true",timeout=90000);ok('aparelho novo recebe o jogo da conta',await c.evaluate("__g.S.din")==888 and await c.evaluate("__g.CTU.u")=='everton',await c.evaluate("__g.S.din"));await C[0].close()
            # dono do mundo
            r=await a.evaluate("async()=>{const g=__g;const r=await(await fetch('http://localhost:8793/api/dono',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({token:g.CTU.token,cod:'codigo-de-teste-123'})})).json();g.fechaF();g.religaSv();return r.dono}");await segue(16);ok('vira dono do mundo',await a.evaluate("__g.MUND.dono") and not await b.evaluate("__g.MUND.dono"),r)
            await conta(b,'cria','zeca','senha-do-zeca');await b.evaluate("()=>{__g.CTV.rec='';__g.fechaF&&__g.fechaF()}");await segue(14)
            g0=await a.evaluate("()=>{const g=__g;for(const [x,z] of [[-60,120],[-80,110],[60,110],[40,60],[-40,60],[0,120]]){let ok=1;const h=g.alt(x,z);for(let i=-9;i<=9;i+=1.5)for(let j=-9;j<=9;j+=1.5)if(Math.abs(g.alt(x+i,z+j)-h)>.6||!g.livreC(x+i,z+j,.5))ok=0;if(ok)return[x,z,h]}for(let x=-170;x<170;x+=6)for(let z=-150;z<170;z+=6){let ok=1;const h=g.alt(x,z);for(let i=-9;i<=9;i+=1.5)for(let j=-9;j<=9;j+=1.5)if(Math.abs(g.alt(x+i,z+j)-h)>.6||!g.livreC(x+i,z+j,.5))ok=0;if(ok)return[x,z,h]}}");X,Z,H=g0
            anda="([x,z,p])=>{vai(x,z+5,Math.PI);return anda(75,p)}"
            await b.evaluate("([x,z])=>vai(x,z+5,3.14)",[X,Z]);u=await b.evaluate(anda,[X,Z,0]);ok('sem parede passa',u[1]<Z-2,u)
            r=await b.evaluate("([x,z,h])=>__g.MUND.rabisca({p:[{id:'furado1',t:'bloco',x,y:h,z,e:[9,3,.3]}]})",g0);ok('quem não é dono não constrói',r['st']==403 and await b.evaluate("__g.MUND.on.size")==0,r)
            PE="([x,z,h])=>__g.MUND.rabisca({p:[{id:'parede1',t:'bloco',x,y:h-.5,z,r:0,e:[9,3.5,.3],c:0xb5653a},{id:'degrau1',t:'bloco',x,y:h-.3,z:z+3,r:0,e:[3,1,2],c:0x8a5a2e},{id:'teto1',t:'bloco',x,y:h+3,z:z-3,r:0,e:[9,.2,6],c:0x7a3b2e},{id:'barril1',t:'m:barril',x:x+6,y:h,z:z+3,r:1},{id:'nada1',t:'m:naoexiste',x,y:h,z}]})"
            r=await a.evaluate(PE,g0);await segue(6);ok('dono vê o rascunho, o outro não',r['st']==200 and await a.evaluate("__g.MUND.on.size")==4 and await b.evaluate("__g.MUND.on.size")==0,r)
            r=await a.evaluate("__g.MUND.publica()");await segue(8);ok('publicou: o outro recebe na hora',r['st']==200 and await b.evaluate("__g.MUND.on.size")==4,[r,await b.evaluate("__g.MUND.on.size")])
            for n,q in(('dono',a),('outro jogador',b)):
                u=await q.evaluate("([x,z])=>{vai(x+3.5,z+5,Math.PI);return anda(75,0)}",[X,Z]);w=await q.evaluate("([x,z])=>{vai(x+3.5,z+5,Math.PI);return anda(110,1)}",[X,Z]);ok(n+': a parede segura, andando e pulando',u[1]>Z+.3 and w[1]>Z+.3,[u,w,Z])
                u=await q.evaluate("([x,z])=>{vai(x,z+6.5,Math.PI);const g=__g;g.J.y=1;for(let i=0;i<120&&g.S.eu.z>z+3;i++){if(i%6===0)g.botaoP();gira(1)}g.J.y=0;gira(25);return[g.S.eu.x,g.S.eu.z,g.eu.position.y]}",[X,Z]);ok(n+': sobe no degrau baixo e fica em pé nele',abs(u[2]-H-.7)<.06,[u,H])
                u=await q.evaluate("([x,z])=>{vai(x-3,z-8,0);const r=anda(75,0);return r}",[X,Z]);ok(n+': anda debaixo do teto',u[1]>Z-3.5 and u[1]<Z and abs(u[2]-H)<.7,[u,Z,H])
                u=await q.evaluate("([x,z,h])=>{const T=__g.THREE,o=new T.Vector3(x+2,h+1.3,z+8),d=new T.Vector3(0,0,-1);return __g.raioT(o,d,40,0,false).t}",g0);ok(n+': a bala para na parede',6.5<u<8.2,u)
                u=await q.evaluate("([x,z])=>[__g.livreC(x+3,z,.3),__g.linhaC(x+3,z+3,x+3,z-3,.3)]",[X,Z]);ok(n+': morador e cavalo contornam',u==[False,False],u)
            if len(sys.argv)>1:
                await b.evaluate("([x,z])=>{vai(x+2,z+9,3.3);__g.CAM.d=11;__g.CAM.pit=.3;gira(40)}",[X,Z]);await b.evaluate(FOTO.replace("__g.R.render(__g.den?__g.casa:__g.scene,__g.cam)","__g.pinta(.03)"));await b.screenshot(path='/tmp/ct3.png');await b.evaluate("document.getElementById('foto')?.remove()")
                o=Image.new('RGB',(1688,780));[o.paste(Image.open(f'/tmp/ct{i+1}.png').convert('RGB').resize((844,390)),(i%2*844,i//2*390)) for i in range(3)];o.save(sys.argv[1],quality=86)
            await a.evaluate("([x,z,h])=>__g.MUND.rabisca({p:[{id:'degrau1',t:'bloco',x:x-20,y:h,z,e:[1,1,1]}],t:['parede1']})",g0);await a.evaluate("__g.MUND.publica()");await segue(8);u=await b.evaluate("([x,z])=>{vai(x+3.5,z+5,Math.PI);return anda(75,0)}",[X,Z]);ok('tirou a parede: o outro passa',u[1]<Z-2,u)
            await a.evaluate("__g.MUND.volta()");await segue(8);u=await b.evaluate("([x,z])=>{vai(x+3.5,z+5,Math.PI);return anda(75,0)}",[X,Z]);ok('desfez: a parede volta para o outro',u[1]>Z+.3,u)
            # servidor cai e volta
            s.kill();s.wait();await segue(8);ok('servidor caiu: o jogo segue e o mundo fica',await b.evaluate("__g.MUND.on.size")==4 and not await b.evaluate("__g.JJ.ws[0].ok"));s=sv();await segue(60);ok('servidor voltou: os dois se veem de novo',await b.evaluate("__g.JJ.ws[0].ok&&__g.JPS.size===1") and await a.evaluate("__g.MUND.dono"),[await b.evaluate("[__g.JJ.sala,__g.JPS.size,__g.JJ.erro]"),await a.evaluate("[__g.JJ.sala,__g.JPS.size,__g.JJ.erro]")])
            await b.reload();await b.wait_for_function("window.pronto===true",timeout=90000);ok('abriu de novo: o mundo já nasce construído',await b.evaluate("__g.MUND.on.size")==4)
            ok('sem erro',not A[2] and not B[2],[A[2],B[2]])
    finally:s.kill()
    print(sum(R),'de',len(R))
if __name__=='__main__':asyncio.run(main())
