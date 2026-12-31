// ===================== ROTEIRO DE TESTE: uma coisa de cada vez, "Ir" leva até o lugar, e depois Sim ou Não. Só na versão do dono; a dos amigos sai sem ele (ROTON) =====================
// guardado fora do jogo salvo ('mare_rot'), para não sumir em jogo novo. Passo novo: entra em ROTP com nome curto e único. ok(b) diz que foi feito (b = como estava antes); sem ok, a pessoa toca em Já fiz
const ROTON=false,RTK='mare_rot';let ROT={r:{},n:{},on:1,fim:[]};try{ROT=Object.assign(ROT,JSON.parse(localStorage.getItem(RTK)||'{}'))}catch(e){}
const gRT=()=>{try{localStorage.setItem(RTK,JSON.stringify(ROT))}catch(e){}},temRT=o=>{for(const k in o)S.inv[k]=max(S.inv[k]||0,o[k])},horaRT=h=>{if(S.h>h+.2)S.dia++;S.h=h},solRT=()=>{S.cli={k:'sol',h:14};S.chuva=0};
// leva a pessoa: em terra, ou para o mar em cima do navio
const irRT=(x,z,r=0,f)=>()=>breu(()=>{RTlimpa();S.eu.x=x;S.eu.z=z;S.eu.r=r;CAM.yaw=r;CAM.d=min(CAM.d,13);camOk=false;TP.k=null;f&&f();salvar()});
function RTlimpa(){if(MI.on)guarda();if(LNT.on)fechaN();PU=null;CHAO_=null;if(SBI)SBI=null;if(SL&&!SL.aberta)saiuS();S.mont=false;S.bordo=null;nadando=false;ndQ=0;vel=0;NAU.v=NAU.w=0;modoB()}
function navioRT(){if(!S.fr.l.some(n=>CLS[n.k].oz>5&&n.st!=='fundo')){S.fr.l.push(novaNau('medio'))}const A=nauA();if(!A||CLS[A.k].oz<=5){if(A)A.st='doca';noCais(S.fr.l.findIndex(n=>CLS[n.k].oz>5&&n.st!=='fundo'))}const B=nauA();if(!B.n){B.n=6;vesteN(B.k)}B.bp=max(B.bp,20);B.bi=max(B.bi,10);return B}
const marRT=(x,z,r,f,l=1)=>()=>breu(()=>{RTlimpa();const A=navioRT();navega(.01);Object.assign(S.nav,{x,z,r});rt.length=0;S.bordo={x:l?0:.75,z:l?C.lz:(C.gav?.z??0)-1.05,r:0,l:l?1:0};S.fez.bordo=1;CAM.yaw=r;CAM.d=l?C.cam:C.cam2;camOk=false;modoB();f&&f(A);salvar()});
const portoRT=(k,r)=>()=>irRT(LJP[k][0],LJP[k][1],r||0)(),puP=(...k)=>()=>PU&&k.includes(PU.k),maisRT=k=>b=>(S.inv[k]||0)>b.inv[k],lojaRT=k=>()=>painel==='loja'&&LJA===k,fogoRT=()=>[L.fogo[0]+1.9,L.fogo[1]+.6,-1.9];
const carRT=()=>{const o=OBS.find(o=>abs(o.r-1.5)<.01&&hypot(o.x-L.fogo[0],o.z-L.fogo[1])<9)||{x:3,z:7};irRT(o.x+2.4,o.z,-PI/2)()};
const ROTP=[
['Corpo','Andar e correr','Ande devagar e depois corra. Veja se o tranco sumiu.',b=>(b.a=b.a||vel>.5&&vel<2)&&vel>4.6,irRT(0,196,PI)],
['Corpo','Gente nova','Olhe o seu personagem e o povo da cidade.',null,irRT(0,208,PI)],
['Corpo','Pular','O botão foi para baixo do botão da arma. Pule parado e correndo.',puP('pulo')],
['Corpo','Subir em cima das coisas','Fique de frente para a charrete e toque em pular. Depois ande para fora.',puP('cima'),carRT],
['Corpo','Subir em pedra e barril','Pule de frente para um barril ou uma pedra até o seu peito.',puP('cima'),irRT(-6.6,206,PI)],
['Corpo','Pisar na fogueira','Passe por cima do fogo: o pé queima e depois apaga.',()=>quT>0,()=>irRT(L.fogo[0]+4,L.fogo[1],-PI/2)()],
['Corpo','Zoom e copiar do celular','Toque várias vezes no mesmo lugar e segure o dedo na tela: nada pode abrir.',null],
['Corpo','Criar personagem','Mexa no nome, no corpo e no rosto, arraste para girar e toque em Pronto. Veja se a pessoa saiu como você montou.',null,()=>{RTlimpa();abreCria()}],
['Corpo','Barra de rolar','Na criação, puxe a barra laranja da esquerda. Depois aumente o Peito e a Cintura e veja se as costas ficam no lugar.',null,()=>{RTlimpa();abreCria()}],
['Corpo','Cabelo crespo e gente sólida','Na criação, em Cabelo, prove black power, dreads, enroladinho e dois coques. Depois ande e esbarre em alguém: um não pode entrar no outro.',null,()=>{RTlimpa();abreCria()}],
['Corpo','Guarda-roupa novo','Na criação, em Roupa, abra Conjuntos e escolha um. Depois abra Camisa, Calça e Chapéu, troque as peças e as cores e toque em Pronto.',null,()=>{RTlimpa();abreCria();const b=document.querySelector('[data-ab=roupa]');b&&b.click()}],
['Comida','Montar a fogueira','No alforje, aba Criar, em Fogo e comida.',b=>fgs().length>b.fg,()=>irRT(9,16,0,()=>{temRT({galho:20,pedra:12,madeira:6});solRT();if(fgs().length>2){S.fgs.shift();refazFg()}})()],
['Comida','Peixe na fogueira','Use a fogueira, ponha o peixe e veja o tempo contar. Saia de perto, volte e pegue.',maisRT('p_assado'),()=>irRT(...fogoRT(),()=>temRT({peixe:4,carne:2,galho:8}))()],
['Comida','Água do rio na panela','Encha a panela no rio.',maisRT('aguar'),()=>irRT(...RTrio(),()=>{S.pan||={d:300,m:300};S.inv.aguar=S.inv.aguaf=0;S.sede=40;vrM&&0})()],
['Comida','Ferver a água','Na fogueira: a água do rio vira água fervida.',maisRT('aguaf'),()=>irRT(...fogoRT(),()=>{temRT({aguar:3});S.pan||={d:300,m:300}})()],
['Comida','Beber direto do rio','Beba sem ferver: você passa mal. Água fervida ajuda a melhorar.',()=>S.doe>0,()=>irRT(...RTrio(),()=>{S.sede=30;S.inv.aguar=6;S.inv.aguaf=0;S.doe=0})()],
['Comida','Quanto a comida dura','No alforje, veja quanto tempo dura cada comida. A estragada faz mal.',null,()=>{temRT({peixe:3,p_assado:2,podre:1});abre('alf')}],
['Comida','Fogão de casa','Em casa: lenha no fogão, prato na panela, espere e pegue.',null,()=>irRT(0,-8.8,PI,()=>{temRT({madeira:6,peixe:3,mandioca:3,tomate:3,milho:3,leite:3});S.pan||={d:300,m:300}})()],
['Oficina','Mandar fazer tábuas','Na carpintaria do rancho: peça, espere o tempo e pegue.',maisRT('tabua'),()=>irRT(L.banca[0],L.banca[1]+3.2,PI,()=>temRT({madeira:12}))()],
['Oficina','Encomendar no porto','Na carpintaria do porto, aba Encomendar. Volte para buscar.',maisRT('tabua'),()=>irRT(...LJP.carp,PI,()=>{temRT({madeira:12});S.din=max(S.din,500)})()],
['Oficina','Aba Criar no alforje','Escolha uma categoria e faça uma vara.',b=>varas().length>b.va,()=>{temRT({galho:12,fibra:8,tecido:4,linha:2});S.varas=varas().slice(0,2);abre('alf')}],
['Oficina','Ferramenta que gasta','Na forja do rancho, conserte uma ferramenta de ferro.',null,()=>irRT(L.forja[0]-1.5,L.forja[1]+3,PI,()=>{for(const k of ['machado','picareta','enxada'])S.fer[k]=1;fdF();S.fd.machado=120;temRT({ferro:4,carvao:4,minerio:4})})()],
['Oficina','Regador e lampião','No mercado do porto. O lampião acende sozinho de noite.',()=>S.fer.regador&&S.fer.lampiao,()=>irRT(LJP.merc[0]-.5,LJP.merc[1]+1.5,PI,()=>{S.din=max(S.din,500);S.fer.regador=S.fer.lampiao=0})()],
['Terra','Cortar árvore','Uma fina e uma grossa: a grossa rende mais.',maisRT('madeira'),()=>irRT(38,-22,0,()=>{S.fer.machado=1;fdF()})()],
['Terra','Minerar','Na mina: a picareta tem que encostar na pedra.',b=>['pedra','carvao','minerio'].some(k=>S.inv[k]>b.inv[k]),()=>irRT(L.mina[0]+2,L.mina[1]+8,PI,()=>{S.fer.picareta=1;fdF()})()],
['Terra','Rachar lenha','No cepo ao lado da carpintaria.',maisRT('galho'),()=>irRT(CEPO[0][0]+1.4,CEPO[0][1],-PI/2,()=>{temRT({madeira:8});S.fer.machado=1;fdF()})()],
['Terra','Cana na roça','Are, plante a muda, regue e colha. O moinho faz açúcar.',null,()=>irRT(L.roca[0],L.roca[1]-4,0,()=>{temRT({m_cana:3});S.fer.enxada=1;fdF()})()],
['Água','Nadar cansa','Nade um pouco e veja a energia cair. Pare e boie: ela volta devagar.',b=>nadando&&S.ene<b.ene-12,()=>irRT(-26,246,0,()=>S.ene=100)()],
['Água','Escada do cais','Nade até uma escada do cais e suba.',puP('escada'),()=>irRT(1.6,245,1)()],
['Água','Descer pela escada','De cima do cais, na beira da escada, desça para a água.',b=>PU&&PU.k==='escada'&&PU.d<0,()=>irRT(4.6,243,-PI/2)()],
['Água','Escada do navio','Nadando, chegue no costado e suba a bordo pela escada.',puP('escN'),()=>breu(()=>{RTlimpa();navioRT();noCais(S.fr.at);navega(.01);S.eu.x=S.nav.x;S.eu.z=S.nav.z+C.ox+2.4;S.eu.r=CAM.yaw=PI;camOk=false})],
['Água','Cordas','Na ponta do cais, balance e solte sobre a água.',puP('corda'),irRT(CORDAS[0].x-1.9,264,PI/2,()=>{const A=nauA();if(A){A.st='doca';S.fr.at=-1}})],
['Água','Riachos','Olhe onde o riacho cai no rio: sem degrau de água.',null,()=>irRT(...RTrio())()],
['Luta','Passos na luta','Com o cutelo, bata andando: as pernas têm que dar passos, sem deslizar.',b=>MI.on&&Arm().br&&!Arm().punho&&MI.gs>.5&&vel>.8,()=>irRT(...ARMR.loc(-3,7),0,()=>{S.arm.d.cutelo=100;poeW('cutelo');if(S.arm.tem.includes('cutelo'))S.arm.sel='cutelo'})()],
['Luta','Modo soco','Na roda das armas, escolha a mão. Soque o boneco perto do armeiro.',()=>MI.on&&Arm().punho&&MI.gs>.4,()=>irRT(...ARMR.loc(-3,6.4),0)()],
['Luta','Esquivar e rolar','Com arma na mão, ande para um lado e toque no botão de baixo. Para trás também.',puP('esquiva'),()=>irRT(...ARMR.loc(-3,7),0)()],
['Luta','Defender','Com a lâmina na mão e parado, o mesmo botão defende.',puP('defende')],
['Luta','Marca do tiro','Atire em parede, árvore e chão. A marca fica.',b=>MTM.count>b.mt+2||mtI!==b.mi,()=>irRT(...ARMR.loc(-5,8),0,()=>{S.arm.sel='revolver';temRT({bala:40});S.arm.p.revolver=6})()],
['Luta','Sniper no que não foi visto','Mire longe: aparece embaçado e em cor. Dá para ver e acertar.',()=>MI.L,()=>irRT(ES_.x,ES_.z,PI,()=>{poeW('precisao');S.arm.d.precisao=100;S.arm.p.precisao=5;temRT({bala:40});if(!S.arm.tem.includes('precisao')){S.arm.moc=S.arm.moc.filter(k=>k!=='precisao');S.arm.bau=S.arm.bau.filter(k=>k!=='precisao');S.arm.tem.push('precisao');arrumaW()}S.arm.sel='precisao'})()],
['Luta','Bandidos e torre','No acampamento: derrube o vigia, suba na torre e pule lá de cima.',b=>PU&&PU.k==='alto'&&!PU.m,()=>irRT(CB.x-20,CB.z+16,2.2,()=>{S.vida=100;temRT({bala:60,cartucho:20})})()],
['Navio','Subir no mastro','No convés, perto do mastro grande.',b=>PU&&PU.k==='alto'&&PU.m,marRT(-20,335,0,null,0)],
['Navio','Luneta da gávea','Lá em cima, toque na luneta e olhe a ilha. Mude o aumento.',()=>LNT.on],
['Navio','Pular do mastro','Da gávea, pule no mar.',b=>{if(naGav())b.g=1;return b.g&&nadando}],
['Navio','Corda do navio','No convés, balance na corda do lado e solte.',b=>PU&&PU.k==='corda'&&PU.q.s,marRT(-20,335,0,null,0)],
['Navio','Navegar sozinho','Ande para a frente, solte o guia e olhe para o lado. Puxe para trás e ele para.',b=>CRZ>0&&crD<=0,marRT(-20,310,.6)],
['Navio','Vento por todos os lados','Contra o vento anda pouco; de lado, melhor; com ele nas costas, muito. Tente ir em zigue-zague.',null,marRT(-20,320,0)],
['Navio','Ondas no temporal','Vai fechar o tempo. Veja as ondas crescerem.',null,marRT(-20,330,.8,()=>{S.cli={k:'temporal',h:1.6};S.chuva=1.6})],
['Navio','Balde na tela','Está entrando água: toque no balde embaixo e veja o número cair.',b=>{const A=nauA();if(!A)return;b.w=max(b.w||0,A.a);return A.a<b.w-12},marRT(-20,330,0,A=>{solRT();A.a=48;A.c=40;A.v=45;temRT({madeira:20,ferro:6,corda:8,lona:8});S.prof.carp=1})],
['Navio','Furo e vela na tela','Toque no furo e na vela para consertar.',b=>{const A=nauA();return A&&(b.c??=A.c)<A.c-5},marRT(-20,330,0,A=>{A.c=min(A.c,40);A.v=min(A.v,45);temRT({madeira:20,ferro:6,corda:8,lona:8});S.prof.carp=1})],
['Navio','Trocar a bala','Segure o dedo no canhão: aparece a outra bala. Toque nela.',b=>{const A=nauA();return A&&(b.mu??=A.mu)!==A.mu},marRT(-20,330,0)],
['Navio','Canhão','Olhe para o lado e atire.',b=>NAU.rc>0,marRT(-20,330,0)],
['Navio','Carga em duas telas','No botão do barco, aba Carga: passe algo de um lado para o outro.',b=>{const A=nauA();return A&&JSON.stringify(A.p)!==(b.p??=JSON.stringify(A.p))},marRT(-20,330,0,A=>{A.p.rum=(A.p.rum||0)+12;temRT({tabua:12,peixe:3})})],
['Navio','Equipar no estaleiro','Toque em Equipar e ponha proa, gancho e reforço.',b=>nEq(nauA())>0,()=>irRT(17.5-5.6,214.5,PI/2,()=>{navioRT();noCais(S.fr.at);S.din=max(S.din,3000)})()],
['Navio','Içar barril','Com o gancho, chegue devagar perto de um barril no mar.',()=>!!ICA_,marRT(-34,330,PI/2,A=>{eqA(A).gancho=1;const b=BRL.find(b=>b.m.visible)||BRL[4];S.nav.x=b.x-13;S.nav.z=max(300,b.z);S.nav.r=PI/2})],
['Navio','Marujos','Contrate no balcão da taverna e veja se aparecem no convés.',()=>nTrp()>0,()=>irRT(...LJP.tav,PI,()=>{navioRT();noCais(S.fr.at);S.din=max(S.din,500)})()],
['Navio','Náufrago','Navegue em mar aberto até ouvir socorro. Chegue devagar e puxe.',b=>S.fez.nfg===S.dia,marRT(-20,350,0,()=>{S.fez.nfg=0;nfgP();NFG.on=false;NFG.esp=1})],
['Navio','Segura!','A vela negra vem aí. Toque em Segura! antes do tiro.',()=>sgT>0,marRT(-10,350,0,A=>{A.c=A.v=100;A.a=0;criaI('medio')})],
['Navio','Abordagem','Baixe o casco dele até a metade, encoste e vença no duelo.',()=>painel==='duelo'||INI.duel,marRT(-10,350,0,A=>{A.c=A.v=100;A.a=0;for(let i=0;i<6&&!noMarI();i++)criaI('medio');if(noMarI()){INI.c=45;INI.x=S.nav.x+26;INI.z=S.nav.z+10}})],
['Navio','Ficar com o navio','Depois de vencer, fique com ele e mande trabalhar pela docagem.',null],
['Navio','Forte do mar','Derrube o forte: o mar ganha cor.',()=>forteV(),marRT(-86,352,-2.1,A=>{A.c=A.v=100;A.a=0;A.bp=60;A.bi=40})],
['Navio','Viagem','Pelo botão do barco, viaje para um lugar já visto.',b=>hypot(S.nav.x-(b.nx??=S.nav.x),S.nav.z-(b.nz??=S.nav.z))>60,marRT(ILH.x-10,ILH.z-40,0,A=>{(S.vis||={}).bau=1;A.com=A.agua=30;S.din=max(S.din,500);INI.st&&someI()})],
['Desenho','Cor que sai na chuva','Vai chover: casas e árvores voltam para o lápis. Espere secar e a cor volta.',b=>{if((CLV.mo||0)>.6)b.m=1;return b.m&&CLV.mo<.05},irRT(0,212,PI,()=>{S.cli={k:'chuva',h:2.2};S.chuva=2.2})],
['Desenho','Tela do mapa','Só a arte da ilha e a sua marca.',()=>painel==='mapa',()=>{temRT({mapa:1})}],
['Desenho','Clima e estações','Jogue alguns dias (10 minutos cada) e veja neblina, chuva e a cor da mata.',null],
['Trancas','Molas que mudam','Abra e feche a mesma tranca duas vezes: a ordem das molas muda. Uma volta sozinha, outra emperra.',()=>painel==='gaz',()=>{temRT({gazua:9});abreGz('porta',1,()=>aviso('Abriu!',2),'roteiro')}],
['Trancas','Abrir com dois dedos','Segure com o esquerdo, use o direito e gire com os dois, devagar.',()=>GZN&&GZN.abre>0,()=>{temRT({gazua:9});const q=cadZ();q.k.rot2=0;abreGz('cadeado',1,()=>aviso('Abriu!',2),'rot2')}],
['Trancas','Casa da cidade','Abra uma pela senha e outra com a gazua. Pegue o que está na mesa.',()=>!!SL&&!SL.aberta,()=>{const s=CASC[0];temRT({gazua:9});irRT(...(s.pt||locS(s,0,s.p+1.6)),0,()=>horaRT(22.5))()}],
['Trancas','Baú trancado','O da ilha do tesouro: senha ou gazua.',()=>S.fez.bau===1||painel==='senha',()=>irRT(BAU[0]+1.6,BAU[1],-PI/2,()=>{S.fez.bau=0;temRT({gazua:9})})()],
['Trancas','Cofre da igreja','De noite, atrás do púlpito.',()=>painel==='gaz',()=>irRT(...locI(0,-5.7),0,()=>{horaRT(23);S.igr=-9;temRT({gazua:9})})()],
['Trancas','Ser denunciado','Deixe alguém ver o roubo e depois acerte a multa com o padre.',()=>!!S.proc],
['Trancas','Cofre do banco','Depois das 22h, com três gazuas.',null,()=>irRT(BCO.x+3,BCO.z,-PI/2,()=>{horaRT(22.6);temRT({gazua:9})})()],
['Cidade','Igreja por dentro','Entre andando, veja a câmera e sente no banco.',()=>!!SBI,()=>irRT(...locI(0,9.5),IGR.r+PI,()=>{horaRT(9.2);S.proc=null})()],
['Cidade','Culto e sino','Às 9h ou às 18h, ouça o Padre Sabiá.',null,()=>irRT(...locI(0,5),IGR.r+PI,()=>horaRT(9.1))()],
['Cidade','Irmã Marry e a sopa','Das 11h às 17h a mesa está lá.',null,()=>irRT(...locI(-2,11),IGR.r+PI,()=>horaRT(11.4))()],
['Cidade','Velho Matias','Chegue perto: ele bate com a muleta.',null,()=>irRT(VELHO.x+3,VELHO.z,-PI/2)()],
['Cidade','Roda de música','No porto, das 18h30 às 23h30. Dance.',()=>CHAO_==='dance-simple',()=>irRT(MUS.x+2.6,MUS.z+1,-2,()=>{horaRT(19);solRT()})()],
['Cidade','Preço que muda','Compre e venda a mesma coisa na carpintaria, no ferreiro e no mercado.',()=>painel==='loja',()=>irRT(...LJP.ferr,0,()=>{S.din=max(S.din,800);temRT({ferro:6,minerio:9})})()],
['Cidade','Trabalhar e entregar','Aba Trabalhar: faça uma peça e leve uma carga até a outra loja.',b=>!!S.ent,()=>irRT(...LJP.carp,PI,()=>{(S.lic||={}).carp=1;S.ene=100})()],
['Cidade','Sociedade','Compre 20% da carpintaria e escolha o que ela faz primeiro.',()=>!!S.soc?.carp,()=>irRT(...LJP.carp,PI,()=>S.din=max(S.din,900))()],
['Cidade','Moinho, taverna e panos','Entre nas três. No moinho, encomende farinha ou pão.',lojaRT('moi'),()=>irRT(...LJP.moi,PI,()=>{S.din=max(S.din,300);temRT({milho:8,mandioca:8})})()],
['Cidade','Preço do armazém','Venda muito da mesma coisa e veja o valor cair.',()=>painel==='arm',()=>irRT(...TRA.loc(0,4.6),0,()=>temRT({madeira:60,pedra:60}))()],
['Casa','Banco e ações','Guarde e tire dinheiro. Compre uma ação.',()=>painel==='banco',()=>irRT(BCO.x+3,BCO.z,-PI/2,()=>{horaRT(10);S.din=max(S.din,3000)})()],
['Casa','Construir a casa','Compre a planta do barraco, saia da cidade e toque no martelo.',b=>(S.cas||[]).length>b.cas,()=>irRT(BCO.x+3,BCO.z,-PI/2,()=>{horaRT(10);S.din=max(S.din,3000)})()],
['Casa','Terminar a obra','Cave, ponha o material e martele até a porta.',null,()=>{const o=(S.cas||[])[0];temRT({tabua:90,madeira:60,pedra:60,prego:120,barro:60,tijolo:60,telha:60,porta:2,galho:60,ferro:12});S.fer.martelo=1;if(o)irRT(o.x+6,o.z+6,-2.3)();else aviso('Primeiro escolha o lugar da casa.',3)}],
['Casa','Móveis e baú','Na sua casa pronta: ponha a cama e o baú, durma e guarde algo.',null,()=>temRT({cama:1,mesa:1,bauP:1,fogaoI:1})],
['Casa','Fazenda com empregados','Erga a sede, contrate o lavrador e veja o baú no dia seguinte.',null],
['Mundo','Jóquei','Vá montado até o Seu Galdino e corra as duas voltas.',null,()=>irRT(GALD.x+3,GALD.z-3,0,()=>{Object.assign(S.cav,{x:GALD.x+6,z:GALD.z-4,r:0});S.din=max(S.din,100);S.vig=100;solRT()})()],
['Mundo','Ilha do submundo','Fale com o barqueiro no cais e ande pelas passarelas.',()=>!!SL&&!!SL.aberta,()=>irRT(5.8,252.4,0,()=>{horaRT(18.6);S.din=max(S.din,500);temRT({joia:3})})()],
['Mundo','Dinheiro sujo','Na ilha, venda uma joia ao fundidor e limpe o dinheiro com o agiota.',()=>(S.sujo||0)>0],
['Mundo','Vulto e guarda','De noite, ache o vulto em um beco. De dia, passe pelo guarda com contrabando.',null,()=>irRT(...BEC[S.dia%BEC.length],0,()=>horaRT(21))()],
['Mundo','Bateria','Jogue 10 minutos em Economia. Troque no alforje, em Bateria, e compare calor e movimento.',null],
['Mundo','Nascer na praia','Comece um jogo novo: cada vez uma praia. O roteiro continua de onde parou.',null],
['Mundo','Fluidez geral','Ande 5 minutos na cidade e 5 no mar. Diga onde travou ou esquentou.',null]];
function RTrio(){const z=20;let x=rioX(z)-14;for(let i=0;i<60&&riaD(x,z)>4&&alt(x,z)>.1;i++)x+=.3;return[x,z,PI/2]}
const chRT=i=>ROTP[i][1],feitos=()=>ROTP.filter(p=>ROT.r[p[1]]).length;let RTI=-1,RTB=null,RTM='',rtT=0;
const proxRT=()=>{const fila=ROTP.map((_,i)=>i).filter(i=>!ROT.r[chRT(i)]&&!ROT.fim.includes(chRT(i)));if(fila.length)return fila[0];const d=ROT.fim.find(n=>!ROT.r[n]);return d?ROTP.findIndex(p=>p[1]===d):-1};
const fotoRT=()=>({inv:{...S.inv},fg:fgs().length,va:varas().length,ene:S.ene,mt:MTM.count,mi:mtI,cas:(S.cas||[]).length});
const cxRT=document.createElement('div');cxRT.id='rot_';cxRT.className='hud';cxRT.hidden=true;$('tela').appendChild(cxRT);
function desenhaRT(){const p=ROTP[RTI];if(!p){cxRT.innerHTML='<strong>Roteiro terminado!</strong><p>Abra o alforje para copiar o resultado e me mandar.</p><div><button data-rt="some">Fechar</button></div>';return}const n=`<small>${feitos()+1} de ${ROTP.length} · ${p[0]}</small>`;
 cxRT.classList.toggle('per',RTM==='per');cxRT.innerHTML=RTM==='nao'?`${n}<strong>O que deu errado?</strong><input maxlength="240" placeholder="Pode deixar vazio" autocomplete="off"><div><button class="s" data-rt="nota">Seguir</button></div>`:RTM==='per'?`${n}<strong>${p[1]}</strong><p>Funcionou como você queria?</p><div><button class="s" data-rt="sim">Sim</button><button class="n" data-rt="nao">Não</button></div>`:RTM==='min'?`<button class="mi" data-rt="abre">${ic('certo')}<b>${p[1]}</b></button>`:`${n}<button class="x" data-rt="min" aria-label="Encolher">–</button><strong>${p[1]}</strong><p>${p[2]}</p><div>${p[4]?'<button class="v" data-rt="ir">Ir</button>':''}<button class="s" data-rt="fiz">Já fiz</button><button data-rt="dep">Depois</button></div>`}
function passoRT(){RTI=proxRT();RTB=fotoRT();RTM='';desenhaRT();gRT()}
function marcaRT(v,t){const n=chRT(RTI);ROT.r[n]=v;if(t)ROT.n[n]=t;ROT.fim=ROT.fim.filter(a=>a!==n);SOM.ok();passoRT()}
function clicaRT(k){if(k==='ir'){if(TRO||painel&&painel!=='alf')return;if(painel)fecha();RTB=null;ROTP[RTI][4]();setTimeout(()=>{if(!RTB)RTB=fotoRT()},700)}else if(k==='fiz'){RTM='per';desenhaRT()}else if(k==='sim')marcaRT('sim');else if(k==='nao'){RTM='nao';desenhaRT()}else if(k==='nota')marcaRT('não',cxRT.querySelector('input')?.value.trim());else if(k==='dep'){const n=chRT(RTI);ROT.fim=ROT.fim.filter(a=>a!==n).concat(n);passoRT()}else if(k==='min'){RTM='min';desenhaRT()}else if(k==='abre'){RTM='';desenhaRT()}else if(k==='some'){ROT.on=0;gRT()}SOM.toque()}
cxRT.addEventListener('click',e=>{const b=e.target.closest('button');if(b)clicaRT(b.dataset.rt)});for(const k of ['keydown','keyup'])cxRT.addEventListener(k,e=>{e.stopPropagation();if(k==='keydown'&&e.key==='Enter'&&RTM==='nao')clicaRT('nota')});
function roteiroT(dt){const v=ROTON&&ROT.on&&rodando&&!CRI&&!constr&&!RO.on&&!LNT.on&&!MI.L&&(!painel||RTM==='per'&&painel!=='gaz'&&0);if(ROTON&&ROT.on&&rodando&&RTI<0&&RTM!=='fim'){passoRT();if(RTI<0)RTM='fim'}if(cxRT.hidden===!!v)cxRT.hidden=!v;if(!ROTON||!ROT.on||!rodando||RTI<0||RTM==='per'||RTM==='nao'||(rtT-=dt)>0)return;rtT=.12;const p=ROTP[RTI];if(RTB&&!TRO&&p[3]){let f=false;try{f=p[3](RTB)}catch(e){}if(f){RTB=null;setTimeout(()=>{if(ROTP[RTI]===p){RTM='per';desenhaRT()}},1600)}}}
// no alforje: ligar, desligar e copiar o resultado
const tlRT=()=>ROTON?`<button class="t" data-rot="liga">${ic('certo')}<span>Roteiro de teste</span><span class="pr">${ROT.on?'desligar':'ligar'} · ${feitos()}/${ROTP.length}</span></button><button class="t" data-rot="copia">${ic('livro')}<span>Copiar o resultado</span></button>`:'';
const textoRT=()=>{const N=ROTP.filter(p=>ROT.r[p[1]]==='não'),Y=ROTP.filter(p=>ROT.r[p[1]]==='sim'),F=ROTP.filter(p=>!ROT.r[p[1]]);return`Roteiro Degola: ${feitos()} de ${ROTP.length}\n\nNÃO:\n${N.map(p=>'- '+p[1]+(ROT.n[p[1]]?': '+ROT.n[p[1]]:'')).join('\n')||'- nenhum'}\n\nSIM:\n${Y.map(p=>'- '+p[1]).join('\n')||'- nenhum'}\n\nFALTA:\n${F.map(p=>'- '+p[1]).join('\n')||'- nada'}`};
function clicaRot(v){if(v==='liga'){ROT.on=ROT.on?0:1;if(ROT.on)RTI=-1,RTM='';gRT();SOM.toque();return}const t=textoRT(),falhou=()=>{const c=$('pn').querySelector('.cp');if(!c)return;c.innerHTML='<p style="margin:0 0 8px">Segure no texto, selecione tudo e copie:</p><textarea id="rottx" readonly></textarea>';$('rottx').value=t;$('rottx').focus();$('rottx').select()};try{navigator.clipboard.writeText(t).then(()=>aviso('Resultado copiado. É só colar na conversa.',4),falhou)}catch(e){falhou()}return 1}
