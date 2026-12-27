import sys,asyncio, os, sys
W,H=844,390
from playwright.async_api import async_playwright
JS=r"""async()=>{const g=__g,S=g.S,log=[],esp=n=>new Promise(r=>setTimeout(r,n));window.__para=true;const q=(n,d=1/30)=>{for(let i=0;i<n;i++)g.quadro(d)};const M=g.MI,V=g.THREE.Vector3;q(5);S.h=10;S.chuva=0;S.mont=false;S.sede=S.fome=S.ene=90;
S.arm.tem=['revolver','espingarda','carabina'];S.eu.x=g.ES_.x-6;S.eu.z=g.ES_.z+2;q(8);log.push(['banca',g.atual&&g.atual.t]);g.segura=true;q(25);g.segura=false;log.push(['armas',S.arm.tem.join()]);
S.eu.x=g.ES_.x;S.eu.z=g.ES_.z-3;g.CAM.yaw=Math.PI;S.inv.bala=99;g.sacar();g.troca(3);q(20);const near0=g.scene.fog.near,far0=g.scene.fog.far;
M.fogo=true;q(1);M.fogo=false;q(3);log.push(['abriu',M.L,'fov',g.cam.fov.toFixed(1)]);
// mira usando o ponto previsto: corrige ate cair no alvo
const o=()=>g.cam.position,ang=(x,y,z)=>{const c=o();return[Math.atan2(x-c.x,z-c.z),Math.atan2(y-c.y,Math.hypot(x-c.x,z-c.z))]};const wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
const dir=()=>{const y=g.CAM.yaw+M.sx,p=M.p+M.sy;return new V(Math.sin(y)*Math.cos(p),Math.sin(p),Math.cos(y)*Math.cos(p))};
const mira=(f,corr=true)=>{let ex=0,ey=0;for(let k=0;k<6;k++){const [x,y,z]=f(),[a,p]=ang(x,y,z);g.CAM.yaw+=wr(a+ex-g.CAM.yaw)-M.sx;M.p=p+ey-M.sy;q(1,1/60);if(corr){const r=g.preve(o(),dir());if(r){const [a2,p2]=ang(r.x,r.y,r.z);if(Math.abs(wr(a2-a))<.2){ex+=wr(a-a2)*.7;ey+=(p-p2)*.7}}}}};
const tiro=async(f,corr=true)=>{if(!S.arm.p.precisao){M.fogo=true;q(1);M.fogo=false;q(120)}while(M.cd>0||M.rec>0)q(3);M.fogo=true;q(2);mira(f,corr);const pr=g.preve(o(),dir());const p0=S.arm.p.precisao;M.fogo=false;q(1,1/60);const out={atirou:p0-S.arm.p.precisao,cam:!!(g.BP&&g.BP.cam),pr:pr&&pr.D|0,h:pr&&pr.h&&Object.keys(pr.h).join()};let n=0;while(g.BP&&n++<400)q(1,1/60);out.quadros=n;return out};
const G=g.AL.filter(a=>a.g);for(const c of [false,true])for(const a of G){a.an=0;a.va=0;q(1);const e=await tiro(()=>[a.x,a.y,a.z],c);log.push([c?'compensado':'mira seca',Math.hypot(a.x-S.eu.x,a.z-S.eu.z)|0,'balancou',(a.va||0).toFixed(2),(a.an||0).toFixed(2),JSON.stringify(e)])}
// folego
q(90);S.arm.p.precisao=5;M.fogo=true;q(1);let n=0;while(M.ar>0&&n++<400)q(1);log.push(['folego dura',(n/30).toFixed(1),'solto balanco',M.am]);q(20);log.push(['sem ar balanco',M.am]);M.seg=false;M.f0=false;M.fogo=false;q(90);log.push(['normal',M.am]);
// bandidos longe
g.chamaLonge();q(5);log.push(['longe',g.BN.length,g.BN.map(b=>Math.hypot(b.x-S.eu.x,b.z-S.eu.z)|0).join()]);let k=0;while(g.BN.some(b=>!b.morto)&&k++<14){S.vida=100;const b=g.BN.find(b=>!b.morto);const e=await tiro(()=>[b.x,b.g.position.y+(k%2?1.68:1.15)-b.ag*.4,b.z]);log.push([k,'vida',b.vida|0,b.morto>0,JSON.stringify(e)])}log.push(['longe rec',S.longe,'vivos',g.BN.filter(b=>!b.morto).length]);await esp(1000);
g.fechaL();q(5);log.push(['fechou fog',near0===g.scene.fog.near||[near0,g.scene.fog.near],'eu',g.eu&&g.eu.visible,document.body.className]);g.guarda();q(20);
// torre: duelo a ~65 m
g.limpaBN();S.vida=100;S.eu.x=170;S.eu.z=28;q(10);log.push(['camp',g.BN.length]);if(!M.on)g.sacar();g.troca(3);q(25);const v=g.BN.find(b=>b.fixo);log.push(['vigia',!!v,v&&v.g.position.y,v&&v.vis,v&&v.luta]);v.luta=10;let danos=[],n2=0;S.vida=100;while(n2++<900){S.vida=100;const w=S.vida;q(1);if(S.vida<w-3)danos.push((n2/30).toFixed(1)+'s -'+(w-S.vida|0))}log.push(['parado contra o vigia',danos.join(' ')]);S.vida=100;g.CAM.yaw=Math.atan2(v.x-S.eu.x,v.z-S.eu.z);g.abreL();log.push(['tiro vigia',JSON.stringify(await tiro(()=>[v.x,v.g.position.y+1.15,v.z])),v.vida|0]);S.vida=100;window.__tiro=tiro;log.push(['pos',S.eu.x,S.eu.z,M.L]);let kk=0;while(g.BN.some(b=>!b.morto)&&kk++<25){S.vida=100;S.inv.bala=50;const L=g.BN.filter(b=>!b.morto),b=L[kk%L.length];const e=await tiro(()=>[b.x,b.g.position.y+(b.fixo?1.15:1.3)-b.ag*.4,b.z]);log.push([b.fixo,b.vida|0,JSON.stringify(e)])}log.push(['camp de longe: tiros',kk,'vivos',g.BN.filter(b=>!b.morto).length]);g.guarda();q(5);
return JSON.stringify(log)}"""
FOTO="()=>{const c=__g.R.domElement;__g.R.render(__g.den?__g.casa:__g.scene,__g.cam);let i=document.getElementById('foto');if(!i){i=new Image();i.id='foto';i.style.cssText='position:absolute;inset:0;width:100%;height:100%;pointer-events:none';c.after(i)}i.src=c.toDataURL('image/jpeg',.9);return i.decode()}"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-webgl","--ignore-gpu-blocklist"])
        c=await b.new_context(viewport={"width":W,"height":H},has_touch=True,is_mobile=True,device_scale_factor=1.5)
        pg=await c.new_page();errs=[];pg.on('console',lambda m:print(m.text) if 'PESCA' in m.text else None);pg.on("pageerror",lambda e:errs.append((e.stack or str(e))[:500]))
        async def route(r):
            u=r.request.url;i=u.find("three@0.160.0/");path=__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"node_modules/three/")+u[i+14:]
            if i>0 and os.path.exists(path):await r.fulfill(path=path,content_type="application/javascript")
            else:await r.abort()
        await pg.route("https://cdn.jsdelivr.net/**",route);await pg.route("https://fonts.googleapis.com/**",lambda r:r.abort())
        await pg.goto("http://localhost:8771/index.html#debug");await pg.wait_for_function("window.pronto===true",timeout=60000)
        await pg.evaluate("()=>{const g=__g;if(!g.S.fr.l.length){g.S.fr.l.push(g.novaNau('medio'));g.noCais(0);g.S.meta=2}window.__para=true;g.comeca()}")
        N=[0]
        async def shot(js,n=60):
            await pg.evaluate("n=>{const g=__g,S=g.S;"+js+";for(let i=0;i<n;i++)g.quadro(.03)}",n);await pg.evaluate(FOTO);await pg.screenshot(path=f'/tmp/n{N[0]}.png');N[0]+=1
        await shot("",20)
        import random
        random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1);cd=await c.new_cdp_session(pg)
        await pg.evaluate("""()=>{const S=__g.S;S.din=900;S.arm.tem=['revolver','carabina','precisao','sabre'];S.arm.moc=['espingarda','faca'];S.arm.bau=['marreta'];S.arm.d={revolver:8,sabre:6,carabina:10,faca:0};S.arm.p.precisao=5;S.arm.p.carabina=7;S.arm.p.espingarda=2;S.arm.p.revolver=6;S.arm.sel='precisao';Object.assign(S.inv,{bala:90,cartucho:30,tabua:60,pedra:20,milho:20,peixe:3});window.__ruim=[];window.__vis={};window.__chk=()=>{const g=__g,S=g.S,M=g.MI,bad=[];const n=(k,v)=>{if(!Number.isFinite(v))bad.push(k+'='+v)};n('eux',S.eu.x);n('euz',S.eu.z);n('yaw',g.CAM.yaw);n('camx',g.cam.position.x);n('camy',g.cam.position.y);n('camq',g.cam.quaternion.x);n('fov',g.cam.fov);n('mao',g.EU.bD.quaternion.x);n('cab',g.EU.c.quaternion.x);for(const k in S.inv)if(!(S.inv[k]>=0))bad.push(k+S.inv[k]);for(const k of ['fome','sede','ene','vig','vida'])if(!(S[k]>=0&&S[k]<=100))bad.push(k+S[k]);if(S.din<0||!Number.isFinite(S.din))bad.push('din'+S.din);const L=document.body.classList;if(g.CRI){__vis.cria=(__vis.cria||0)+1;return}if(L.contains('luneta')!==M.L)bad.push('tela da luneta');if(L.contains('armado')!==M.on)bad.push('armado');if(!M.on&&!g.den&&!g.EU.g.visible)bad.push('boneco sumiu');if(g.den&&S.mont)bad.push('cavalo em casa');if(L.contains('balac')&&!(g.BP&&g.BP.cam))bad.push('bala presa');if(!M.L&&!g.den&&!g.TP.m.visible)bad.push('capim sumiu');if(g.den!==(g.EU.g.parent===g.casa))bad.push('cena');const e=(g.den?'casa':S.mont?'cavalo':'pe')+(M.L?'+luneta':M.on?'+arma':'')+(L.contains('obra')?'+obra':'')+(document.getElementById('pn').hidden?'':'+painel');__vis[e]=(__vis[e]||0)+1;if(bad.length&&__ruim.length<12)__ruim.push(e+': '+bad.join(','))}}""")
        T=lambda ty,ps:cd.send('Input.dispatchTouchEvent',{'type':ty,'touchPoints':[{'x':x,'y':y,'id':n} for n,(x,y) in enumerate(ps)]})
        LUG=[(0,-9),(12,-8.8),(-26,14),(-43,-42),(100,-10),(27,20),(-88,40),(39,-5),(-9,45),(70,20)]
        BT=['[data-ab]','#pec button','#pec button','#pronto','#dado','#cav','#arma','.fa[data-k]','.fa[data-k]','#rcen','#rima','#tiro','#troca','#carga','#zum','#fazer','#bconstr','#bmapa','#alf','[data-f]','#por','#girar','#sair','#tirar','#itens button','#pn button','#tiro','#arma','#fazer','#fazer']
        F="n=>{for(let i=0;i<n;i++){__g.quadro(.033);}__chk()}"
        MAR='mar' in sys.argv   # no mar: classes diferentes, avaria, inimigo, rendição
        if MAR:
            BT=['#barco','#barco','#arma','#arma','#arma','#fazer','#fazer','#alf','#pn [data-fr]','#pn [data-fr]','#pn [data-fr]','#pn button','#bmapa','#por']
            await pg.evaluate("""()=>{const g=__g,S=g.S;S.din=99999;S.prof={carp:1};S.ini=-9;if(g.CRI)g.fechaCria();const c0=__chk;window.__chk=()=>{c0();const A=g.nauA(),bad=[];if(!g.CRI){const e='mar '+(A?A.k:'sem')+(S.bordo?' bordo':'')+(g.INI.st?' '+g.INI.st:'')+(g.temPainel()?' '+g.temPainel():'');__vis[e]=(__vis[e]||0)+1}if(S.bordo&&!A)bad.push('bordo sem barco');if(S.bordo&&S.mont)bad.push('cavalo a bordo');for(const n of S.fr.l){for(const k of ['c','v','a','bp','bi'])if(!(n[k]>=0)||k.length<2&&n[k]>100)bad.push(k+n[k]);for(const k in n.p)if(!(n.p[k]>=0))bad.push('p'+k+n.p[k]);if(g.soma(n.p)>g.CLS[n.k].porao)bad.push('porao cheio demais')}for(const k of ['x','z','r'])if(!Number.isFinite(S.nav[k])||!Number.isFinite(g.INI[k]))bad.push('nav '+k);if(bad.length&&__ruim.length<12)__ruim.push(bad.join(','))}}""")
        for k in range(700):
            if MAR and k%35==0:
                await pg.evaluate("""([k,q,m])=>{const g=__g,S=g.S;if(g.CRI)g.fechaCria();if(g.den)return;if(g.temPainel())g.fecha();S.mont=false;S.din=99999;let i=S.fr.l.findIndex(n=>n.k===q);if(i<0){S.fr.l.push(g.novaNau(q));i=S.fr.l.length-1}S.bordo=null;g.noCais(i);const A=S.fr.l[i];A.c=[100,50,9,25][m];A.v=[100,40,20,0][m];A.a=[0,20,60,85][m];if(q!=='bote'&&!A.n)A.n=1;g.vesteN(q);S.bordo={x:0,z:{bote:-.1,barco:-2.7,medio:-8.24}[q],r:0,l:1};document.body.classList.add('bordo','leme');Object.assign(S.nav,k%2?{x:6,z:270}:{x:-40,z:350});if(q!=='bote'&&!g.INI.st&&k%2===0)for(let j=0;j<9&&!g.INI.st;j++)g.criaI(m%2?'medio':'barco');if(m===3&&g.INI.st==='caca')g.rendeI()}""",[k//35,random.choice(['bote','barco','barco','medio','medio']),random.randrange(4)])
            a=random.random()
            if k%120==60 and not MAR:
                await pg.evaluate("()=>{if(!__g.CRI&&!__g.den)__g.abreCria(false)}")
            if k%45==0 and not MAR:
                x,z=random.choice(LUG);await pg.evaluate("([x,z])=>{const S=__g.S;if(!__g.den){S.eu.x=x;S.eu.z=z;if(S.mont){S.cav.x=x;S.cav.z=z}else{S.cav.x=x+3;S.cav.z=z+2}}S.fome=S.sede=80;}",[x,z])
            if a<.55:
                bb=random.choice(BT)
                if random.random()<.5 and await pg.evaluate("!document.getElementById('pn').hidden"): bb='[data-f]'
                elif random.random()<.45 and await pg.evaluate('__g.MI.on'): bb='#tiro'
                r=await pg.evaluate("s=>{const l=[...document.querySelectorAll(s)].filter(e=>{const r=e.getBoundingClientRect();return r.width&&getComputedStyle(e).visibility!=='hidden'});if(!l.length)return null;const e=l[Math.random()*l.length|0],r=e.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2;const t=document.elementFromPoint(x,y);return t&&(t===e||e.contains(t))?[x,y]:null}",bb)
                if not r: continue
                await T('touchStart',[r]);await pg.evaluate(F,random.choice([1,3,20,45]))
                if random.random()<.3: await T('touchMove',[(r[0]-random.randint(-60,60),r[1]-random.randint(-30,30))])
                await T('touchCancel' if random.random()<.08 else 'touchEnd',[])
            elif a<.75:
                p=(84,H-84);await T('touchStart',[p]);q=(p[0]+random.randint(-42,42),p[1]+random.randint(-42,42));await T('touchMove',[q]);await pg.evaluate(F,random.randint(5,60));await T('touchEnd',[])
            elif a<.9:
                p=(random.randint(200,600),random.randint(60,300));await T('touchStart',[p])
                if random.random()<.6:await T('touchMove',[(p[0]+random.randint(-90,90),p[1]+random.randint(-60,60))])
                await T('touchEnd',[])
            elif a<.95: await pg.evaluate("()=>dispatchEvent(new Event('blur'))")
            else: await pg.wait_for_timeout(330)
            await pg.evaluate(F,random.choice([1,4,15]))
        print('estados',await pg.evaluate("JSON.stringify(__vis)"));print('ruim',await pg.evaluate("__ruim"))
        print(errs);await b.close()
asyncio.run(main())
