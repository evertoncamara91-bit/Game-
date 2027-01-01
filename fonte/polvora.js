// ===================== ARMAS DA ÉPOCA (01/01/2027, aprovadas pelo dono): pistola, bacamarte, mosquete e mosquete longo de pederneira =====================
// Por dentro continuam se chamando revolver, espingarda, carabina e precisao: trocar o nome apagaria a arma de quem já joga e quebraria a sala.
// Cano em +z, mão em (0,-.06,-.03), lado direito em -x, igual às armas de hoje. Devolve geometria com cor, para o material do jogo.
function armasEpoca(T){
 const MAD=0x8d5029,MADE=0x5b301a,MADC=0xa9683a,ACO=0x8f979d,FER=0x555b63,LAT=0xdba43c,PED=0x2f2b2b,COR=0xcaa777,c=new T.Color();
 const pinta=(g,cor)=>{g=g.index?g.toNonIndexed():g;for(const k of Object.keys(g.attributes))if(k!=='position')g.deleteAttribute(k);const n=g.attributes.position.count,a=new Float32Array(n*3);c.setHex(cor);for(let i=0;i<n;i++)a.set([c.r,c.g,c.b],i*3);g.setAttribute('color',new T.BufferAttribute(a,3));g.computeVertexNormals();return g};
 const junta=L=>{const n=L.reduce((s,g)=>s+g.attributes.position.count,0),g=new T.BufferGeometry();for(const k of ['position','color','normal']){const a=new Float32Array(n*3);let o=0;for(const m of L){a.set(m.attributes[k].array,o);o+=m.attributes[k].array.length}g.setAttribute(k,new T.BufferAttribute(a,3))}return g};
 // perfil de lado (z,y) com espessura w; pontos lisos pela curva
 const perfil=(P,w,cor,{b=.007,x=0,liso=1,n=26}={})=>{const s=new T.Shape(liso?new T.CatmullRomCurve3(P.map(p=>new T.Vector3(p[0],p[1],0)),true,'catmullrom',.35).getPoints(n).slice(0,-1).map(v=>new T.Vector2(v.x,v.y)):P.map(p=>new T.Vector2(...p)));
  const g=new T.ExtrudeGeometry(s,{depth:Math.max(.001,w-2*b),bevelEnabled:b>0,bevelSize:b*.8,bevelOffset:-b*.8,bevelThickness:b,bevelSegments:1,curveSegments:4});g.translate(0,0,-(w-2*b)/2);g.rotateY(-Math.PI/2);g.translate(x,0,0);return pinta(g,cor)};
 const torno=(P,cor,y=0,seg=8,x=0)=>{const g=new T.LatheGeometry(P.map(([z,r])=>new T.Vector2(r,z)),seg,Math.PI/seg);g.rotateX(Math.PI/2);g.translate(x,y,0);return pinta(g,cor)};
 const bola=(r,cor,p,e=[1,1,1])=>{const g=new T.IcosahedronGeometry(r,1);g.scale(...e);g.translate(...p);return pinta(g,cor)};
 const cx=(a,b,d,cor,p,rx=0)=>{const g=new T.BoxGeometry(a,b,d);g.rotateX(rx);g.translate(...p);return pinta(g,cor)};
 const fio=(P,r,cor,n=7)=>pinta(new T.TubeGeometry(new T.CatmullRomCurve3(P.map(p=>new T.Vector3(...p))),n,r,5,false),cor);
 // fecho de pederneira: chapa, cão com a pedra, caçoleta e batente
 const fecho=(x,z,y,e=1,met=ACO)=>{const P=(L)=>L.map(([a,b])=>[z+a*e,y+b*e]),X=x-.004;return[
  perfil(P([[-.062,-.004],[-.03,-.016],[.04,-.014],[.062,-.002],[.05,.014],[0,.016],[-.035,.013]]),.01,met,{b:.002,x:X,n:16}),
  perfil(P([[-.022,-.006],[-.008,-.005],[-.01,.014],[-.021,.027],[-.014,.04],[.004,.042],[.004,.053],[-.016,.056],[-.032,.043],[-.034,.025],[-.026,.01]]),.012,FER,{b:.002,x:X-.01,n:22}),
  cx(.02*e,.007*e,.03*e,FER,[X-.01,y+.0475*e,z+.006*e]),cx(.015*e,.011*e,.02*e,PED,[X-.01,y+.039*e,z+.014*e]),
  torno([[0,.0001],[0,.005*e],[.016*e,.004*e],[.018*e,.0001]],FER,0,6).rotateX(-Math.PI/2).translate(X-.01,y+.049*e,z+.0*e),
  cx(.018*e,.01*e,.03*e,LAT,[X-.008,y+.014*e,z+.036*e]),
  perfil(P([[.03,.02],[.06,.02],[.06,.028],[.045,.03],[.05,.053],[.04,.055],[.031,.031]]),.018*e,met,{b:.002,x:X-.008,n:18}),
  fio([[X-.006,y+.006*e,z+.062*e],[X-.007,y+.02*e,z+.075*e],[X-.007,y+.026*e,z+.06*e]],.0028*e,FER,4)]};
 const guarda=(z,y,e=1,cor=LAT)=>[fio([[0,y+.004,z+.055*e],[0,y-.022*e,z+.045*e],[0,y-.036*e,z+.012*e],[0,y-.026*e,z-.022*e],[0,y-.006,z-.045*e]],.0042*e,cor,9),fio([[0,y+.004,z+.014*e],[0,y-.012*e,z+.016*e],[0,y-.024*e,z+.006*e]],.0036*e,FER,4)];
 const cinta=(z,y,w,h,d=.016,cor=LAT)=>perfil([[z-d/2,y-h/2],[z+d/2,y-h/2],[z+d/2,y+h/2],[z-d/2,y+h/2]],w,cor,{b:.003,liso:0});
 const A={};
 // ---------- PISTOLA: curta, cabo curvo com ponta de latão
 A.pistola=junta([
  perfil([[.324,.05],[.2,.05],[.06,.05],[.02,.05],[-.02,.036],[-.055,0],[-.082,-.055],[-.105,-.098],[-.088,-.125],[-.052,-.118],[-.038,-.082],[-.014,-.036],[.03,-.006],[.12,.004],[.25,.014],[.324,.02]],.044,MAD,{b:.009,n:44}),
  torno([[.03,.0001],[.03,.0205],[.09,.0195],[.11,.0165],[.34,.0135],[.352,.0135],[.354,.0175],[.37,.0175],[.37,.009],[.34,.008],[.34,.0001]],ACO,.05),
  bola(.031,LAT,[0,-.112,-.083],[.86,.72,1]),bola(.008,LAT,[0,-.137,-.086]),
  cinta(.318,.042,.046,.054,.022),cinta(.2,.04,.046,.062,.011),
  torno([[.11,.0001],[.11,.0045],[.318,.0045],[.325,.0065],[.338,.0065],[.338,.0001]],MADE,.014,6),
  cx(.004,.008,.012,LAT,[0,.069,.36]),...fecho(-.022,.028,.03,1),...guarda(.0,-.004,1),
  perfil([[-.05,-.002],[.06,-.002],[.06,.02],[-.04,.016]],.007,LAT,{b:.0015,x:.0225,n:14})]);
 const coronha=(o={})=>{const {w=.046,fim=.6,cor=MAD,alto=0,gr=1}=o;return perfil([[fim,.052],[fim*.55,.052],[.08,.053],[.02,.058],[-.01,.045],[-.06,.018+alto],[-.15,.012+alto*1.4],[-.33,-.002+alto],[-.342,-.03],[-.33,-.122*gr],[-.25,-.096*gr],[-.15,-.062],[-.07,-.036],[-.01,-.014],[.06,-.004],[fim*.5,.01],[fim,.022]],w,cor,{b:.009,n:60})};
 const soleira=(cor,gr=1)=>perfil([[-.347,.004],[-.33,.002],[-.325,-.118*gr],[-.34,-.122*gr],[-.352,-.06]],.047,cor,{b:.004,n:14});
 // ---------- BACAMARTE: curto e gordo, boca de sino de latão
 A.bacamarte=junta([coronha({fim:.292,w:.054,cor:MADC}),soleira(LAT),
  torno([[.02,.0001],[.02,.032],[.1,.03],[.112,.034],[.126,.034],[.136,.027],[.34,.025],[.4,.029],[.46,.041],[.505,.061],[.52,.066],[.53,.066],[.53,.058],[.47,.032],[.44,.0001]],LAT,.062,10),
  torno([[.452,.0001],[.452,.033]],PED,.062,10),
  cinta(.285,.05,.06,.086,.024,FER),torno([[.1,.0001],[.1,.006],[.32,.006],[.33,.0085],[.345,.0085],[.345,.0001]],MADE,.01,6),
  ...fecho(-.027,.03,.032,1.12),...guarda(.0,-.006,1.1,FER),perfil([[-.05,0],[.07,0],[.07,.024],[-.04,.018]],.007,FER,{b:.0015,x:.0275,n:14})]);
 // ---------- MOSQUETE: comprido, três cintas, vareta
 A.mosquete=junta([coronha({fim:.92,w:.046}),soleira(ACO),
  torno([[.02,.0001],[.02,.0225],[.12,.021],[.16,.0175],[1.02,.0135],[1.02,.0085],[.99,.0001]],ACO,.054),
  ...[.3,.62,.91].map(z=>cinta(z,.043,.05,.066,z>.9?.034:.018,ACO)),torno([[.14,.0001],[.14,.0045],[.97,.0045],[.975,.0075],[.99,.0075],[.99,.0001]],FER,.016,6),
  cx(.005,.01,.014,LAT,[0,.07,1.0]),...fecho(-.023,.03,.032,1.1),...guarda(0,-.006,1.1,ACO),
  fio([[0,.008,.3],[0,-.05,.2],[0,-.1,.02],[0,-.12,-.14],[0,-.088,-.25]],.0065,COR,14)]);
 // ---------- MOSQUETE LONGO: cano de oito lados, madeira escura, apoio do rosto, latão trabalhado, alça e massa de mira
 A.longo=junta([coronha({fim:1.153,w:.048,cor:MADE,alto:.01,gr:1.06}),soleira(LAT,1.06),
  torno([[.02,.0001],[.02,.0245],[.4,.021],[1.235,.0175],[1.235,.0085],[1.2,.0001]],FER,.056),
  ...[.34,.64,.92].map(z=>cinta(z,.044,.052,.072,.012)),cinta(1.143,.044,.052,.068,.034),torno([[.14,.0001],[.14,.005],[1.19,.005],[1.19,.0001]],MADC,.016,6),
  cx(.02,.014,.012,LAT,[0,.083,.21]),cx(.004,.014,.02,LAT,[0,.08,1.2]),
  perfil([[-.3,-.02],[-.22,-.012],[-.15,-.014],[-.14,-.03],[-.22,-.052],[-.3,-.062]],.012,LAT,{b:.003,x:-.022,n:18}),
  perfil([[-.27,.004],[-.18,.006],[-.13,-.01],[-.18,-.036],[-.27,-.04]],.022,MADE,{b:.006,x:.024,n:18}),
  ...fecho(-.024,.03,.034,1.1,FER),...guarda(0,-.006,1.12)]);
 return A}
{const A=armasEpoca(THREE);for(const [k,n] of [['revolver','pistola'],['espingarda','bacamarte'],['carabina','mosquete'],['precisao','longo']]){const g=A[n];g.userData={k,l:0,nl:1};GEO[k]=g}}
// desenhos dos botões: pistola, bacamarte, mosquete, chumbo e polvorinho (recarregar)
const ICPV={revolver:'M92 196h300v-16h42v62H300l-96 12c-14 4-22 14-30 32l-50 112c-8 18-26 22-44 14l-22-10c-16-8-20-24-12-42l62-130c-14-6-24-16-16-34zM150 190c-26-24-22-62 12-72h48v24h-36c-14 6-12 24 6 36v12zM214 190l12-52h20l-8 52z',
 espingarda:'M14 262l96-24 60-34h170l104-52h30v148h-30l-104-46h-96l-60 26-170 84zM176 200c-22-20-18-52 10-60h40v20h-30c-10 6-10 20 6 30v10zM232 200l10-42h18l-8 42z',
 carabina:'M10 268l112-22 46-26h322v24H330v16H224l-46 18-168 72zM170 216c-20-18-16-46 8-54h36v18h-26c-10 6-8 18 6 26v10zM222 216l8-38h16l-6 38z',
 cartucho:'M256 92a62 62 0 1 1 0 124 62 62 0 0 1 0-124zM168 236a62 62 0 1 1 0 124 62 62 0 0 1 0-124zM344 236a62 62 0 1 1 0 124 62 62 0 0 1 0-124z',
 bala:'M256 128a128 128 0 1 1 0 256 128 128 0 0 1 0-256zm-46 48a66 66 0 0 0-38 62h26c2-20 12-32 28-38z',
 tambor:'M56 96l74-30c6 126 74 214 208 250l-20 66C150 352 56 244 56 96zM360 322l44 12-18 62-44-12zM424 346l36 10-6 24-36-10z'};ICPV.precisao=ICPV.carabina;Object.assign(IC,ICPV);
