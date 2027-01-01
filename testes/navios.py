# Navios: escada livre, corda no mastro, mastro que cai com gente, canhões nos dois bordos, inimigo que não some, e o amigo vendo o mesmo estrago. Uso: python3 testes/navios.py [pasta das fotos]
import sys,asyncio,os,subprocess,time
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from pt import *
R=[];F=sys.argv[1] if len(sys.argv)>1 else None
FT=FOTO.replace("__g.R.render(__g.den?__g.casa:__g.scene,__g.cam)","__g.pinta(.03)")
def ok(t,c,x=''):R.append(bool(c));print('ok ' if c else 'RUIM',t,'' if c else x)
PRE="""n=>{const g=__g,S=g.S;window.__para=true;g.ROT.on=0;g.comeca();S.per={...(S.per||g.FICHA()),nome:n};S.cli={k:'sol',h:9999};S.chuva=0;S.h=11;S.ini=S.dia+9;S.fr.l.length=0;S.fr.at=-1;S.bordo=null;S.gado.length=0;g.JJB.splice(0,9,'ws://localhost:8790');for(const k in g.CLS)S.fr.l.push(g.novaNau(k,g.CLS[k].CANH.length));window.q=(n,d=1/30)=>{for(let i=0;i<n;i++)g.quadro(d)};
window.usa=(k,x=-20,z=345,r=.6)=>{S.vida=S.fome=S.sede=S.ene=95;const i=S.fr.l.findIndex(n=>n.k===k),a=S.fr.l[i];Object.assign(a,{c:100,v:100,a:0,p:{},fu:[],fv:[],st:'mar'});a.m=a.m.map(()=>100);g.PU=null;S.bordo=null;document.body.classList.remove('nada');q(1);g.noCais(i);Object.assign(S.nav,{x,z,r});S.bordo={x:0,z:g.CLS[k].lz,r:0,l:0};q(20);return a};
window.olho=(lx,ly,lz,ax,ay,az)=>{const V=g.cam.position.constructor;g.nv.updateMatrixWorld(true);const p=g.nv.localToWorld(new V(lx,ly,lz)),a=g.nv.localToWorld(new V(ax,ay,az));for(let i=0;i<14;i++)g.pinta(.5);g.cam.position.copy(p);g.cam.lookAt(a);g.cam.updateMatrixWorld()}}"""
async def main():
    br=subprocess.Popen(['node',D+'/correio.mjs']);time.sleep(1.5)
    try:
        async with async_playwright() as p:
            A=await abre(p);B=await abre(p);a,b=A[1],B[1];await a.evaluate(PRE,'Everton');await b.evaluate(PRE,'Zeca')
            e=lambda pg,j,*x:pg.evaluate("k=>{const g=__g,S=g.S;"+j+"}",*x)
            async def foto(pg,n,*v):
                if not F:return
                await pg.evaluate("v=>olho(...v)",list(v));await pg.evaluate(FT);await pg.screenshot(path=f'{F}/{n}.png');await pg.evaluate("document.getElementById('foto')?.remove()")
            G=['caravela','medio','nau','explora','combate']
            for k in G:
                r=await e(a,"usa(k);g.pinta(1);g.pinta(1);let n=0;g.nv.traverse(o=>{if(o.isMesh&&!o.isSkinnedMesh&&o.material.isMeshLambertMaterial&&!('GIZN' in (o.material.defines||{})))n++});return n",k);ok(k+': sem o risco do mar por cima',r==0,r)
                r=await e(a,"usa(k);const C=g.CSC[k],c=g.C;if(!C.run)return 9;let m=9;for(const q of c.CANH)if(q.s>0){const dz=q.position.z-.55*q.e-(C.zq+C.run);m=Math.min(m,dz)}return m",k);ok(k+': pé da escada do timão livre',r>.3,r)
                r=await e(a,"const s=g.C.sobe;return Math.min(...g.C.CANH.map(q=>Math.hypot(q.position.x-s[0],q.position.z-s[1])))",k);ok(k+': quem embarca não nasce dentro do canhão',r>.85,r)
                r=await e(a,"const a=g.nauA(),n=a.n;a.n=2;g.vesteN(k);const s=g.C.CANH.filter(q=>q.visible).map(q=>q.s);a.n=n;g.vesteN(k);return s.join()",k);ok(k+': dois canhões, um em cada bordo',r in('-1,1','1,-1'),r)
                r=await e(a,"const a=g.nauA();S.bordo.x=0;S.bordo.z=g.C.gav.z-.6;q(3);g.acoesPU([]).find(x=>/mastro/.test(x.t)).f();q(260);const y=g.EU.g.position.y;a.m[0]=0;q(200);return[y,!!S.bordo,!!g.PU,g.C.crd.every(c=>c.c.parent===g.C.MT[0]),g.C.MT[0].visible]",k);ok(k+': mastro cai, quem está na gávea vai para o mar e a corda some junto',r[0]>7 and not r[1] and not r[2] and r[3] and not r[4],r)
                if k in('nau','explora','combate'):ok(k+': tem três mastros que quebram',await e(a,"const a=usa(k);const n=a.m.length;a.m[2]=0;q(200);return n===3&&!g.C.MT[2].visible&&g.C.MT[0].visible",k))
                if k!='caravela':ok(k+': cabo some com o mastro da frente',await e(a,"const a=usa(k);const v=g.C.MT[0].est.visible;a.m[1]=0;q(200);return v&&!g.C.MT[0].est.visible",k))
            r=await e(a,"usa('medio',-20,360,1.5);let some=0,n=0;for(let v=0;v<8;v++){let o=0;for(let i=0;i<60&&!o;i++)o=g.criaI('medio');if(!o)continue;n++;for(let i=0;i<30*40&&g.INI.st==='caca';i++){g.INI.c=100;const A=g.nauA();A.c=A.v=100;A.a=0;A.m=A.m.map(()=>100);S.vida=95;g.quadro(1/30)}if(!g.INI.st)some++;g.zeraI()}return[some,n]");ok('inimigo não some no meio da luta',r[1]>5 and r[0]<=1,r)
            if F:
                await e(a,"usa('caravela');S.bordo.l=1;q(20)");await foto(a,'timao',3,5.2,-10.5,0,3.2,-5)
                await e(a,"const A=usa('medio');A.m[1]=0;A.c=45;q(200)");await foto(a,'toco',-9,7,12,0,3,2);await foto(a,'dentro',2.2,3.6,6,-3,1.8,0)
            for q_ in(a,b):await q_.evaluate("__g.entraJJ('mar7171')")
            await e(a,"usa('nau',-20,350,.6)");await e(b,"S.bordo=null;S.fr.at=-1;S.mont=false;Object.assign(S.eu,{x:-20,z:330,r:0})")
            async def segue(n=10,k=3):
                for _ in range(n):
                    for q_ in(a,b):await q_.evaluate(f"q({k})")
                    await a.wait_for_timeout(120)
            await a.wait_for_timeout(1500);await segue(20);await e(a,"const A=g.nauA();A.c=40;A.v=60;A.m[1]=0;A.n=4;A.fv=[[0,0,-2,.5]];q(5)");await segue(60)
            r=await e(b,"const p=[...g.JPS.values()][0],c=p.cs?.nau;return c&&[c.FU?.filter(m=>m.visible).length,c.MT[1].visible,c.CANH.filter(m=>m.visible).length,p.A.fv.length]");ok('amigo vê furos, mastro caído, canhões e vela rasgada',r and r[0]>2 and not r[1] and r[2]==4 and r[3]==1,r)
            await e(a,"const A=g.nauA();S.bordo.x=0;S.bordo.z=g.C.gav.z-.6;q(3);g.acoesPU([]).find(x=>/mastro/.test(x.t)).f();q(260)");await segue(16)
            y=await e(a,"return g.EU.g.position.y"),await e(b,"return [...g.JPS.values()][0].o.g.position.y");ok('amigo na gávea aparece na gávea',abs(y[0]-y[1])<.9,y)
            r=await e(a,"g.PU=null;const n=g.nauA();S.bordo={x:0,z:0,r:0,l:0};let o=0;for(let i=0;i<80&&!o;i++)o=g.criaI('medio');g.INI.m[0]=0;g.INI.c=50;const x=g.INI.x;g.abre('barco');q(60);const y=g.INI.x;g.fecha();return[o,x!==y]");ok('com amigo na sala o mar não para com a tela aberta',r==[True,True],r)
            await segue(24);r=await e(b,"const c=g.CLE.medio;return[g.INI.m[0],c.MT[0].visible,c.FU?.filter(m=>m.visible).length]");ok('amigo vê o inimigo com o mesmo estrago',r[0]==0 and not r[1] and (r[2]or 0)>0,r)
            ok('sem erro',not(A[2]or B[2]),A[2]+B[2]);print(sum(R),'de',len(R))
    finally:br.kill()
asyncio.run(main())
