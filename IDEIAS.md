# Ideias guardadas (não estão no jogo)

Só ficam aqui. Não programar, não mostrar no jogo e não pôr no desenho até o dono pedir.

## Canhão na proa, pago com dinheiro real (27/12/2026)
- Opção de instalar um canhão na proa.
- Só nas classes grandes.
- Quem quiser paga com dinheiro de verdade. É uma forma de monetizar.

Antes de fazer:
- Até aqui o jogo era só pessoal ("não quero comercializar"). Cobrar muda isso.
- Conferir a licença dos modelos de bichos que vieram de pacote pronto.
- Pensar no equilíbrio: canhão pago dá vantagem em luta entre jogadores.

## Floresta densa e a armadilha dos enforcados (30/12/2026)
- Uma floresta bem fechada, com trilhas por dentro.
- No meio da trilha há postes iguais ao do lampião do porto, usados como forca, com pessoas enforcadas.
- Embaixo delas há coisas para pegar (velas e outras). Aparece a lupa de procurar.
- É isca: quem mexe cai em uma armadilha dos índios que vivem ali. Eles são personagens do jogo.
- Ainda sem definir: que armadilha é, o que acontece com quem cai, como escapar.

## Classes de jogador (30/12/2026)
- Cada jogador escolhe uma classe: pirata, índio, cidadão comum ou polícia.
- Ainda sem definir: o que cada uma pode fazer, onde começa e se dá para trocar.

## Arena 4x4 do submundo (30/12/2026)
- Evento entre jogadores que aparece de repente no jogo: quatro contra quatro.
- Clima da referência que o dono deu: a fase Pool Day do Counter-Strike antigo, com o visual do mundo ilegal (ilha do submundo). Desenho próprio, não cópia (regra do dono para referências).
- Antes da luta, sala de aquecimento, no espírito do Gulag do Call of Duty (ele falou "Gavilax"; confirmar): sala quadrada, todos juntos, ninguém tira vida de ninguém. Serve para esperar quem falta, aprender os botões e escolher as armas.
- Tela: guia do personagem à esquerda; à direita só tiro, rolar e esquivar.
- Embaixo, no meio (lugar das avarias do navio), três botões fixos:
  1. arma de fogo: 12 ou pistola, com um botão redondo de duas setas que troca uma pela outra;
  2. faca ou espada, conforme a escolha na sala de aquecimento;
  3. molotov (ainda não existe no jogo, precisa ser criado).
- A equipe que vence leva um baú com coisas difíceis de fazer ou de achar.
- Decidido pelo dono em 31/12/2026: só existe dentro do submundo. Acontece quando um grupo marca com outro, ou em desafio individual. Cada um paga a sua entrada, de valor alto. Todo o dinheiro e loot que a pessoa tem na mão vai para o prêmio do grupo campeão. No fim, os vencedores saem para a sala de aquecimento e abrem um baú para cada jogador que morreu.
- Regras do dono (31/12/2026): a arena NÃO dá arma, cada um leva o que tem. Morreu, morreu: renasce na ilha sem nada do que levou, mesmo do lado campeão, e não recebe parte dos tickets. Cada morto vira um baú.
- Ir até o submundo não pode ser fácil para o jogador. Hoje dá para ir a qualquer hora só porque o dono está testando. Ele quer para si um modo de administrador: voar, colocar e tirar coisas do mapa.
- Viagem, SUGESTÃO esperando o sim: passaporte individual comprado com o campana, ou o grupo todo no navio de alguém.
- Prêmio (dono, 31/12/2026): um baú para cada inimigo, com o que ele tinha na mão e na mochila, mais uma caixa com o prêmio total. Cada campeão pega o que conseguir, na correria. Campeões saem, e quem morreu não volta. SUGESTÃO já no esboço: o que o companheiro morto carregava vai para a caixa do prêmio.
- Lugar (dono): homenagem à Pool Day do CS 1.6, com trampolim, SEM meia parede (só parede inteira), e com física de piscina. Planta e desenho nossos.
- Esboço jogável fora do jogo: artifact "Degola: arena do submundo", cópia em `fonte/prototipos/arena/` (os outros arquivos são os do campo de tiro e da galeria de roupas; `mov.json` = idle-a, walk, run, roll, death-a, cheer-two-arms, swim-fwd, swim-idle, climbup-1m-rm, jump-2). Piscina coberta de azulejo, rasa de um lado e funda do outro, claraboia, proa de navio furando a parede. Física: boiar, nadar com embalo, mergulhar com fôlego, sair pela borda, trampolim com mola, bala para depois de 1,25 m de água, nadando não atira. Parede entre a câmera e o jogador vira risco de lápis. A água que subia saiu. Falta: jogadores de verdade.
- 31/12/2026, no esboço: tela sempre deitada (em pé ela vira sozinha) com os botões do jogo; três lugares (1 revólver ou 12 com as duas setas, 2 faca ou espada, 3 molotov); lâminas com os golpes de `empunho.js`. Molotov: segurar mostra o arco, soltar joga, 2,2 m de fogo por 7 s, queima inimigo e quem jogou, não o companheiro, e a água apaga.
- Modo Deus (`editor.js`): o mapa é uma PLANTA (lista de peças, `TIPOS` em `mapa.js`) e tudo nasce dela. De cima ou voando: pôr, mover, esticar, girar, copiar, apagar, desfazer; porta, passagem e janela dentro da parede; piscina com lugar, tamanho e fundura de cada lado; tamanho do salão; largada de cada time. Câmera de cima ou girando 360 em volta (a parede de fora que taparia a vista some). Cor do azulejo por parede, na piscina e nas paredes de fora (`c` = índice em `CORES`). Altura das paredes de fora `PLANTA.h`, de 5 a 15 m; profundidade da piscina de 0,5 a 6 m. Dois dedos movem, aproximam e torcem (o chão fica preso nos dedos). As pedras fixas em volta saíram; pedra, coqueiro, bote, tralha e barril podem ficar do lado de fora, até 12 m. Parede de fora com dente para dentro (`dente`) e para fora (`anexo`): `contorno()` calcula os pedaços de parede (`SEG`), o piso e o vazio (`VAO`, entra em `SOL` com `vz`). Cada parede de fora se escolhe sozinha: cor, altura e empurrar só aquele lado (`ajusta`, `empurra`; guardado em `w` do salão ou do dente; `ox`/`oz` = salão fora do meio). No PC: arrastar gira, botão direito move, rodinha aproxima, R gira, C copia, Delete apaga, Ctrl+Z desfaz, V troca a vista, Esc solta. Molotov é peça do mapa: quem passa por cima pega e soma no estoque do lugar 3 (não volta na luta; andando à vontade volta em 6 s); no jogo de verdade, quem manda na garrafa é o chefe da sala. Azulejo por face de parede (`fa`/`fb` na de dentro, `w` na de fora): cor `c`, desenho `d`, até que altura `at`, onde começa `de` e termina `ate`. Piso pintado é peça (`piso`). Desenhos em `LAD` (`mapa.js`), feitos aqui: liso, losango, estrela, flor, roda, trevo, xadrez, onda, calçada. Mapa 2 = `planta_duas_alas` (31/12): planta nossa, piscina no meio e uma ala por time; a planta da Pool Day não foi copiada. Régua (`guias`, `alvos`, `ima` em `editor.js`; botão Régua ou tecla G): distâncias, linhas de alinhamento, meio do salão e par do outro lado, com ímã ao arrastar. **O mapa da arena é o do dono:** Mapa 1 (`planta_dono_31-12.json`, não mexer nas medidas); decorado a pedido dele no Mapa 3 (`mapa3.json`, feito por `decora.py`: só acrescenta enfeites e cor de azulejo). Enfeites novos em `TIPOS` com `dec`: leme, boia, remos, rede, procurado, toalhas, painel, lustre, vaso, corda, espreguiçadeira. **Pronta para entrar no jogo (31/12, aprovada pelo dono):** mapa final = `planta_final.json` (Mapa 3 com os ajustes dele, versão 89). Revisão feita: bala sai do corpo para a mira (`bala`), para na primeira parede, peça ou pessoa, inclusive amigo, sem dano amigo; marcas de tiro (`marca`, 72); corpo do tiro pelas juntas (`CORPO`); arma baixa com parede na cara; corpos se empurram (`separa`); cabeça bate na viga; fogo não atravessa parede. Provas: `provas.py` (18) e `macaco.json`. Janela de fora é peça (`janelao`): gruda na parede mais perto, não monta uma na outra, encolhe ou some se não couber, e o que foi pedido fica guardado; mapa antigo ganha as janelas de antes (`PLANTA.j`). Giro só de quarto em quarto; quantas piscinas quiser (`PIS`, `piEm`; nova nasce 4 x 3 no lugar livre mais perto) e um trampolim por mapa. Três mapas, salvos no aparelho e no banco do artifact: ler com `db_get` em `mapas/m1`, `m2`, `m3` (campo `v` = PLANTA em texto).
- O dono pediu para clonar a Pool Day do CS 1.6: não foi feito, é obra de outros. O mapa sai do desenho dele no modo Deus.

## Roupa comprada com dinheiro de verdade (30/12/2026)
Ideia do dono: algumas roupas bonitas da galeria ficariam à venda por dinheiro real. Hoje a regra ainda é "pessoal, não será vendido", então nada foi feito. Antes de começar: decidir se o jogo vira produto, ter conta de jogador (a compra não pode sumir com o navegador), e vender só aparência, nunca vantagem.

## Caderno de amigos (31/12/2026)
NO JOGO desde 31/12/2026 (`fonte/amigos.js`, ver `notas/online.md`). O teste isolado continua em `fonte/prototipos/amigos/`. Abaixo, o combinado.

O que ele pediu:
- Botão pequeno na tela do jogo com a sombra de uma cabeça. Abre um caderno igual ao de criar o personagem, menor.
- Aba Amigos: só quem aceitou. Ordem: grupo (party), online com bolinha verde, offline. "Jogar junto" leva para a sala em que o amigo está.
- Aba Recentes: todos com quem se conversou no jogo. Quem não é amigo tem o ícone de cabeça com um mais, que manda o pedido.
- Aba Mensagens: pedidos recebidos e conversa com os amigos, mesmo offline.

Como organizar os três lugares (proposta minha, falta ele aprovar): é um caderno só, com a mesma lista; o que muda é o botão do amigo.
| Onde estou | Amigo | Botão |
|---|---|---|
| Menu inicial | online | Jogar junto: entra no jogo direto na sala dele (sem personagem, cria antes) |
| No jogo | na mesma sala | Ir até lá |
| No jogo | em outra sala | Jogar junto: pergunta antes, porque se sai desta sala; chega no cais de lá |
| Qualquer lugar | sala cheia | Sala cheia, sem ação |
| Qualquer lugar | offline | Mensagem, guardada até ele entrar |
- Tocar no nome abre: Mensagem, Chamar para cá, Pôr no grupo, Desfazer amizade.
- O jogo não para com o caderno aberto; por isso ele cobre só a direita, e o guia do personagem continua livre.
- Aviso durante o jogo (ajuste do dono, 31/12): tira pequena bem no alto, entre as necessidades e a cabecinha. Recado fica 5 segundos e tocar abre a conversa. Pedido fica 12 segundos com check e X; se passar, espera em Mensagens.
- Pedido de amizade e de voz são UMA coisa só (dono, 31/12): deu check, vira amigo, a voz libera e a pessoa entra em Recentes se ainda não estava. No X, nada muda.
- Mandar mensagem só para amigo. Pedido recusado não avisa quem pediu.

O que ainda falta para ser firme: servidor nosso e uma identidade por jogador que não suma com o navegador (conta com login). Sem isso não há mensagem para quem está offline, nem saber quem está online, nem lista que siga a pessoa em outro aparelho. Os correios públicos de hoje (`JJB`) não guardam nada com segurança.

Feito assim até ele decidir: quando alguém do grupo muda de sala, os outros recebem o convite e cada um escolhe; sala cheia com 8; lutando, no navio, dentro de casa ou correndo não se troca de sala. Ainda sem definir: quantos cabem no grupo; bloquear e denunciar.

## Mochila com tamanho e desgaste (ideia do dono, 31/12/2026, para mais à frente)
- Loja de roupas e acessórios vende mochilas de tamanhos e capacidades diferentes. Hoje o alforje cabe tudo, e isso acaba.
- Vida útil do material: tiro e golpe recebidos gastam. Gasta, perde um pouco de capacidade e fica mais escura, com cara de surrada.
- Sugestões do Claude, sem resposta ainda: três estados (nova, surrada, rasgada) em vez de porcentagem; o que não cabe mais não cai, só impede de pegar; consertar com tecido ou couro; os outros jogadores veem a mochila e o estado dela; jogo salvo antigo ganha a maior para ninguém perder nada.
- 31/12/2026: modeladas no ramo `mochilas` (peças `mochImp`, `alforje`, `mochila` em `pecas.js`, compartimento `ri`; arma longa em pé do lado por `emPeR`; ainda fora do jogo, à espera do sim dele sobre a imagem). Espaços propostos, menores porque ele achou 40/80/120 demais: bolso 8, improvisada 15 (fibra e graveto), embornal 25, alforje 40, couro 60. Madeira, tábua e pedra ocupam 2, ferramenta 3, bala quase nada.
- Menus novos (protótipo aprovado por ele em 31/12/2026: "Boa é isso") entram no jogo junto com o espaço da mochila, começando por Mochila e Fazer.

## Cemitério vivo e roubo de túmulo (31/12/2026)
- O cemitério atrás da igreja começa vazio. Túmulos e lápides aparecem conforme as pessoas morrem, iguais para todos.
- Alguns túmulos têm coisa valiosa. Roubar tem consequência.
- O que sai dali só se vende no submundo ou com o campana.
- PROPOSTA, esperando o sim: nome e dia na lápide; cavar com pá, de noite, demora; quem vê denuncia (multa e comércio fechado, como já é na igreja); o dono do túmulo é avisado, e só sabe quem foi se alguém viu; no máximo uns 24 túmulos, os antigos dão lugar.

## Bar e o campana (31/12/2026)
- O bar ainda vai ser modelado. Atrás dele, na sombra, fica o campana, que nunca aparece na luz para não ser pego.
- Compra o que foi roubado dos túmulos e vende passagem para o submundo.

## Modo Deus no jogo inteiro (ideia do dono, 31/12/2026, mais para a frente)
- Só no perfil dele, admin geral: criar e editar terreno, pôr, mover e tirar coisas em qualquer lugar do mapa, sem depender do Claude para cada mudança.
- Base pronta no esboço da arena: `fonte/prototipos/arena/editor.js` (câmera, puxadores, medidas, desfazer, salvar) e a ideia de tudo nascer de uma PLANTA.
- Para resolver antes: como o jogo sabe que é ele (hoje não há conta com login); onde a mudança fica guardada para todos os jogadores verem igual; o que acontece com quem está no lugar na hora; no jogo, chão novo passa por `alt`, `FIX`, `RET` e `SOLK`.

## Ser pirata e a vida no mar (31/12/2026)
- Plano, pesquisa e números de dano e água para o dono aprovar: https://claude.ai/artifact/2wduSxNYtxRCJNsFPRaUQM . Ler antes de mexer em pirata, dano ou água.
- Já no jogo: Corvo, Carrasco, virar pirata, bandeira, voto, prancha e perdão. O que falta está em `notas/lugares.md` (Pirata) e `notas/mar.md`.
- Sem pacto de sangue.

## Construir em peças e RAID (01/01/2027, em conversa com o dono, nada feito no jogo)
Decidido pelo dono: construir no estilo DayZ (fantasma da peça, pôr o material, martelar no final). RAID só com o dono da casa online E em horário marcado, as duas coisas juntas. Por enquanto só nos fins de semana (sábado e domingo); hora sugerida por mim: 20h às 22h de Brasília, falta ele confirmar.
Sugerido por mim, falta ele confirmar:
- 6 peças: chão, parede, parede com porta, janela, escada, telhado. Três níveis na mesma peça: madeira, reforçada, pedra.
- Cidade e lojas não se constrói nem se destrói. Ruínas e casas abandonadas a pessoa ocupa e aumenta. Terreno livre, do zero.
- Bandeira marca o dono: só ele e o bando constroem em volta. Uma por jogador, até 60 peças, cai depois de 14 dias sem visita.
- Peça boa (fechadura, dobradiça, vidro, prego) só no loot: cidades, naufrágios e ilha. Comprar o terreno no banco dá proteção.
- Dinamite rara: madeira cai com 1, reforçada com 2, pedra com 4. O ladrão leva parte do baú, nunca tudo. Barulho avisa quem está perto.
- Quem sai do jogo com a RAID começada continua em RAID até o fim do tempo. Quem foge do horário por 2 fins de semana seguidos perde a proteção da bandeira. Casa que sofreu RAID descansa até o fim de semana seguinte.
- Ordem: peças e bandeira, ruínas, login do Google valendo, RAID por último (o servidor manda em tudo).

## Decorar e arrumar o próprio navio (ideia do dono, 01/01/2027, nada feito no jogo)
- "Modo Deus" do navio: mover, pôr e tirar coisas a bordo, com a estrutura principal travada (casco, mastros, leme, escadas, escotilha).
- Sugerido por mim, falta ele confirmar: só no cais ou fundeado, nunca em luta; peças encaixam nas marcas do convés; só o dono do navio (e quem ele deixar) mexe; todos a bordo veem na hora; limite de peças e de peso por tamanho de navio; corredor livre até leme, canhões e escotilha; enfeite não dá vantagem, e o que dá (canhão, baú, chapa) conta no peso e na velocidade. Usa a base de `editor.js` e o fantasma da peça da construção em terra.

## Proa de ataque (dono, 01/01/2027: "em todos os navios piratas menos nos menores")
- No Corvo e no Carrasco é PEÇA COMPRADA (dono, 01/01/2027). Nos navios de Teach, Roberts e Morgan vem de fábrica. Modelo: `esporao` em `fonte/arte/lendas_navios.py` e `pontaR` em `rico.py` (uma ponta por navio). Falta pôr no jogo, com preço.
- **No Corvo e no Carrasco TUDO isso é comprado, peça por peça (dono, 01/01/2027):** proa de ataque, gávea, portas, janelas, timão e âncora novos (`rico.py`). O navio começa simples e vai ficando rico. Cada peça comprada tem que aparecer igual para todos na sala.
- **Programar só na segunda, 04/01/2027** (pedido dele). Antes: definir preços, versão leve das peças, e prender as âncoras e as tampas dos canhões que hoje ficam descoladas do casco no jogo (isso é conserto, não se compra).
- No jogo: bater de proa fura o casco do outro conforme a velocidade, e quem bate também sofre um pouco. Dano igual para todos na sala.

## Marinha (conversa de 01/01/2027, falta o dono confirmar)
- Sugerido: uma força só, a Marinha, no mar e em terra, no lugar de polícia; a classe "polícia" viraria Marinha. Não entra em Nassau nem no submundo.
- **Classes (conversa de 01/01/2027).** A bordo: marujo, soldado, oficial. Em terra: vigia, soldado, Capitão do Porto. Sem xerife.
- **Pedido do dono:** em terra patrulham em grupo, sortidos e também sozinhos, com arma diferente para cada classe.
- Sugestão de armas, falta o sim dele (só as armas que já existem no jogo): vigia = porrete e apito, às vezes pistola; soldado = mosquete e cutelo, ou bacamarte e cutelo; Capitão do Porto = espada fina e duas pistolas; marujo = machadinha ou cutelo; oficial = espada fina e pistola.
- Sugestão de patrulhas: sozinho (vigia ou soldado), dupla, ronda mista de 3 a 4, caçada de 5 a 6 com o Capitão. Sorteio, rota, arma e prisão iguais para todos na sala: manda o chefe da sala, e quem entra no meio recebe a patrulha como está. Interior quase vazio; nada em Nassau nem no submundo.
- **Pedido do dono (01/01/2027): não modelar mais ninguém da Marinha por enquanto.** Quem mata um deles saqueia o inventário, igual entre jogadores (saquear corpo ainda não existe no jogo, só navio).
- **Jogar de Marinha: pedido dele para mais para a frente.** Casa com a classe "polícia" já anotada acima.
- **Decidido pelo dono (01/01/2027): quem morre PERDE TUDO que estava carregando. Farda da Marinha NÃO se pega e não serve de disfarce** (não aparece no saque).
- Sugestão sobre o saque, falta o sim dele: leva o que estava com a pessoa (arma com o desgaste, munição, moedas, chaves), nunca o que está em casa, no baú ou no armeiro; corpo fica uns 5 minutos; um saqueia por vez e todos veem o que sobrou (manda o chefe da sala); item vale uma vez só, para não duplicar; saquear a Marinha aumenta a procura.

## Morrer, roupa que gasta e pé descalço (dono, 01/01/2027; programar depois)
- **Decidido por ele:** morreu, perde tudo, inclusive a roupa. Volta com 1 comida, 1 água e roupa simples: bermuda, camisa branca e chinelo.
- **Decidido:** toda roupa desgasta com o uso. Se o chinelo zera, some do pé; descalço, o pé fura e a vida desce.
- **Decidido:** aparece um espinho no lugar da tela onde hoje aparece o micróbio (`#mal`, `saude.js`), só quando está ferido. Bandagem, ou rasgar uma peça de roupa para virar bandagem, segura o sangramento até calçar de novo.
- No modelo já existem `ceroula` (bermuda), `camisa` e `alpercata`/`chinela`. Hoje quem morre de fome volta na praia com $30 e vida 60 (`morreSA`): trocar pela regra nova.
- Sugestão, falta o sim: fura só em pedra, mato, mina e estrada, não na areia, na grama, na água, na madeira do navio nem dentro de casa; sangrar só tira vida andando, devagar; bandagem dura um tempo; bandagem suja ou água do mangue pode virar doença; roupa: aviso em 25%, remenda no alfaiate ou com tecido, e a última peça de baixo nunca some. Estado da roupa e do pé é de cada um, mas descalço, bandagem no pé e roupa gasta aparecem para todos na sala.

## PARA SEGUNDA, 04/01/2027: pesca, chuva, cidade viva e trabalho (dono, 01/01/2027, nada feito no jogo)
O dono pediu para guardar e mexer na segunda. Regra que vale para tudo aqui: online, quem está junto vê a mesma coisa.

**Pesca**
1. Animação melhor: joga a isca, ela fica boiando; depois clica para puxar e enrolar a linha.
2. Vara um pouco maior.
3. Peixes nadando de verdade na água.
4. Vários tipos de peixe. Cada um com o seu preço no mercado e o seu lugar no mapa.
5. Erro: a vara passa por dentro do cais.
6. Recolher a vara quando a pessoa não está mais na beira da água, apertando o mesmo botão de jogar a isca.

**Luz e chuva**
7. De noite, tirar a luz que sai do personagem. Só tem luz com lampião.
8. Na chuva, tentar o reflexo dos objetos na poça, bem claro (leve).

**Cidade viva**
9. Roda de samba: o violão está ao contrário.
10. Fim da roda: os músicos não somem; recolhem os instrumentos e saem andando.
11. Madrugada vazia demais, e às 6h aparece gente do nada. Têm que chegar andando, circular, comprar e viver normal.
12. Morador para e fica querendo conversar toda hora: chato. Tem que ser natural.
13. No culto a cidade esvazia porque todo mundo vai. Só uma parte deve ir.
14. O dia passa rápido demais (hoje a hora do jogo dura 25 s, o dia inteiro 10 min). Falta o dono dizer quanto quer. Mexe em plantação, loja, fome e no limite do fiscal (`servidor/fiscal.mjs`).

**Trabalho**
15. Só trabalhar onde foi contratado.
16. Trabalhar não pode ser a barra enchendo na tela da mochila: mostrar o personagem fazendo a atividade. Por agora continua sendo clicar e trabalhar; ficar interativo vem depois, com as lojas modeladas.
17. Verificar: o trabalho mexe no preço dos produtos, e dá para sabotar, produzindo muito rápido para baixar o preço e comprar barato.
18. Cada coisa feita tem o seu tempo e a sua dificuldade.

Segunda leva, mesma noite (01/01/2027, 23h):

**Corpo e saúde**
19. Pular de lugar muito alto quebra a perna: anda mancando até fazer uma tala improvisada com gravetos e bandagem.
20. Sem fôlego na água: boia de braços abertos para descansar. Ainda pode nadar, só que mais devagar.
21. Recuperar da fadiga só parado, sentado em algum lugar ou deitado.
22. Erro: o personagem atravessa a churrasqueira (fogo com lenha e panela). Tem que ser sólida. Encostar no fogo continua machucando.
23. Cerca baixa, do tamanho da do cemitério, dá para pular.

**Mãos e armas**
24. Poder tirar o que está na mão, por exemplo o lampião.
25. Largar no chão também as armas que estão na mochila.
26. Recarregar está demorando muito: encurtar. Continua tendo tempo.

**Um toque só**
27. Conversar, pegar e abrir coisas: um clique basta, sem segurar até encher.
28. Cortar árvore, pedra e madeira: um clique, e espera a animação e o tempo da tarefa.

**Carregar caixa e carga**
29. Com caixa pesada na mão só caminha: não corre, não pula e não mira arma. Para mirar, tem que soltar a caixa.
30. Erro: o boneco desliza quando tenta correr com a caixa, e andando dá um tranco. Tem que andar devagar e normal.
31. Carga pesa e gasta o fôlego mais rápido. Para recuperar, vale o item 21.
32. Dá para soltar a caixa no chão e pegar de novo. Sem entregar, não libera outro serviço de entrega.

**Cavalos selvagens**
33. Aparecem ao acaso pelo mapa, em bandos pequenos, de raças variadas. Nunca nas cidades nem perto delas.
34. Dá para pegar um, com desafio de domar: acertar a hora de acalmar enquanto ele pula e dá coice para todo lado.

**Poças (junto do item 8)**
35. A poça cresce com o tempo de chuva. Quando a chuva passa, a mancha diminui aos poucos até sumir.
