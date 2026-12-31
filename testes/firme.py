# Chão firme: ninguém atravessa parede nem sobe em telhado, barraca ou gente; pedra se anda pelo formato; mundo igual no PC e no celular.
# Uso: python3 testes/firme.py   (http://localhost:8771)
import asyncio,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pt import *
R=[]
def ok(t,v,x=''):R.append(bool(v));print('ok  ' if v else 'RUIM',t,x)
BASE="""()=>{window.__para=true;window.__anim=1;const g=__g,S=g.S;g.comeca();S.cli={k:'sol',h:9999};S.chuva=0;S.h=11;S.band=S.dia+9;S.mont=false;
 window.F={vai(x,z){if(g.MI.on)g.guarda();S.bordo=null;g.J.x=g.J.y=0;S.eu.x=x;S.eu.z=z;if(g.PU)g.PU.t=1e3;for(let i=0;i<3;i++)g.quadro(.03);S.eu.x=x;S.eu.z=z;g.quadro(.001)},
 // anda na direção a, apertando pular sem parar; f a cada quadro
 forca(a,n,f,pula=1){g.J.x=0;g.J.y=1;for(let i=0;i<n;i++){S.vida=S.ene=S.vig=100;S.fome=S.sede=90;g.CAM.yaw=a;if(pula&&i%4===0)g.botaoP();g.quadro(.033);if(f&&f()===false)break}g.J.y=0},
 pe:()=>g.eu.position.y,chao:(x,z)=>g.deck(x,z)??Math.max(g.alt(x,z),-2.3)};for(let i=0;i<5;i++)g.quadro(.03)}"""
CASAS="""()=>{const g=__g,S=g.S,F=window.F,o=[];for(const h of g.PJ){if(h.k==='palafita'||!h.w)continue;const L=Math.max(h.w,h.p)/2+2.2;let den=0,alto=0,ax=0;for(let k=0;k<16;k++){const a=k*Math.PI/8,x=h.cx+Math.sin(a)*L,z=h.cz+Math.cos(a)*L;if(h.seg&&g.dentroE(x,z))continue;F.vai(x,z);const o0=[S.eu.x,S.eu.z];F.forca(a+Math.PI+(k%3-1)*.25,75,()=>{const P=S.eu,dx=P.x-h.cx,dz=P.z-h.cz,c=Math.cos(h.r),s=Math.sin(h.r),u=Math.abs(dx*c-dz*s),v=Math.abs(dx*s+dz*c);if(h.seg&&u<h.w/2-.05&&v<h.p/2-.05)den++;const y=F.pe()-F.chao(P.x,P.z);if(y>1.95&&u<h.w/2+1&&v<h.p/2+1){alto++;ax=Math.max(ax,y)}})}o.push([h.k,den,alto,+ax.toFixed(1)])}return o}"""
async def mundo(pg):
    return await pg.evaluate("""()=>{const g=__g,r=[g.ARV.map(a=>[a.x,a.z,a.t]),g.ROK.map(a=>[a.x,a.z,a.R])];for(let i=0;i<500;i++)r.push(g.alt((i*37%380)-190,(i*91%580)-160));return JSON.stringify(r)}""")
async def main():
    async with async_playwright() as p:
        b,pg,er=await abre(p);v=pg.evaluate;A=await mundo(pg);await v(BASE)
        r=await v(CASAS);ok('forçar e pular contra as casas não entra',sum(q[1] for q in r)==0,[q for q in r if q[1]]);ok('ninguém chega em telhado de casa nem de barraca',sum(q[2] for q in r)==0,[q for q in r if q[2]])
        r=await v("""()=>{const g=__g,F=window.F,S=g.S,o=[];for(const [n,x,z,R] of [['casa',0,-14,6],['armazém',...g.L.arm,7.5],['igreja',g.IGR.x,g.IGR.z,11],['panos',25.2,205,4]]){let m=0;for(let k=0;k<16;k++){const a=k*Math.PI/8;F.vai(x+Math.sin(a)*R,z+Math.cos(a)*R);F.forca(a+Math.PI,75,()=>{m=Math.max(m,F.pe()-F.chao(S.eu.x,S.eu.z))})}o.push([n,+m.toFixed(2)])}return o}""");ok('nem no telhado da casa, do armazém, da igreja e dos panos',all(q[1]<1.9 for q in r),r)
        r=await v("""()=>{const g=__g,F=window.F,S=g.S,L=[...g.AVS].filter(o=>o!==g.EU&&o.g.visible&&o.g.parent===g.EU.g.parent).slice(0,8);let m=0,n=0;for(const o of L){const p=o.g.position;if(Math.abs(p.x)>180)continue;n++;for(const a of [0,2,4]){F.vai(p.x+Math.sin(a)*1.6,p.z+Math.cos(a)*1.6);F.forca(a+Math.PI,45,()=>{if(Math.hypot(S.eu.x-p.x,S.eu.z-p.z)<.45)m=Math.max(m,F.pe()-p.y)})}}return[n,m]}""");ok('não se fica em cima de gente',r[0]>1 and r[1]<1.0,r)
        r=await v("""()=>{const g=__g,F=window.F,S=g.S;let den=0,pior=0,q=0,sobe=0,topo=0,tr=0,np=0;const L=g.ROK.filter(k=>k.R>1&&g.alt(k.x,k.z)>-.5&&Math.abs(k.x)<185&&k.z<330);for(const k of L){let c=0;np++;for(let j=0;j<6;j++){const a=j*Math.PI/3+.3,x=k.x+Math.sin(a)*(k.R+1.2),z=k.z+Math.cos(a)*(k.R+1.2);if(g.alt(x,z)<-.6)continue;F.vai(x,z);let u=null;F.forca(a+Math.PI,80,()=>{const P=S.eu,t=g.topoR(P.x,P.z),y=F.pe();q++;if(t&&t.y>y+.3){den++;pior=Math.max(pior,t.y-y)}if(t&&t.y>g.alt(P.x,P.z)+.6&&y>t.y-.15)c=1;if(u&&Math.hypot(P.x-u[0],P.z-u[1])>2.2)tr++;u=[P.x,P.z]},j%2)}sobe+=c}return{pedras:np,quadros:q,dentro:den,pior:+pior.toFixed(2),sobe,trancos:tr}}""");ok('o corpo não entra na pedra',r['dentro']<=r['quadros']*.002,r);ok('dá para subir em boa parte das pedras',r['sobe']>=r['pedras']*.5,[r['sobe'],r['pedras']]);ok('sem salto de lugar na pedra',r['trancos']==0)
        r=await v("()=>{const g=__g;return g.ARV.filter(a=>{const t=g.topoR(a.x,a.z);return t&&t.y>a.y+.15}).map(a=>[a.i,a.x,a.z])}");ok('nenhuma árvore dentro de pedra',not r,r)
        r=await v("()=>{const g=__g,f=g.PJ.find(h=>h.k==='farol');let m=-99;for(let a=0;a<6.28;a+=.3)for(const d of [3,6,8])m=Math.max(m,g.alt(f.x+Math.sin(a)*d,f.z+Math.cos(a)*d)-f.m.position.y);return m}");ok('farol fora do morro',r<.5,round(r,2))
        r=await v("""()=>{const g=__g,F=window.F,S=g.S;F.vai(-26,8);F.forca(0,40,()=>{});return S.eu.z}""");ok('cerca do curral ainda se pula',r>10.5,r)
        r=await v("""()=>{const g=__g,F=window.F,S=g.S,o=g.OBS.find(o=>Math.abs(o.r-1.5)<.01&&Math.hypot(o.x-g.L.fogo[0],o.z-g.L.fogo[1])<9);let m=0;for(const a of [0,1.57,3.14,4.71]){F.vai(o.x+Math.sin(a)*2.3,o.z+Math.cos(a)*2.3);F.forca(a+Math.PI,40,()=>{if(g.PU&&g.PU.k==='cima')m=1})}F.vai(o.x+6,o.z);return[m,S.eu.x-o.x]}""");ok('na charrete ainda se sobe',r[0],r)
        ok('sem erro',not er,er);await b.close()
        b,pg,er=await abre(p,False);ok('PC e celular têm o mesmo chão, árvores e pedras',await mundo(pg)==A);await b.close();print(sum(R),'de',len(R))
if __name__=='__main__':asyncio.run(main())
