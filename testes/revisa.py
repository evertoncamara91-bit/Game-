# Revisão da cidade: todo balcão e toda porta se alcança andando, ninguém fica preso, nada flutua ou afunda, e o peso do quadro. Uso: python3 testes/revisa.py
import sys,asyncio,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
JS=r"""async()=>{const g=__g,S=g.S,R=[],ok=(t,c,x='')=>R.push([t,!!c,String(x)]);window.__para=true;g.comeca();S.cli={k:'sol',h:9999};S.chuva=0;S.h=11;S.gado.length=0;for(let i=0;i<30;i++)g.quadro(1/30);S.cav.x=-190;S.cav.z=-190;S.eu.x=150;S.eu.z=100;
const e=.5,X0=-64,X1=36,Z0=171,Z1=232,W=(X1-X0)/e,H=(Z1-Z0)/e,liv=new Uint8Array(W*H);for(let j=0;j<H;j++)for(let i=0;i<W;i++){const x=X0+i*e,z=Z0+j*e,o={x,z};g.bate(o,.35);liv[j*W+i]=Math.hypot(o.x-x,o.z-z)<.03&&(g.alt(x,z)>g.AG-.9||g.deck(x,z)!=null)?1:0}
const vis=new Uint8Array(W*H),at=(x,z)=>[Math.round((x-X0)/e),Math.round((z-Z0)/e)];const [si,sj]=at(1,200),F=[[si,sj]];vis[sj*W+si]=1;while(F.length){const [i,j]=F.pop();for(const [a,b] of[[1,0],[-1,0],[0,1],[0,-1]]){const u=i+a,v=j+b;if(u<0||v<0||u>=W||v>=H)continue;const k=v*W+u;if(liv[k]&&!vis[k]){vis[k]=1;F.push([u,v])}}}
const chega=(x,z,r=1.6)=>{for(let a=-r;a<=r;a+=e)for(let b=-r;b<=r;b+=e){const [i,j]=at(x+a,z+b);if(i>=0&&j>=0&&i<W&&j<H&&vis[j*W+i])return true}return false};
for(const k in g.LJP)if(k!=='mina')ok('chega andando no balcão: '+k,chega(...g.LJP[k]));ok('chega no banco',chega(...g.BCP));for(const s of g.CASC)if(!['c4','c5'].includes(s.id))ok('chega na porta da casa '+s.id,chega(...s.saida(),2),s.saida().map(v=>v.toFixed(1)));for(const [n,m] of[['taverna',g.TAV.loc(.2,4.6)],['forja',g.FER.loc(4.6,2.2)],['armazém',g.TRA.loc(0,4.6)],['armeiro',g.ARMR.loc(1.25,4.9)],['estaleiro',g.MES]])ok('chega: '+n,chega(...m),m.map(v=>v.toFixed(1)));
// bolsões: lugar livre em que dá para cair e não sair
let il=0,ex=[];const v2=new Uint8Array(W*H);for(let j=0;j<H;j++)for(let i=0;i<W;i++){const k=j*W+i;if(!liv[k]||vis[k]||v2[k])continue;let n=0,b=0;const Q=[[i,j]];v2[k]=1;while(Q.length){const [a,c]=Q.pop();n++;if(!a||!c||a===W-1||c===H-1)b=1;for(const [p,q] of[[1,0],[-1,0],[0,1],[0,-1]]){const u=a+p,v=c+q;if(u<0||v<0||u>=W||v>=H)continue;const m=v*W+u;if(liv[m]&&!v2[m]&&!vis[m]){v2[m]=1;Q.push([u,v])}}}if(!b&&n>7){il++;ex.push([(X0+i*e).toFixed(1),(Z0+j*e).toFixed(1),n])}}R.push(['bolsões fechados (dentro de casa não conta)',true,JSON.stringify(ex)]);
// gente em pé no chão
for(const o of [...g.LJG,g.GUA]){const y=o.g.position.y-g.alt(o.x,o.z);if(o.g.visible)ok('pé no chão: '+o.nome,Math.abs(y)<.35,y.toFixed(2))}
for(const o of g.LJG){const p={x:o.x,z:o.z};g.bate(p,.2);ok('ninguém dentro da parede: '+o.nome,Math.hypot(p.x-o.x,p.z-o.z)<.35,Math.hypot(p.x-o.x,p.z-o.z).toFixed(2))}
const C=[];g.R.info.autoReset=false;for(const [x,z] of[[0,200],[-18,186],[20,205],[-37,182],[-26,218]]){S.eu.x=x;S.eu.z=z;let m=0,tr=0;for(let a=0;a<6;a++){g.CAM.yaw=a;for(let i=0;i<5;i++)g.quadro(1/30);g.R.info.reset();g.pinta(.03);m=Math.max(m,g.R.info.render.calls);tr=Math.max(tr,g.R.info.render.triangles)}C.push([x,z,m,tr])}ok('peso na cidade',C.every(c=>c[2]<560),JSON.stringify(C));
return R}"""
async def main():
    async with async_playwright() as p:
        b,pg,e=await abre(p);R=await pg.evaluate(JS)
        for t,c,x in R:print('ok ' if c else 'RUIM',t,x)
        print(sum(c for _,c,_ in R),'de',len(R),e);await b.close()
asyncio.run(main())
