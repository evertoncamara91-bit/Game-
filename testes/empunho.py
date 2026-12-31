# Corpo armado: mãos presas na arma, pé que não patina, arma baixa ao correr, guardar, bandido e o outro jogador vendo igual.
# Uso: python3 testes/empunho.py [foto.jpg]
import sys,asyncio,os,subprocess,time
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from pt import *
R=[]
def ok(t,c,x=''):R.append(bool(c));print('ok ' if c else 'RUIM',t,x)
INI="""n=>{const g=__g,S=g.S;window.__para=true;g.comeca();S.per={...(S.per||{bb:5,cc:0x2b1c14}),nome:n};S.cli={k:'sol',h:9999};S.chuva=0;S.h=11;S.ima=0;S.mont=false;S.band=S.dia+9;for(const n of g.BN)g.scene.remove(n.g);g.BN.length=0;S.arm.q={bala:1,cartucho:1};S.inv.bala=S.inv.cartucho=90;
window.q=(n,dt=.03)=>{for(let i=0;i<n;i++){g.quadro(dt);g.corpoTeste()}};window.lugar=()=>{g.J.x=g.J.y=0;S.eu.x=-20;S.eu.z=150;g.CAM.yaw=2.2;S.vida=100;g.MI.fogo=false;g.MI.sb=0;q(30)};
window.arma=(k,l=[k])=>{if(g.MI.on)g.guarda();q(20);S.arm.tem=l;S.arm.sel=k;S.arm.d={};S.arm.p={revolver:6,espingarda:2,carabina:7,precisao:5};g.sacar();q(40)};
window.mede=(n,o=g.EU,W=null)=>{const a=o.av,I=g.IXA,Q=[];let es=0,a0=null,sk=0,m=0,an=null,dh=0;for(let i=0;i<n;i++){q(1);const P=a.P,G=a.arG,qi=a.arQ,L=[0,1,2].map(j=>P[I['hand.L']*3+j]-G[j]),l=LPq(qi,L);a0||=l;es=Math.max(es,Math.hypot(...l.map((v,j)=>v-a0[j])));const c=Math.cos(o.g.rotation.y),s=Math.sin(o.g.rotation.y),p=o.g.position,F=['L','R'].map(k=>{const j=I['toe.'+k]*3,x=P[j]*o.g.scale.x,z=P[j+2]*o.g.scale.x;return[p.x+c*x+s*z,P[j+1],p.z-s*x+c*z]});if(!window.bx||f0!==a.M)window.bx=9,f0=a.M;F.forEach(f=>bx=Math.min(bx,f[1]));if(an)F.forEach((f,j)=>{if(f[1]<bx+.006&&an[j][1]<bx+.006){sk+=Math.hypot(f[0]-an[j][0],f[2]-an[j][2])/.03;m++}});an=F}return{es,sk:m?sk/m:0,m}};
window.f0=null;window.LPq=(q,p)=>{const x=-q[0],y=-q[1],z=-q[2],w=q[3],tx=2*(y*p[2]-z*p[1]),ty=2*(z*p[0]-x*p[2]),tz=2*(x*p[1]-y*p[0]);return[p[0]+w*tx+y*tz-z*ty,p[1]+w*ty+z*tx-x*tz,p[2]+w*tz+x*ty-y*tx]}}"""
async def main():
    br=subprocess.Popen(['node',D+'/correio.mjs']);time.sleep(1.5)
    try:
        async with async_playwright() as p:
            A=await abre(p);B=await abre(p);a,b=A[1],B[1]
            for q,n in((a,'Everton'),(b,'Zeca')):await q.evaluate(INI,n);await q.evaluate("()=>{__g.JJB.splice(0,9,'ws://localhost:8790')}")
            e=a.evaluate
            for k in('carabina','espingarda','precisao','machadob','marreta'):
                r=await e("k=>{lugar();arma(k);__g.J.y=1;q(60);const mi=__g.MI.mi;const r=mede(40);return[mi,r.es*100,__g.vel]}",k);ok(k+': correndo abaixa e a mão esquerda não escorrega',r[0]<.01 and r[1]<1 and r[2]>4,[round(v,2) for v in r])
            for k in('revolver','carabina','precisao','espada','machadob'):
                r=await e("""k=>{const O=[];for(const [x,y] of [[1,0],[-1,0],[0,1],[0,-1]]){lugar();arma(k);__g.CAM.yaw=2.2+x*Math.PI/2;q(20);__g.J.x=x*.7;__g.J.y=y*.7;q(50);const r=mede(50);O.push([r.sk,r.m,r.es*100])}return O}""",k);ok(k+': mirando, o pé não patina para nenhum lado',all(v[0]<.35 and v[1]>20 for v in r),[round(v[0],2) for v in r])
            r=await e("()=>{lugar();arma('carabina');__g.J.y=1;q(60);const y0=__g.EU.av.arQ.slice(),n=__g.S.arm.p.carabina;__g.MI.fogo=true;q(3);const cedo=__g.S.arm.p.carabina;q(20);const mi=__g.MI.mi,d=__g.S.arm.p.carabina;__g.MI.fogo=false;q(140);return[n,cedo,d,mi,__g.MI.mi]}");ok('correndo: apertar levanta a arma e só então atira, depois abaixa',r[1]==r[0] and r[2]<r[0] and r[3]>.9 and r[4]<.01,r)
            r=await e("()=>{lugar();arma('revolver');__g.J.y=1;__g.CAM.yaw=2.2;q(50);__g.J.x=1;__g.J.y=0;q(60);const g=__g,W=(x)=>Math.atan2(Math.sin(x),Math.cos(x));return W(g.S.eu.r-g.CAM.yaw)}");ok('correndo, o corpo vira para onde vai',abs(abs(r)-1.57)<.1,r)
            r=await e("()=>{lugar();arma('revolver',['revolver','carabina','precisao']);const g=__g,O=[];g.comPose(()=>{for(const k of ['carabina','precisao']){const m=g.COSW[k],A=m.localToWorld(new g.THREE.Vector3(0,0,k==='carabina'?.96:1.24)).project(g.cam);O.push([k,m.visible,+A.x.toFixed(2)])}});return O}");ok('arma nas costas longe da mira',all(v[1] and v[2]<-.12 for v in r),r)
            r=await e("()=>{lugar();arma('espada');const g=__g;g.guarda();q(5);let vis=0;g.comPose(()=>vis=g.AW.espada.visible&&!g.CINT.espada.visible);q(20);let d=0;g.comPose(()=>d=g.CINT.espada.visible&&!g.AW.espada.visible);return[vis,d]}");ok('guardar leva a espada até a cintura',r[0] and r[1],r)
            r=await e("()=>{lugar();arma('machadob');const g=__g,n=g.mkBandido(g.S.eu.x+Math.sin(2.2)*1.3,g.S.eu.z+Math.cos(2.2)*1.3,{ilha:1,vida:900,vm:900});q(3);g.MI.cd=0;g.golpe();q(70);const v=n.vida;g.scene.remove(n.g);g.BN.length=0;return v}");ok('machado acerta',r<900,r)
            r=await e("()=>{lugar();const g=__g,n=g.mkBandido(g.S.eu.x+6,g.S.eu.z,{ilha:1,vida:900,vm:900,arma:'espingarda'});n.luta=9;n.e='corre';n.tx=n.x+30;n.tz=n.z;n.t=9;q(40);const c=n.av.arQ.slice(),s=mede(30,n).es;n.luta=9;n.e='mira';n.t=9;n.tx=n.x;q(50);const y=q=>{const d=[2*(q[0]*q[2]+q[3]*q[1]),2*(q[1]*q[2]-q[3]*q[0])];return d[1]};const o=[y(c),y(n.av.arQ),s*100];g.scene.remove(n.g);g.BN.length=0;return o}");ok('bandido corre com a arma baixa e mira na altura',r[0]<-.3 and abs(r[1])<.25 and r[2]<1,r)
            # dois jogadores
            await e("()=>{__g.entraJJ('Polvo 77')}");await a.wait_for_timeout(1500);await b.evaluate("()=>{__g.entraJJ('polvo77')}");await b.wait_for_timeout(2500)
            async def segue(n=8,ps=110):
                for _ in range(n):
                    for q in(a,b):await q.evaluate("q(4,.03)")
                    await a.wait_for_timeout(ps)
            await e("()=>{lugar()}");await b.evaluate("()=>{lugar();__g.S.eu.x=-17;__g.S.eu.z=147;q(5)}");await segue()
            F=[]
            async def foto():
                f='/tmp/emp.png';await b.evaluate("()=>{const g=__g,o=[...g.JPS.values()][0].o,p=o.g.position,c=g.cam;c.position.set(p.x+1.9,p.y+1.5,p.z-1.6);c.lookAt(p.x,p.y+1,p.z);c.updateMatrixWorld()}");await b.evaluate(FOTO.replace("__g.R.render(__g.den?__g.casa:__g.scene,__g.cam)","__g.pinta(.001)"));await b.screenshot(path=f);await b.evaluate("document.getElementById('foto')?.remove()");F.append(Image.open(f).convert('RGB').resize((640,296)))
            VE="()=>{const o=[...__g.JPS.values()][0].o,a=o.av,G=a.arG,I=__g.IXA,h=[0,1,2].map(j=>a.P[I['hand.R']*3+j]-G[j]),q=a.arQ;return[a.ar.vis>=0&&Math.hypot(...h),2*(q[1]*q[2]-q[3]*q[0]),__g.S.vida]}"
            for k in('revolver','precisao','machadob'):
                await e("k=>{lugar();arma(k)}",k);await segue();r=await b.evaluate(VE);u=await e("()=>{const q=__g.EU.av.arQ;return 2*(q[1]*q[2]-q[3]*q[0])}");ok(k+': o outro vê a arma na mão e no mesmo ângulo',0<r[0]<.3 and abs(r[1]-u)<.15,[r,u]);await foto()
            await e("()=>{lugar();arma('carabina');__g.J.y=1}");
            for _ in range(9):
                await e("()=>{__g.S.eu.x=-20;__g.S.eu.z=150;q(4,.03)}");await b.evaluate("q(4,.03)");await a.wait_for_timeout(110)
            r=await b.evaluate(VE);ok('o outro vê a carabina baixa na corrida',r[1]<-.3,r);await foto();await e("()=>{__g.J.y=0}")
            r=await b.evaluate("()=>{const p=[...__g.JPS.values()][0];__g.recebeTeste&&0;return p.e.g&&p.e.g.length}");ok('passa pela rede',r==6,r)
            ok('sem erro',not A[2] and not B[2],A[2]+B[2])
            if len(sys.argv)>1:
                o=Image.new('RGB',(1280,592));[o.paste(f,(i%2*640,i//2*296)) for i,f in enumerate(F)];o.save(sys.argv[1])
            await A[0].close();await B[0].close()
    finally:br.kill()
    print(sum(R),'de',len(R))
asyncio.run(main())
