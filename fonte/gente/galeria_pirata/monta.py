import shutil
B='/home/claude/game-/fonte/gente/';G=B+'galeria_pirata/'
s=open(B+'galeria/index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r('<title>Roupas de Degola</title>','<title>Degola: roupas e espadas de pirata</title>')
i=s.index('<meta name="claude:search"');j=s.index('>',i)+1
s=s[:i]+'<meta name="claude:search" content="Galeria de roupas, enfeites e espadas de pirata para os personagens do jogo Degola, em 3D low poly: casacas de capitão, sobretudos rasgados, chapéus de três pontas, tapa-olho, gancho, papagaio, cutelos e sabres. A pessoa gira cada peça sozinha ou vestida em um homem ou uma mulher, troca a tinta, põe a espada na mão, vê andando e marca o que gostou. Papel creme com tinta azul de giz de cera.">'+s[j:]
r('<script src="pecas.js"></script>','<script src="pecas.js"></script><script src="pirata_pecas.js"></script>')
i=s.index('const CCJ=');j=s.index('PADC={')
s=s[:i]+"const CCJ=[0,1,2,0,1,4,0,2,2,1,3,4],PORT=['Magro','Médio','Forte'],poJ=i=>CONJ[i][6]??1,eArma=k=>CAT[k]?.[2]==='arma',"+s[j:]
r("fresta:'#1d1614'};\nlet E=","fresta:'#1d1614',furo:'#1b1719',osso:'#e6dcc2',ouro:'#d9a436',aco2:'#8f999f',cabo2:'#8a5a30',metal2:'#a87a22',sangue:'#8f2b22',asa:'#2f5f9a',pena:'#8f2b22',pena2:'#651d17'};\nlet E=")
r("cab:8,bar:0,pe:2,cc:0,po:0,","cab:CONJ[0][2],bar:CONJ[0][3],pe:CONJ[0][4],cc:0,po:1,mao:false,golpe:false,")
r("sx:'m',cab:CONJ","sx:CONJ[0][1],cab:CONJ")
r("function costura(o,so){const f=","function costura(o,so){LR.arma={naMao:o.mao,solta:!!so};const f=")
r("{base:","{base:",s.count("{base:")) if "{base:" in s else None
r("const id=E.anda?(E.sx==='m'?'walk-female':'walk'):'idle-a'","const ar=E.mao&&Object.keys(E.v).some(eArma),id=E.anda?(E.sx==='m'?'walk-female':'walk'):ar?E.golpe?'sword-regular-combo':'idle-sword':'idle-a'")
r("poeArma('espingarda');\n","")
r("MV.pose(c,t,Z.M)","mao_(MV.pose(c,E.golpe&&!c.c?t%(c.d+.5):t,Z.M))")
r("let Z=null,MOV=[]","// dedos fechados no cabo da espada\nconst mao_=p=>{if(E.mao&&Object.keys(E.v).some(eArma)){const g=(b,x,y,z,a)=>{const h=Math.sin(a/2),l=Math.hypot(x,y,z);if(p[b])p[b]=[x/l*h,y/l*h,z/l*h,Math.cos(a/2)]};const d='adagaP'in E.v?['R','L']:['R'];for(const s of d){const k=s==='R'?1:-1;FECHA(g,s,k)}}return p},FECHA=(g,s,k)=>{};\nlet Z=null,MOV=[]")
i=s.index("const baseDe=");j=s.index("\n",i)
s=s[:i]+"const baseDe=n=>{const sx=CAT[n][1].includes(E.sx)?E.sx:CAT[n][1][0],v={camisaL:0},t=CAT[n][2];if(t==='cima')delete v.camisaL;if(t==='cinta'||t==='baixo'||t==='sobre')v.bombachaP=0;if(t==='baixo')delete v.bombachaP;v[n]=0;return{v,sx,cab:sx==='m'?6:1,bar:0,pe:2,cc:0}};"+s[j:]
r("po:poJ(i)},null,'j'+i]","po:poJ(i),mao:false},null,'j'+i]")
r("if(n in E.v&&E.foco===n&&c[2]!=='cima'&&c[2]!=='baixo')","if(n in E.v&&E.foco===n&&c[2]!=='cima'&&c[2]!=='baixo')")
r("if(s!=='extra'&&s!=='sobre'&&CAT[k][2]===s)","if(s!=='enf'&&s!=='cinta'&&s!=='sobre'&&CAT[k][2]===s)")
i=s.index("  if(s==='sobre'){const j=");j=s.index("E.v[n]=0;E.foco=n}else",i)
s=s[:i]+"  if(s==='sobre'){const j=/casacaP|sobretudo/.test(n)?['casacaP','sobretudo']:['coleteP','corseteP'];for(const k of j)delete E.v[k]}if(n==='ganchoM')delete E.v.luvasP;if(n==='luvasP')delete E.v.ganchoM;"+s[j:]
r("if(!tem('cima'))v[sx==='m'?'camisola':'camisa']=0;if(!tem('baixo'))v[sx==='m'?'saia':'calcao']=0;","if(!tem('cima'))v.camisaP=0;if(!tem('baixo'))v.bombachaP=0;")
r("Object.keys(E.v).filter(k=>CAT[k][2]!=='arma').map","Object.keys(E.v).map")
r("z=/palha/.test(f)?[p.base,p.faixa]:[p.base,p.det]","z=eArma(f)?[p.aco,p.metal]:f==='papagaio'?[p.base,p.asa]:p.pena?[p.base,p.pena]:[p.base,p.det]")
i=s.index("B('Armado',()=>");j=s.index("B('Andar'",i)
s=s[:i]+"...(Object.keys(E.v).some(eArma)?[B('Na mão',()=>{E.mao=!E.mao;E.golpe=false;faz();tela()},E.mao),...(E.mao?[B('Golpe',()=>{E.golpe=!E.golpe;E.anda=false;t=0;tela()},E.golpe)]:[])]:[]),"+s[j:]
r("()=>{E.anda=!E.anda;tela()}","()=>{E.anda=!E.anda;E.golpe=false;tela()}")
s=s.replace('roupas_go','pirata_go')
i=s.index("$('fim').append(");j=s.index("\n",i)
s=s[:i]+"$('fim').append('Toque no coração do que aprova. Só quem assinou as regras do bando vai poder usar.');"+s[j:]
r("self.gal={E,","self.gal={set FECHA(f){},E,")
r("// ---------- barra de rolar","// as tintas ficam sempre acima dos botões, mesmo com duas fileiras\nnew ResizeObserver(()=>{$('tin').style.bottom=$('pe').offsetHeight+18+'px'}).observe($('pe'));\n// ---------- barra de rolar")
r("#pe{flex-wrap:wrap;right:8px;","#pe{flex-wrap:wrap;right:8px;gap:4px 5px!important;")
r("</style></head>","#pe button{padding:0 7px;min-height:40px;font-size:15px}#nome p{max-width:22ch}</style></head>")
r("E.v[n]=0;E.foco=n}else","E.v[n]=0;E.foco=n;if(eArma(n))E.mao=true}else")
r("from './catalogo.js';","from './catalogo.js';import {COBD,NOMC,NOMD,DES,tiras} from './bandeira.js';")
r("ab:'conj',cj:0}","ab:'conj',cj:0,bd:{f:2,c:1,d:0}}")
r("const cena=new THREE.Scene","try{const q=JSON.parse(localStorage.getItem('pirata_bd')||'null');if(q)for(const k of'fcd')if(q[k]>=0&&q[k]<12)E.bd[k]=q[k]|0}catch{}const cena=new THREE.Scene")
r("function costura(o,so){LR.arma=","const TIR={};function costura(o,so){LR.bando=TIR[E.bd.d]||=tiras(E.bd.d);LR.arma=")
r("cor=(g,c)=>{const p=","cor=(g,c)=>{if(g==='bracadeira')return COBD[c==='des'?(E.bd.c===E.bd.f?(E.bd.f===1?0:1):E.bd.c):E.bd.f];const p=")
r("function lista(){FILA=[];const g=$('gr');","function bandoT(){FILA=[];const g=$('gr'),b=E.bd,cv=el('canvas',{width:300,height:196});cv.style.cssText='width:min(62%,210px);aspect-ratio:300/196;border:3px solid var(--ink);border-radius:5px';const d=cv.getContext('2d'),cd=COBD[b.c===b.f?(b.f===1?0:1):b.c];d.fillStyle=COBD[b.f];d.fillRect(0,0,300,196);d.save();d.translate(68,16);d.scale(164/512,164/512);d.fillStyle=cd;d.fill(new Path2D(DES[b.d]),'evenodd');d.restore();d.setLineDash([9,7]);d.lineWidth=3;d.strokeStyle='#00000038';d.strokeRect(7,7,286,182);const muda=(k,i)=>{b[k]=i;if(!('bracadeira'in E.v)){E.v.bracadeira=0}for(const n in GUA)if(n.startsWith('j')||n.startsWith('brac'))delete GUA[n];faz();tela();bandoT();try{localStorage.setItem('pirata_bd',JSON.stringify(b))}catch{}clearTimeout(tb);tb=setTimeout(()=>db?.collection('escolhas').doc('bando').set({...b,pano:NOMC[b.f],cor:NOMC[b.c],desenho:NOMD[b.d]}).catch(()=>{}),500)},fila=(k)=>{const r=el('div',{className:'bds'});COBD.forEach((h,i)=>{const q=B('',()=>muda(k,i),b[k]===i,{'aria-label':NOMC[i]});q.style.background=h;r.append(q)});return r},ds=el('div',{className:'bds'});DES.forEach((p,i)=>{const q=B('',()=>muda('d',i),b.d===i,{'aria-label':NOMD[i]});q.innerHTML='<svg viewBox=\"0 0 512 512\" width=\"27\"><path fill=\"#23305e\" fill-rule=\"evenodd\" d=\"'+p+'\"/></svg>';ds.append(q)});const bx=el('div',{className:'bdo'},cv,el('b',{},'Pano'),fila('f'),el('b',{},'Cor do desenho'),fila('c'),el('b',{},'Desenho'),ds,el('p',{},'O capitão escolhe a bandeira. A braçadeira de todo o bando muda junto.'));g.replaceChildren(bx)}let tb=0;\nfunction lista(){if(E.ab==='bando')return bandoT();FILA=[];const g=$('gr');")
r("#pe button{padding:0 7px","@media(max-height:460px){#abas{padding:6px 6px 2px;gap:3px}#abas button{min-height:38px;font-size:14px;padding:0 6px}}#gr:has(.bdo){display:block}.bdo b{display:block;margin:8px 0 3px}.bdo p{margin:10px 0 0;font-size:15px}.bds{display:grid;grid-template-columns:repeat(8,minmax(0,38px));gap:5px}.bds button{width:100%;aspect-ratio:1;min-height:0;padding:0;border:2.5px solid var(--ink);border-image:none;border-radius:11px;display:grid;place-items:center}.bds [aria-pressed=true]{outline:4px solid var(--lar);outline-offset:0;border-radius:11px}#pe button{padding:0 7px")
r("E.ab=k;abas();lista()","E.ab=k;if(k==='bando'){E.v.bracadeira=0;E.foco=null;E.so=false;faz(true);tela();Object.assign(O,{y:1.25,al:1.12,d:3,x:.08})}else if(k==='conj')Object.assign(O,{y:.45,al:.8,d:5.3,x:.1});abas();lista()")
r("n,n+o.sx]","n,n+o.sx+(n==='bracadeira'?Object.values(E.bd).join('-'):'')]")
r("$('tin').replaceChildren(...(c?","$('tin').replaceChildren(...(c&&f!=='bracadeira'?")
open(G+'index.html','w').write(s)
for f in('corpo.js','roupas.js','pecas.js','pirata_pecas.js'):shutil.copy(B+f,G+f)
