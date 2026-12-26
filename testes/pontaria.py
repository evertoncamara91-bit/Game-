import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from pt import *
async def main():
    async with async_playwright() as p:
        b,pg,errs=await abre(p)
        for D in [10,20,35]:
          for k in ['revolver','carabina','espingarda']:
            print(D,'m',k,await pg.evaluate("""([D,k])=>{const g=__g,S=g.S,M=g.MI,V=g.THREE.Vector3,q=n=>{for(let i=0;i<n;i++)g.quadro(1/30)};window.__para=true;g.comeca();S.ima=0;S.h=11;S.arm.tem=[k];S.arm.sel=k;S.arm.q={bala:1,cartucho:1};const o=[];for(const [mont,l] of [[0,0],[0,1],[1,0],[1,.6],[1,1]]){S.arm.d={};let h=0,N=0,ve=0,t=0;while(N<50&&t++<400){g.BN.forEach(n=>g.scene.remove(n.g));g.BN.length=0;if(t%12===1){const X=-140+Math.random()*60,Z=60+Math.random()*60;S.mont=!!mont;S.eu.x=S.cav.x=X;S.eu.z=S.cav.z=Z;g.ES_.x=X;g.ES_.z=Z;const a=Math.random()*6.28;S.cav.r=a;if(M.on)g.guarda();g.CAM.yaw=a;q(2);g.sacar();g.J.x=0;g.J.y=l;q(l?30:12)}
 g.J.y=l;g.J.x=0;const an=g.CAM.yaw,n=g.mkBandido(S.eu.x+Math.sin(an)*D,S.eu.z+Math.cos(an)*D,{treino:1});n.vida=1e4;q(1);const c=g.cam.position,W=Math.hypot(n.x-c.x,n.z-c.z);g.CAM.yaw=Math.atan2(n.x-c.x,n.z-c.z);M.p=Math.atan2(n.g.position.y+1.1-c.y,W);M.bl=0;M.co=0;g.quadro(.0005);const d=new V();g.cam.getWorldDirection(d);const m=c.distanceTo(new V(S.eu.x,g.EU.g.position.y+1.3,S.eu.z))*.85,r=g.raioT(c,d,90,m);if(!(r.h&&r.h.n))continue;S.vida=100;S.arm.p[k]=6;S.arm.pq[k]=1;S.arm.d={};M.rec=0;M.cd=0;const v0=n.vida;g.atira();N++;ve+=Math.abs(g.vel);if(n.vida<v0)h++;M.cd=0}g.J.y=0;o.push((mont?'cavalo':'pe')+' vel '+(ve/N).toFixed(1)+': '+Math.round(h/N*100)+'%('+N+')')}return o.join(' | ')}""",[D,k]))
        print(errs);await b.close()
asyncio.run(main())
