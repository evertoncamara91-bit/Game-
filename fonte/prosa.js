// ===================== PROSA (31/12/2026, pedido do dono): piada, sátira e dica bem por alto, conforme a amizade com cada morador =====================
// S.pr[nome]={n: dias diferentes em que se conversou, d: último dia, i: dica da vez, j: piada da vez}. Cada jogador tem a sua amizade; a fala aparece só para quem ouve.
// O padre é o que mais sabe, mas só abre a boca com quem conhece. NUNCA falar de trancar embarcação nem de navio aberto (regra do dono).
const PROSA={
'Padre Sabiá':{p:['Ofereci perdão pela metade do preço. Ninguém quis: disseram que pecar está mais barato.','O telhado tem goteira. Digo que é água benta e o povo agradece.','Fiz voto de pobreza. A cidade gostou tanto que me ajuda a cumprir.','Rezei para emagrecer. Deus me mandou um almoço.'],
 d:['Ao meio-dia e meia eu almoço. Longe. E demoro. Deus fica sozinho com as contas dele.','O sino me chama uma hora antes. Quem escuta sino sabe onde eu não estou.','Tem ferro que só abre com jeito. Jeito não se vende nesta cidade. Nesta.','Quem dorme no ponto perde a madrugada. Os homens do banco, por exemplo, dormem.','Existe uma ilha que não está na boca de ninguém. Por isso mesmo eu a confesso todo mês.','Joia sem dono não acha comprador aqui. O mar é grande, meu filho.'],
 n:['Agora não, meu filho. Estou conversando com quem escuta.','Hum. Eu conheço você? Apareça mais.','Deus te ouve. Eu, depois do café.']},
'Irmã Marry':{p:['O padre jejua entre o almoço e a janta. Tem dia que quase não aguenta.','A sopa é a mesma há seis anos. A panela é que mudou de opinião.','Eu perdoo tudo. Mas eu lembro.'],
 d:['Quem chega sem moeda come. Quem chega com moeda também come, só que sorri menos.','Eu e o padre passeamos cedo e depois do culto. A igreja fica lá, coitada, com a porta que Deus deu.']},
'Rosa':{p:['Meu vizinho encontrou a honestidade. Devolveu no dia seguinte.','Aqui todo mundo cuida da vida dos outros. É por isso que a nossa anda assim.'],d:['Tem casa que passa o dia vazia. Eu não olho. Só reparo.','O armazém baixa o preço quando enjoa da mercadoria. Eu espero enjoar.']},
'Zeca':{p:['Trabalho duro. Mas só de ver.','Pedi aumento. O patrão aumentou o serviço.'],d:['De madrugada o farol olha para o mar. Ninguém olha para o banco.','Bandido também guarda dinheiro. Só não chama de banco.']},
'Dona Alzira':{p:['Meu marido nunca me respondeu. Agora tem desculpa.','Casei por amor. O dinheiro casou com outra.'],d:['Senha de gente velha é data. Data de gente nova é preguiça.','Nem tudo que se enterra atrás da igreja reza.']},
'Tonho':{p:['Larguei a mina. Lá embaixo o patrão enxergava menos, mas gritava igual.','Pesco para relaxar. O peixe é que fica nervoso.'],d:['Tem veio na mina que brilha diferente. Quem tem pressa não vê.','Depois que chove forte, o barro conta por onde o povo andou.']},
'Seu Jó':{p:['Já fui rico. Foi numa terça.','Durmo ao relento. A vista é ótima e o aluguel está em dia.'],d:['Eu fico no chão. Do chão se ouve muita moeda mudando de bolso.']},
'Dona Sebastiana':{p:['Na minha casa só faltava o teto. Hoje falta a casa.','Rico chora em prato fundo. A sopa dele nunca acaba.'],d:['Quem dá cinco moedas para a sopa dorme melhor. Eu vejo a cara no outro dia.']},
'Capitã Nara':{p:['Já naufraguei três vezes. Duas foram do navio.','Mapa bom é o que ninguém vende. O resto é papel de embrulhar peixe.'],d:['Barril que boia não tem dono. Navio que se rende também vai perdendo o dele.','Ao sul, passando o sul, tem luz que não é farol.']},
'Amaro':{p:['Faço espada para a paz. A paz paga à vista.','Ferro quente e sogra: espere esfriar.'],d:['Prego, corda, arame torto… cada um chama de um nome. Eu chamo de não me pergunte.']},
'Dona Iara':{p:['Peixe fresco! O de ontem também já foi.','O mar está para peixe. O peixe é que não está para nós.'],d:['Na ilha do coqueiro torto a areia é mais fofa de um lado. Deve ser caranguejo.']},
'Beto':{p:['Quando eu crescer quero ser honesto. Meu pai disse que tem menos concorrência.','Vi um pirata pagar imposto. Mentira.'],d:['Tem homem que atravessa a baía de noite e volta de bolso vazio e rindo.']},
'Seu Galdino':{p:['O jogo é limpo. Eu lavo toda noite.','Cavalo não mente. Quem aposta nele, sim.'],d:['Cavalo que dormiu na baia corre por dois. Eu nunca disse isso.']}};
const prS=n=>(S.pr||={})[n]||={n:0,d:0,i:0,j:0},amizP=n=>{const o=S.pr&&S.pr[n];return !o?0:o.n>=5?2:o.n>=2?1:0};
// uma conversa por dia conta para a amizade; culto rezado e moeda para a sopa contam na igreja
function gostaP(n,k=1){const o=prS(n);o.n=max(0,o.n+k)}
// escolhe a fala. Quase sempre a comum; às vezes piada; dica só de quem já é chegado. O padre, com quem é chegado, sempre fala por alto; com estranho, nem sempre responde
function prosa(n,comum){const P=PROSA[n],o=prS(n),a=amizP(n);if(o.d!==S.dia){o.d=S.dia;o.n++;o.v=0}o.v=(o.v||0)+1;if(!P)return comum();const pi=()=>P.p[o.j++%P.p.length],di=()=>P.d[o.i++%P.d.length],s=random();
 if(P.n){if(a===0)return s<.55?P.n[floor(random()*P.n.length)]:comum();if(a===1)return o.v>2?P.n[2]:s<.45?pi():s<.7?di():comum();return o.v>3?P.n[2]:s<.72?di():pi()}
 return a===0?s<.18?pi():comum():a===1?s<.4?pi():s<.5?di():comum():s<.38?pi():s<.72?di():comum()}
const falaP=(o,n,t)=>{o.pausa=3.5;aviso(n+': '+prosa(n,()=>o.l[o.i++%o.l.length]),t)};
// de vez em quando alguém solta uma sozinho, para quem passa perto
let prvT=70;function soltaPr(dt){if(!rodando||painel||DEN||SL||S.bordo||S.mont||CRI||(prvT-=dt)>0)return;if(MI.on||emCulto(S.h)||S.proc||BN.some(n=>!n.morto&&n.luta>0)||avT>0){prvT=5;return}const P=S.eu,L=[];for(const o of [...FIEL,PADRE,FREI,...POBR,...GP2.filter(o=>o.l&&!o.fi)]){const n=o.nome||o.n;if(PROSA[n]&&o.g.visible&&!o.foge&&hypot(o.x-P.x,o.z-P.z)<6)L.push([o,n])}if(!L.length){prvT=2;return}prvT=110+random()*130;const [o,n]=L[floor(random()*L.length)],p=PROSA[n],q=prS(n);o.pausa=2.5;o.fala=4;aviso(n+': '+(amizP(n)&&random()<.35?p.d[q.i++%p.d.length]:p.p[q.j++%p.p.length]),5)}
// ---------- o passeio do padre com a freira: fora do culto e quando ela não serve sopa. O lugar sai da hora do jogo: é o mesmo para todo mundo da sala
const PASP=[[-24.6,196.5],[-19,196.6],[-12.4,199.2],[-6,199.4],[1,201.5],[5.6,197],[1,195.5],[-6,198.6],[-12,196],[-19,195.4]],juntoP=h=>h>=6.3&&h<8||h>=20&&h<22,passoP=h=>floor(h*3)%PASP.length;
function passeiaP(o,dt){if(o.obj!=='par')return;if(o.padre){const k=passoP(S.h);if(o.pp!==k){o.pp=k;if(!naIg(o.x,o.z,.4))o.R=[PASP[k]];else o.R[o.R.length-1]=PASP[k]}return}
 // ela vai do lado dele
 if(naIg(o.x,o.z,.6)||naIg(PADRE.x,PADRE.z,.6))return;const x=PADRE.x+cos(PADRE.r)*.85,z=PADRE.z-sin(PADRE.r)*.85;o.R=hypot(x-o.x,z-o.z)>.3?[[x,z]]:[];if(!o.R.length)o.r=PADRE.r}
