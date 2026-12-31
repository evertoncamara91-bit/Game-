# Mergulho de cabeça: queda alta em água funda vai de cabeça; baixa, rasa ou em terra cai em pé; o outro jogador vê igual.
# Uso: python3 testes/mergulho.py [foto.jpg]   (http://localhost:8771)
import asyncio,os,sys,subprocess,time
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from pt import *
R=[]
def ok(t,v,x=''):R.append(bool(v));print('ok  ' if v else 'RUIM',t,x)
BASE="""()=>{window.__para=true;const g=__g,S=g.S;g.comeca();S.cli={k:'sol',h:9999};S.chuva=0;S.h=11;S.mont=false;S.band=S.dia+9;for(let i=0;i<5;i++)g.quadro(1/30);
 window.M={gavea(k){S.bordo=null;S.fr.l.length=0;S.fr.l.push(g.novaNau(k,6));g.noCais(0);Object.assign(S.nav,{x:60,z:330,r:.4});g.NAU.v=0;S.bordo={x:0,z:g.CLS[k].gav.z+.36,r:0,l:0};for(let i=0;i<4;i++)g.quadro(1/30);g.PU={k:'alto',m:1,ya:g.CLS[k].gav.y,y0:2,y1:g.CLS[k].gav.y,t:0};for(let i=0;i<3;i++)g.quadro(1/30)},
 // segue a queda até o fim e conta o que aconteceu
 segue(n=220,f){const r={cab:0,agua:0,fundo:9,pulo:0,fim:0,t:0};let y=g.eu.position.y,era=0;for(let i=0;i<n;i++){S.vida=S.vida;g.quadro(1/30);f&&f(i);const u=g.PU,Y=g.eu.position.y;if(u&&u.mc)r.cab=1;if(u&&u.k==='mergulho'){r.agua=1;r.fundo=Math.min(r.fundo,Y)}if(era&&Math.abs(Y-y)>.62)r.pulo=Math.max(r.pulo,Math.abs(Y-y));y=Y;era=!!u;if(!u&&i>3){r.t=i/30;break}}for(let i=0;i<8;i++){g.quadro(1/30);r.sal=Math.max(r.sal||0,Math.abs(g.eu.position.y-y));y=g.eu.position.y}r.nada=document.body.classList.contains('nada');r.y=y;return r}}}"""
async def main():
    async with async_playwright() as p:
        b,pg,er=await abre(p);v=pg.evaluate;await v(BASE)
        for _ in range(60):
            if await v('()=>{__g.quadro(1/30);return !!__g.MOVI[__g.CABM]}'):break
            await pg.wait_for_timeout(200)
        for k in ('caravela','medio','nau','explora','combate'):
            r=await v("k=>{M.gavea(k);__g.botaoP();return M.segue()}",k);ok('gávea ('+k+'): vai de cabeça, afunda e sai nadando',r['cab'] and r['agua'] and r['fundo']<-3.2 and r['nada'] and r['sal']<.35,r)
        cai="([x,z,h,v])=>{const g=__g,S=g.S;S.bordo=null;S.eu.x=x;S.eu.z=z;S.eu.r=0;S.vida=100;for(let i=0;i<3;i++)g.quadro(1/30);S.eu.x=x;S.eu.z=z;g.PU={k:'queda',ya:h,vy:1,vx:0,vz:v,t:0};const r=M.segue();r.vida=S.vida;return r}"
        r=await v(cai,[-60,330,3,2]);ok('altura média: cai em pé e nada',not r['cab'] and r['nada'],r)
        r=await v(cai,[-60,330,9,2]);ok('alto: de cabeça',r['cab'] and r['agua'] and r['nada'],r)
        r=await v(cai,[0,40,9,1]);ok('alto em terra: em pé, e machuca',not r['cab'] and not r['nada'] and r['vida']<100,r)
        z=await v("()=>{const g=__g;for(let z=225;z<300;z+=.5){const f=-1.15-g.alt(-60,z);if(f>1.3)return z}}");r=await v(cai,[-60,z,9,0]);ok('alto em água rasa: não vai de cabeça',not r['cab'],[z,r])
        r=await v("""()=>{const g=__g,T=g.THREE,S=g.S,G=new T.BoxGeometry(8,12,8),M_=new T.Matrix4().makeTranslation(-60,1,330);g.ROK.push({g:G,M:M_,x:-60,z:330,R:6});S.bordo=null;S.eu.x=-60;S.eu.z=327;S.eu.r=0;S.vida=100;for(let i=0;i<4;i++)g.quadro(1/30);const y0=g.eu.position.y;g.CAM.yaw=0;g.J.y=1;for(let i=0;i<200&&S.eu.z<333.3;i++)g.quadro(1/30);g.botaoP();let q=0;const r=M.segue(260,()=>{if(g.PU&&g.PU.k==='queda')g.J.y=0});g.J.y=0;r.y0=y0;g.ROK.pop();return r}""");ok('pedra alta: corre, pula da beira e vai de cabeça',r['y0']>6 and r['cab'] and r['agua'] and r['nada'] and r['pulo']<.75,r)
        r=await v("""()=>{const g=__g,S=g.S;S.eu.x=5;S.eu.z=250;S.eu.r=1.57;for(let i=0;i<4;i++)g.quadro(1/30);g.CAM.yaw=1.57;g.J.y=1;for(let i=0;i<6;i++)g.quadro(1/30);g.botaoP();const r=M.segue();g.J.y=0;r.x=S.eu.x;return r}""");ok('do cais: pulo comum, em pé',not r['cab'],r)
        if len(sys.argv)>1:
            F=[];await v("()=>{M.gavea('medio');__g.botaoP()}")
            for i in range(66):
                await v("()=>__g.quadro(1/30)")
                if i in (8,18,28,36,42,46,49,52,56,61):
                    await v("""()=>{const g=__g,P=g.S.eu,y=g.eu.position.y,s=Math.sin(P.r),c=Math.cos(P.r);g.pinta(.001);const k=g.cam.position.clone(),q=g.cam.quaternion.clone();const cy=Math.max(y+.9,-.2);g.cam.position.set(P.x+c*6.2+s*1.2,Math.max(cy+.4,0),P.z-s*6.2+c*1.2);g.cam.lookAt(P.x,Math.max(y+.9,-1.2),P.z);g.cam.updateMatrixWorld();g.scene.traverse(o=>{if(o.isMesh&&/water|agua/i.test(o.name))0});g.corpoTeste&&g.corpoTeste();g.pinta(.001);let i=document.getElementById('foto');if(!i){i=new Image();i.id='foto';i.style.cssText='position:fixed;inset:0;width:100%;height:100%;z-index:99999';document.body.appendChild(i)}i.src=g.R.domElement.toDataURL('image/jpeg',.9);g.cam.position.copy(k);g.cam.quaternion.copy(q);return i.decode()}""");await pg.screenshot(path='/tmp/m.png');m=Image.open('/tmp/m.png').convert('RGB');w,h=m.size;F.append(m.crop((int(w*.27),0,int(w*.73),h)).resize((388,390)))
            o=Image.new('RGB',(1940,780))
            for i,m in enumerate(F):o.paste(m,(i%5*388,i//5*390))
            o.save(sys.argv[1],quality=88)
        ok('sem erro',not er,er);await b.close()
        br=subprocess.Popen(['node',D+'/correio.mjs']);time.sleep(1.5)
        try:
            A=await abre(p);B=await abre(p);a,b=A[1],B[1]
            for q,n in((a,'Everton'),(b,'Zeca')):
                await q.evaluate(BASE);await q.evaluate("n=>{const g=__g;g.S.per={...(g.S.per||{bb:5,cc:0x2b1c14}),nome:n};g.JJB.splice(0,9,'ws://localhost:8790');g.S.eu.x=n==='Zeca'?-52:-60;g.S.eu.z=330;window.gira=k=>{for(let i=0;i<k;i++){g.quadro(1/30);g.corpoTeste()}};gira(3);g.entraJJ('polvo77')}",n)
            async def segue(n,k=2,ps=66):
                L=[]
                for _ in range(n):
                    await asyncio.gather(*[q.evaluate(f"gira({k})") for q in(a,b)]);await a.wait_for_timeout(ps);L.append(await b.evaluate("(()=>{const p=[...__g.JPS.values()][0];return p&&p.e?[p.e.a,+(p.at||0).toFixed(2),+p.y.toFixed(1),p.mg?1:0]:null})()"))
                return L
            await a.wait_for_timeout(2500);await segue(20);await a.evaluate("()=>{const g=__g,S=g.S;g.PU={k:'queda',ya:10,vy:2,vx:0,vz:2,t:0}}");L=[q for q in await segue(60) if q]
            c=[q for q in L if q[0]=='mergulho-cab'];ok('o amigo vê o mergulho de cabeça',len(c)>5 and max(q[1] for q in c)>1.3 and any(q[3] for q in c) and min(q[2] for q in c)<-3,c[::4]);ok('e depois vê nadando',L[-1][0] in('swim-idle','swim-fwd'),L[-1]);ok('sem erro nos dois',not A[2] and not B[2],[A[2],B[2]])
        finally:br.kill()
    print(sum(R),'de',len(R))
if __name__=='__main__':asyncio.run(main())
