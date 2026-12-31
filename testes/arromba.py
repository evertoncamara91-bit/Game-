# Arrombar à vista: quem está perto vê a pessoa ajoelhada na fechadura, com a gazua na mão. Dois jogadores. Uso: python3 testes/arromba.py [foto.jpg]
import sys,asyncio,os,subprocess,time
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from pt import *
R=[];F=[]
def ok(t,c,x=''):R.append((t,bool(c)));print('ok ' if c else 'RUIM',t,x if not c else '')
P="[...__g.JPS.values()][0]"
LUG={'cofre da igreja':"gira(20);const p=g.locI(0,-5.95);S.eu.x=p[0];S.eu.z=p[1];gira(2);g.abreGz('cofre',1.35,()=>window.abriu=1,'igr')",
'porta da casa':"const s=g.CASC[1],p=s.saida();S.eu.x=p[0];S.eu.z=p[1];gira(2);g.portaC(s);g.gazC()",
'porta com escada':"const s=g.CASC[2],p=s.saida();S.eu.x=p[0];S.eu.z=p[1];gira(2);g.portaC(s);g.gazC()",
'senha da porta':"const s=g.CASC[3],p=s.saida();S.eu.x=p[0];S.eu.z=p[1];gira(2);g.portaC(s)",
'cofre do banco':"S.eu.x=g.BCP[0];S.eu.z=g.BCP[1];gira(2);g.abreGz('cofre',1.6,()=>0,'bco')",
'baú da ilha':"S.eu.x=g.BAU[0]+1.6;S.eu.z=g.BAU[1];gira(2);g.bauT('ilh',()=>0);g.gazC()",
'baú de dentro da casa':"const s=g.CASC[1],p=s.saida();S.eu.x=p[0];S.eu.z=p[1];gira(2);g.entraS(s);const v=s.vasc[1],q=g.locS(s,v[1],v[2]);S.eu.x=q[0];S.eu.z=q[1];gira(2);g.bauT('bc1',()=>0);g.gazC()"}
async def main():
    br=subprocess.Popen(['node',D+'/correio.mjs']);time.sleep(1.5)
    try:
        async with async_playwright() as p:
            A=await abre(p);B=await abre(p);a,b=A[1],B[1]
            for q,n in((a,'Everton'),(b,'Zeca')):
                await q.evaluate("n=>{const g=__g;g.ROT.on=0;window.__para=true;g.comeca();g.S.per={...(g.S.per||{bb:5,cc:0x2b1c14}),nome:n};g.S.dia=3;g.S.h=1;g.poeC_('sol',40);g.JJB.splice(0,9,'ws://localhost:8790');window.gira=(k=3)=>{for(let i=0;i<k;i++)g.quadro(1/30);g.corpoTeste()};gira(4)}",n)
            async def segue(n=6,k=3,ps=110):
                for _ in range(n):
                    for q in(a,b):await q.evaluate(f"gira({k})")
                    await a.wait_for_timeout(ps)
            async def foto(q,alvo):
                await q.evaluate("n=>{const g=__g,o="+alvo+",P=o.position,r=o.rotation.y,k=window.lado||1.9;const oc=g.cam;oc.position.set(P.x+Math.cos(r)*k-Math.sin(r)*.5,P.y+1.35,P.z-Math.sin(r)*k-Math.cos(r)*.5);oc.lookAt(P.x+Math.sin(r)*.3,P.y+.65,P.z+Math.cos(r)*.3);oc.updateMatrixWorld()}",0)
                await q.evaluate(FOTO.replace("__g.R.render(__g.den?__g.casa:__g.scene,__g.cam)","__g.pinta(.03)"));await q.screenshot(path='/tmp/ar.png');await q.evaluate("document.getElementById('foto')?.remove()");F.append(Image.open('/tmp/ar.png').convert('RGB').resize((844,390)))
            for q in(a,b):await q.evaluate("__g.entraJJ('polvo88')")
            await a.wait_for_timeout(2500);await segue(14)
            ok('os dois se veem',await b.evaluate(f"!!({P}&&{P}.o)"))
            for n,js in LUG.items():
                await a.evaluate("()=>{const g=__g,S=g.S;S.inv.gazua=9;g.fecha();if(g.SL)g.saiS();S.h=1;S.proc=null;"+js+"}")
                await b.evaluate("([x,z])=>{const S=__g.S;S.eu.x=x+2.6;S.eu.z=z+2.6;gira(2)}",await a.evaluate("[__g.S.eu.x,__g.S.eu.z]"))
                if 'dentro' in n:await b.evaluate("()=>{const g=__g,s=g.CASC[1],p=s.saida();g.S.eu.x=p[0];g.S.eu.z=p[1];gira(2);g.entraS(s);gira(2)}")
                elif 'igreja' in n:await b.evaluate("()=>{const g=__g;if(g.SL)g.saiS();const p=g.locI(0,-2.5);g.S.eu.x=p[0];g.S.eu.z=p[1];gira(2)}")
                await segue(16)
                x=await a.evaluate("(()=>{const c=__g.CHZ,P=__g.eu.position;return c&&{z:c.z,id:c.id,p:P.toArray(),r:__g.S.eu.r,l:c.l}})()")
                y=await b.evaluate(f"(()=>{{const p={P},o=p.o;return {{z:p.e.z,a:p.e.a,src:o.av.src,p:o.g.position.toArray(),v:o.g.visible,tz:!!(o.tz&&o.tz.visible)}}}})()")
                print('   ',n,x,y)
                ok(n+': quem abre se ajoelha',x and x['id']=='fixing-kneeling')
                ok(n+': o amigo vê a mesma pose no mesmo lugar',x and y['v'] and y['src']=='fixing-kneeling' and max(abs(i-j) for i,j in zip(x['p'],y['p']))<.25,[x,y])
                ok(n+(': sem ferramenta na mão' if n.startswith('senha') else ': gazua na mão'),y['tz']==(not n.startswith('senha')))
                if len(sys.argv)>1:await b.evaluate("([x,z])=>{const S=__g.S;S.eu.x=x;S.eu.z=z;__g.quadro(.001);__g.eu.visible=false}",[x['p'][0],x['p'][2]] if x else [0,0]);await foto(b,P+'.o.g');await b.evaluate("__g.eu.visible=true")
            # o que a mão faz acompanha a tela da gazua
            await a.evaluate("()=>{const g=__g;g.fecha();gira(2);g.S.inv.gazua=9;const p=g.locI(0,-5.95);g.S.eu.x=p[0];g.S.eu.z=p[1];g.abreGz('cofre',1,()=>window.abriu=1,'igr');gira(2)}");await segue(8)
            z0=await b.evaluate(P+".zz");await a.evaluate("()=>{const G=__g.GZN;__g.apertaZ(true);G.dedo=true;for(let n=0;G.h>8&&n<200;n++){__g.moveZ(0,2);__g.quadro(1/60)}for(let n=0;G.px<330&&n<300;n++){__g.moveZ(3,0);__g.quadro(1/60)}}");await segue(8);z1=await b.evaluate(P+".zz")
            ok('enfiou a gazua: a mão avança para o amigo também',z1[1]>z0[1]+.3 and z1[5]==1,[z0,z1])
            await a.evaluate("()=>{__g.GZN.ten=1.2;const G=__g.GZN;G.cai={t:-1,x:G.px,h:G.h}}");await segue(5);ok('gazua quebrada: o amigo vê a mão recuar sem ela',await b.evaluate(f"{P}.e.z[6]===1&&!{P}.o.tz.p.visible"))
            await a.evaluate("__g.fecha()");await segue(8);y=await b.evaluate(f"[{P}.e.z,{P}.o.av.src,{P}.o.tz.visible]");ok('fechou a tela: levanta e guarda a gazua',not y[0] and y[1]!='fixing-kneeling' and not y[2],y);ok('e quem abriu também',await a.evaluate("!__g.CHZ&&__g.AVS&&!([...__g.AVS].find(o=>o.g===__g.eu).tz.visible)"))
            # quem entra no meio
            await b.evaluate("__g.saiJJ&&__g.saiJJ()");await a.evaluate("()=>{const g=__g;g.abreGz('cofre',1,()=>0,'igr');gira(2)}");await segue(4);await b.evaluate("__g.entraJJ('polvo88')");await b.wait_for_timeout(2000);await segue(14);ok('quem entra no meio já vê',await b.evaluate(f"!!({P}&&{P}.e.z&&{P}.o.av.src==='fixing-kneeling')"))
            # recado estragado não derruba
            ok('sem erro',not A[2] and not B[2],[A[2][:1],B[2][:1]])
            if len(sys.argv)>1:
                o=Image.new('RGB',(844*2,390*((len(F)+1)//2)))
                for i,m in enumerate(F):o.paste(m,(i%2*844,i//2*390))
                o.save(sys.argv[1],quality=88)
            await A[0].close();await B[0].close()
    finally:br.kill()
    print(sum(c for _,c in R),'de',len(R))
asyncio.run(main())
