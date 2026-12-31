# Sair do cais: o navio se afasta devagar ao pegar o timão e não engancha nas tábuas. Uso: python3 testes/cais.py
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
R=[]
def ok(t,c,x=''):R.append((t,bool(c)));print('ok ' if c else 'RUIM',t,x)
JS="""k=>{const g=__g,S=g.S,q=n=>{for(let i=0;i<n;i++)g.quadro(1/30)};let sd=7;const rn=()=>(sd=sd*16807%2147483647)/2147483647,OUT=[];
 S.fr.l=[];S.fr.at=-1;S.bordo=null;g.acFr('compra:'+k);S.fr.at=0;q(2);
 // encosta em vários pontos do cais, quase paralelo a ele, até tocar
 const L=[];for(const [x,z,r,dx,dz] of [[8,252,0,1,0],[8,242,0,1,0],[4,242,0,-1,0],[4,252,Math.PI,-1,0],[8,250,0,1,0],[8,254,Math.PI,1,0],[4,266,Math.PI/2,0,1],[10,266,-Math.PI/2,0,1],[16,266,Math.PI/2,0,1]])for(let i=0;i<2;i++)L.push([x,z,r+(rn()-.5)*.5,dx,dz]);
 for(const [x,z,r,dx,dz] of L){if(g.C.oz>8&&Math.cos(r)<-.3||g.C.oz>10&&Math.abs(Math.sin(r))<.4)continue;S.bordo=null;let d=14;const li=(a)=>!g.preN(x+dx*a,z+dz*a,r);if(!li(d))continue;while(d>0&&li(d))d-=.1;Object.assign(S.nav,{x:x+dx*(d+.12),z:z+dz*(d+.12),r});g.NAU.v=g.NAU.w=0;g.NAU.lat=0;S.eu.x=S.nav.x;S.eu.z=S.nav.z;S.bordo={x:0,z:g.C.lz,r:0,l:0};q(3);const x0=S.nav.x,z0=S.nav.z;g.solta();g.timaoOn();if(!OUT.length){let u=0,w=0,m=0;for(let i=0;i<110;i++){const a=S.nav.x,b=S.nav.z;q(1);const s=Math.hypot(S.nav.x-a,S.nav.z-b)*30;m=Math.max(m,s)}window.larg=[+Math.hypot(S.nav.x-x0,S.nav.z-z0).toFixed(2),+m.toFixed(2)]}g.rumo(S.nav.r);let mx=0,p=[S.nav.x,S.nav.z];for(let i=0;i<360;i++){g.rumo(r);q(1);mx=Math.max(mx,Math.hypot(S.nav.x-p[0],S.nav.z-p[1]));p=[S.nav.x,S.nav.z]}
  // contra o T do cais ou o raso não há como seguir reto: não conta
  OUT.push({x,z,r:+r.toFixed(2),andou:+Math.hypot(S.nav.x-x0,S.nav.z-z0).toFixed(1),v:+g.NAU.v.toFixed(2),mx:+(mx*30).toFixed(1),toca:!!(g.preN(S.nav.x+Math.sin(r),S.nav.z+Math.cos(r),r)||{}).cais})}
 S.bordo=null;return OUT}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);await pg.evaluate("()=>{window.__para=true;const g=__g,S=g.S;g.comeca();S.din=99999;S.gado.length=0;S.cli={k:'sol',h:9999};S.chuva=0;S.h=10;S.fez.crz=S.fez.vt=1}")
        for k in ['bote','barco','caravela','medio','nau','explora','combate']:
            r=await pg.evaluate(JS,k);L=await pg.evaluate('larg');ok(k+': sem mexer no guia, afasta sozinho e devagar',(1<L[0] or k=='bote' and L[0]>.8)and L[0]<5.5 and L[1]<2.2,L);n=[o for o in r if o['andou']<(1.5 if o['toca'] else 3)];ok(k+': sai de todos os lados do cais',not n,[len(r),n[:4]]);v=max(o['mx'] for o in r);ok(k+': sem pulo',v<20,v)
        ok('sem erro',not e,e);await b.close();print(sum(c for _,c in R),'de',len(R))
asyncio.run(main())
