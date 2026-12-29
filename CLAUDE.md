# Maré Brava: leia antes de mexer

Jogo pirata 3D de mundo aberto no navegador. O dono joga pelo iPhone (deitado) e tem PC. É pessoal, não será vendido.

## Como falar com o dono
- Português do Brasil, resposta curta, sem termo técnico, no máximo uma pergunta no fim.
- Dizer "criei/atualizei o artifact", nunca "publiquei". Não repetir link já dado.
- Só dizer que funciona depois de testar. O que só o iPhone mostra (fluidez, sensação), avisar que falta testar.

## Decisões do dono
- 3D low poly bonito, câmera atrás do personagem. Pixel art foi testada e recusada.
- Visual do jogo (28/12/2026): desenho de giz de cera em papel, no mundo, nos menus e na abertura. É o padrão. O visual antigo só existe no botão "Imagem".
- Tela com poucos botões grandes, pouco texto, peças de papel e giz (madeira e couro saíram).
- O controle da esquerda é o "guia do personagem": no centro para, mais longe anda mais rápido, com o círculo de limite.
- Mundo aberto (29/12/2026): SEM quadro de tarefa em cima, sem seta e sem marca de destino no mundo. Não trazer de volta. A hora do jogo aparece escrita ao lado do dinheiro (`#hora`). A lista `META` só corre calada.
- Roda no navegador, sem instalar. Unity fica para decidir na etapa online.
- O jogo precisa continuar leve no celular e sem funções confusas.
- Mapa futuro: uma ilha grande, da praia e porto até mangue, mata, campo (rancho), serra com vila e montanha com neve, mais ilhas pequenas.
- Imagens de referência de outros artistas servem de clima. Navio e armas têm desenho próprio, não cópia.
- Barrel Horse Game (haras): o dono decidiu esquecer em 26/12/2026. Não propor, não trazer nada dele. Os arquivos antigos ficam onde estão.
- Lida (fazenda): é a origem deste jogo e já está todo aqui dentro. O artifact antigo do Lida não se mexe.
- A pista dos três tambores veio com o Lida e FICA, como diversão no rancho (decidido em 26/12/2026).
- Ainda sem resposta: se o mar é o principal e o campo vira trabalho em terra.

## Onde está o quê
- Este repositório: `evertoncamara91-bit/Game-`, ramo `main`. É a fonte oficial: ao terminar uma mudança testada, enviar para cá e atualizar o artifact.
- Artifact do jogo: slug `eab356e4-ef73-4933-bbfb-947c500e0d6b` (arquivos `index.html`, `modelos.json`, `movimentos.json`, `arte.json` e `mapa.webp`).
- Lista do que fazer: https://claude.ai/artifact/PzYVc9Xpy8hMCPLXFjJPDg (única lista; marcar lá o que terminar e passar para "Já pronto").

- Ideias só guardadas, fora do jogo: `IDEIAS.md`.

## Como o jogo é montado
`index.html` é GERADO. Não editar à mão.
1. `fonte/base.html`: o Lida v14, intocado.
2. `fonte/gera.py`: trocas exatas sobre a base (`rep(antigo, novo, vezes)` para com erro se a contagem não bater) e junta os arquivos .js abaixo.
3. `fonte/porto.js`: cidade, cais, mar, navio, canhões, golpes de arma branca.
4. `fonte/arsenal.js`: roleta, limite de armas, desgaste, idade da munição, ajuda da mira, balcão do armeiro.
5. `fonte/mar.js`: velas, vento, maré, ondas, correnteza, riscos na água e no ar, setas do vento no guia.
6. `fonte/frota.js`: embarcações do jogador (`S.fr`), porão, avaria, água, reparo, balas, estaleiro, licenças.
7. `fonte/inimigo.js`: navio inimigo, dano por bala, rendição dos dois lados.
   Ruído procedural (fim do `gera.py`, 27/12/2026): `relevo`/`crista`/`torce` (serra e campo), `LIVRE` zera o relevo em lotes, estradas, riachos e lugares fixos (lugar fixo novo entra em `FIX`; lote novo entra em `RET`), `BORDA` (ilha), grão do chão em `MATC`, ondas em `_o` (a mesma fórmula vai para o navio e para o desenho: mudar só ali), vento em rajadas e ondas quebrando em `ambiente`, tiro variado em `estouro`.
   Imagem (27/12/2026), a pedido do dono: `fonte/superficie.js` (entra logo depois de `MAT`/`MAT2`: mapa de normais e rugosidade em `rica(material,{e,a,b,l})`, água em `ricaAgua`, névoa que espalha a luz do sol, sombra suave) e `fonte/imagem.js` (entra antes do `laco`: céu HDR gerado, reflexo planar, oclusão, raios de sol, desfoque de movimento, cor, facho do farol, poeira, gotas da proa). Quem desenha o quadro é `pinta(dt)`. Níveis em `GF.n`: 0 leve (desenho direto, sem acabamento), 1 bonito (começo no celular), 2 máximo (começo no PC). No automático `caiG` desce de nível abaixo de 33 quadros por segundo, antes dos cortes antigos do `qN`. Botão "Imagem" na tela de abertura. Material novo que precise do acabamento: passar por `rica`. O céu HDR é gerado pelo jogo, não é foto.
   Física (28/12/2026): `fonte/cascos.js` é GERADO por `fonte/arte/frota.py` (medidas dos cascos, usadas pelo desenho e pela física). `fonte/fisica.js`: sólidos feitos do próprio desenho (`fixaSolidos` no fim da carga; modelo novo que deva barrar o personagem entra em `SOLK`), `ROP` = pedras para o casco, `flutua` = seis boias (sobe e desce, arfagem, balanço), peso e alagamento em `afunda_`, água dentro dos barcos abertos (`porao`, `nivelP`, tampa invisível), furos/remendos (`A.fu`), rasgos da vela (`A.fv`, material `panoM`), mastro que lasca e tomba (`mastros`), redemoinho do remo (`poca`). Remada em `frota.js` (`remada`, `rema`), resistência da água em `navega`.
8. `fonte/arte/porto.py`: modelos do porto, do navio e das armas (Blender via `bpy`). Lê `fonte/arte_base.json` e grava `arte.json`.

9. `fonte/arte/frota.py`: mastros separados, caravela, nau, exploração, combate e as velas deles. Troca só essas peças no `arte.json`. Rodar com `--semcavalo`. Se rodar `porto.py`, rodar este depois.

10. Peso (28/12/2026): o jogo baixa `modelos.json`, GERADO por `node fonte/arte/dieta.mjs` a partir de `arte.json` + `fonte/arte/externos/*.json` (precisa de `cd testes && npm install`). Cada modelo leva até duas versões simples para longe. `arte.json` é a fonte e a reserva para navegador sem descompressão.
    `fonte/leve.js`: `vista(dt)` (chamada em `pinta`) decide o que se desenha: cone da câmera (`fora`), escondido atrás de morro ou casa (`oculto`, horizonte de 256 fatias; caixas das casas em `TAPA`, medidas pela dieta), distância (`DVI`) e versão simples (`nivelL`). Coisas repetidas têm a lista completa em `m.mm`: mudar sempre por `poeI`, nunca direto. Escondido = camada 5 (`layers.mask` 32), não usar `visible`. `VIlv.off=true` desliga o corte (só para teste).
11. Modelo de fora (Tripo3D etc.): `python3 fonte/arte/tripo.py modelo.glb nome --altura 1.2 --tri 2500` grava `externos/x_nome.json` (`--passa` = atravessável, `xp_nome`). Lugar no mapa em `fonte/objetos.json`: `[{"k":"x_nome","x":2,"z":224,"r":30,"s":1,"y":0}]`. Depois dieta e gera. Só objetos parados. Guia para o dono: `MODELOS.md`.
12. `fonte/nado.js` (28/12/2026): personagem, bandido e cavalo nadam (fundo maior que `PEITO`=1,1); `supA(x,z)` = altura da água ali; `nadando` = estado, classe `nada` no body. Dentro d'água só há `Subir a bordo`, `Subir no cais` e `Pegar o chapéu`. Pular do barco: `pula`. Regra do dono: bicho que não nada NÃO entra na água (`seco`; gado passa em água rasa, cavalo e capivara nadam). O cachorro saiu do jogo a pedido do dono: não trazer de volta. O chapéu cai ao entrar na água, boia e dá para pegar (`S.chp`); trocar de roupa devolve. Chapéu de bandido (na água ou derrubado) dá para usar: `usaCh`.
13. `fonte/pesca.js` (28/12/2026): só pesca com a vara na mão (`S.varas`, `vrM`). Loja: $22, 60 pescas; feita: 18 pescas, pega menos. Mercado de pesca na barraca da praia (Dona Iara) e perto da ponte do rio (Seu Nico, `BPT`). Feita no alforje: linha = 2 fibras + 1 tecido; vara = 2 galhos + 1 linha. Galho e fibra vêm de cortar árvore; tecido, de rasgar a roupa (um por dia), revirar achados, bandidos ou compra.
14. Brilho (28/12/2026): o dono reclamou de brilhos na tela. Nada de poeira brilhante, auréola grande em lampião, espuma acesa à noite ou reflexo que acende triângulo inteiro. Tetos: `CALMA` (água) e o teto suave no fim de `rica`. Rio e mar ficam lisos em z=200 (emenda). Pixel quebrado é barrado em `torta`, `pCL` e `pFI`.
15. Giz de cera (28/12/2026): `fonte/giz.js`, opção "giz de cera" no botão Imagem (`GF.modo==='giz'`, `ligaGiz`). O mundo começa em papel branco com lápis e ganha cor por onde se passa (`gzM`, 100x160 quadradinhos de 4 m, salvo em `S.gz`). Cor em dois tons no trecho `GIZ` do `opaque_fragment`; contorno, risco e papel em `pGZ`; o grão é o `tNR` (nenhuma textura nova pesada, regra do dono). Risco preso no mundo, e preso no navio quando se está a bordo. É o visual padrão desde 28/12/2026 (`mare_img2`). No quadro 4 o jogo confere se o aparelho desenhou; se não, tenta mais simples e por fim volta ao antigo. Ideias aprovadas para depois: dano que mostra o papel e botão de foto. O link pode ir na bio do Instagram dele; o jogo NÃO deve citar o dono nem a arte dele.
16. Telas (28/12/2026): `python3 fonte/arte/papel.py` desenha as peças em `fonte/ui/` (botões, placas, quadro, logo) e reduz as letras (Kalam `GizT` e Caveat Brush `GizB`, licença OFL); `fonte/papel.css` entra por último e manda nos estilos antigos. Cor de tinta `#23305e`, papel `#fbf5e6`. Peça nova: usar `--placa`, `--placav`, `--placaz`, `--ct`, `--ce`, `--painel`.
17. Mapa (28/12/2026): `fonte/mapa.js` mostra a arte do dono inteira, SEM zoom (regra dele), só com a marca de onde se está: nada de nomes, listas, lojas ou ícones (terra se vê pela placa no lugar). `python3 fonte/arte/mapa.py` faz `mapa.webp` (terceiro arquivo do artifact) a partir de `fonte/arte/mapa_guia.jpg`: o que existe em cor, o resto no lápis. A arte é deitada (1316x728) desde 28/12/2026 à noite, enviada por ele. Região nova: polígono em `COR` e pontos em `MGR`. O terreno grande futuro segue essa arte.
18. Projeto só no papel, ler antes de fazer cada parte (o dono edita): Black Flag e equipamentos https://claude.ai/artifact/1L3qzphoKHzMgZv5kJRJ1X ; lojas, casas e fazenda https://claude.ai/artifact/1omtaNuKwd7UW4XWMWLyUg ; economia com preços testados https://claude.ai/artifact/CxEdnVguJkeFKpgwFzuhQq .

19. Alforje (28/12/2026): `fonte/criar.js`, abas Alforje e Criar; receitas por categoria em `CATS`, uma aberta de cada vez. Receita de bancada aparece só como lembrete de onde se faz.
20. Ofício (28/12/2026): `fonte/oficio.js`. Rendimento por classe da árvore (`a.c`: f fina, m média, g grossa, x gigante, só com machado de ferro) em `RARV`; pedra e veio em `rendP` (veio com `q=1` é rico). Ferramenta tosca (`S.tos`, 80 golpes, feita na aba Criar) quebra; a de ferro (`S.fd` golpes que restam, `S.fm` máximo, começa em 500) perde o fio e se conserta na forja, perdendo 10% do máximo a cada conserto. Gravetos de arbusto e pedras do campo: `S.col` guarda o que foi pego e volta em dias. É a base das lojas.
21. Fogo e comida (28/12/2026): `fonte/fogo.js`, painel `fogo` (`abreFg('fogao'|'rancho'|fogueira)`). Fogueira montada em Criar (`S.fgs`, até 3, 5 gravetos e 4 pedras, chão seco, chuva apaga); espeto gasta 1 graveto (`ESPT`). Fogão de casa (`S.fgo` = horas de fogo) só cozinha com lenha e panela: 1 madeira = 3 pratos, 1 graveto = 1. Panela `S.pan` (300 pratos): forja, $90, ou velha ao revirar (certa até a terceira vez). Pratos em `PRATO`. O fogo do acampamento do rancho nunca apaga. Vender prato na taverna fica para a parte das lojas.
22. Igreja (28/12/2026): `fonte/igreja.js`, prédio em que se ENTRA ANDANDO (sem tela preta). Regra do dono (28/12/2026): por dentro, paredes e telhado FECHADOS, para sentir o ambiente; `cameraI` fica entre as paredes (`dnI` = está dentro) e `IGM.den` é o enfeite interno. Sentar no banco: `SBI`, `sentaI`, `levantaI`. Padre Sabiá (frases em `SERM`) e Irmã Marry, nomes dados por ele. O padre é SEMPRE baixo, bem gordo, branco e careca. A mesa da sopa (`IGM.mesa`) só existe enquanto a freira está nela, e os dois pobres (`POBR`) somem junto. Bom modelo para as casas que vão abrir. `locI(a,b)`/`denI(x,z)` = medidas da igreja (frente +z, altar -z). Gente com horário: `objI` diz o que cada um faz a cada hora, `rotaI` monta o caminho, `povoI` anda. Culto 9h-11h e 18h-20h, sino uma hora antes, às 6h e às 12h. Vazia no almoço do padre (12h30-14h20) e de noite. Arrombar: `fonte/tranca.js`, ver item 37. Gazua (`S.inv.gazua`) vem de bandido até existir a ilha do submundo, onde também será vendido o aparelho caro de cofre. Quem vê (`quemVe`) corre (`flagra`) e denuncia: `S.proc` = multa, comércio da cidade não atende, paga-se ao padre ou passa em 4 dias. Freira (`FREI`) serve sopa das 11h às 17h. Velho doido: `VELHO`/`velho(dt)`, modelo próprio, bate com a muleta, nunca derruba.
23. Clima (28/12/2026): `fonte/clima.js`. `S.cli`={k,h}; estação muda a cada 6 dias (`estacao()`), sem neve por enquanto (regra do dono). `S.chuva` continua sendo o que o resto do jogo lê. Peso de cada tempo em `PESO_C`, cor em `CORE`, `CLV` = valores suavizados (nuvem, chuva, neblina). Raio só no temporal de verão; no alto da serra pode acertar. Teste que não quer surpresa: `S.cli={k:'sol',h:9999};S.chuva=0`.
24. Jóquei (28/12/2026): `fonte/joquei.js`, pista oval em (-44,141), entrada a leste. `jqD(x,z)` (no gera.py, junto do terreno) = distância até o fio do meio, e é o que aplaina o chão e tira árvore e capim. `posJ(s,raia)`/`sJ(x,z)`. Corrida de 2 voltas contra `RIV`, $10, prêmio 35/15, 3 por dia. Baia descansa o cavalo.
25. Nascer e mapa (28/12/2026, regra do dono): `fonte/nasce.js`. Jogo novo, morte, desmaio e naufrágio levam a um ponto SORTEADO da praia, no mapa inteiro (`praias()`, `naPraia()`). Treino no estande não conta. O mapa é item (`S.inv.mapa`): $25 no armazém ou achado ao procurar dentro de casa (`achaMp`); sem ele o botão some (`semmapa` no body). Casa nova que abrir: chamar `achaMp`.
26. Foz dos riachos: a água desce antes da margem e chega no nível do rio (`foz`/`fz` em `RS`, no gera.py). Riacho novo já sai certo.

27. Lojas vivas (28/12/2026): `fonte/lojas.js`. `LJ` = lojas, `ITJ` = preço (c cobra, p paga, m cabe, l lote, f ferramenta), estoque salvo em `S.lj`. O preço muda a cada peça (`fatJ`). Regras do dono: a loja nunca fecha, o funcionário (`horaJ`) trabalha devagar e não sustenta sozinho, encomenda = material + mão de obra com 50% a mais, sociedade de 20% (`S.soc`) e os 40% do funcionário não se vendem. Loja nova: entrada em `LJ`, `FORAJ`, `LJP`, `NMJ`, `ROT_J`/`PASJ`. `noLJ`/`LOTEJ` (gera.py) tira o capim do lote. `comida.js`: moinho, taverna, panos, cana, preço do armazém que cai (`valA`).
28. Casas que abrem (28/12/2026): `fonte/casas.js`. `SL` = cômodo em que se está; `montaS` faz um cômodo fechado no lugar da casa, `entraS`/`saiS` trocam o de fora pelo de dentro, `cameraS` fica entre as paredes, `ficaS` é a parede. Porta: senha de 3 números ou gazua. `CASC` = casas da cidade. Joia roubada só se vende na ilha.
29. Casa própria, cartório, banco e ações: `fonte/obra.js`. `CASK` = tipos e material (números da página da economia), partes em `etM`, salvo em `S.cas`. O que falta fica em traço (`T` de `partesC`). Móveis e baús por dentro. Sede: empregados em `fonte/fazenda.js`.
30. A bordo: `fonte/bordo.js` (equipamentos por lugar `EQL`/`EQP`, Segura!, proa, barril, kit, gancho, marujos `S.trp`, viagem `LGV`, tromba d'água). `fonte/duelo.js`: abordagem, ficar com o navio (só vencendo o duelo), frota que trabalha, forte do mar (`FOR`, vencer pinta o mar), cofre do banco de madrugada.
31. Ilha do submundo: `fonte/ilha.js`, em (0,700), é uma `SL` com `aberta:1`; anda-se nos retângulos de `ANDI`. Só a lápis, luz amarela dos lampiões vem do trecho `il` do `pGZ`. Dinheiro sujo em `S.sujo`. Quem cai perde tudo o que carrega; banco, casa e navio ficam. Guarda, vulto e flor-da-noite também estão lá.
32. Navegar sozinho (29/12/2026, pedido do dono): `lemeS`/`lemeT` em `bordo.js`. O guia manda no leme do navio, não na câmera: frente anda, lado vira, trás freia. Soltou, mantém rumo e força (`CRZ`; o botinho a remo não) e diminui sozinho perto de terra ou do cais. Olhando para o lado, a câmera gira junto com o navio. Canhão (`bordada`): toque atira; SEGURAR mostra a outra bala com a quantidade, e tocar nela troca (pedido dele em 29/12; sem outra bala, segurar não muda nada), 1 bala por salva, usa o outro tipo quando um acaba, sem bala não recarrega, recarga de 5 s, procura inimigo ou forte (`alvoS`) mesmo sem olhar para ele. Teste: `testes/leme.py` (21). Nos testes, dirigir com `g.rumo(angulo)` e parar com `g.solta()`.
33. Gente low poly (29/12/2026): todo mundo (menos o velho doido) usa o corpo novo, malha única com ossos. `fonte/gente/corpo.js` = `LP.corpo(opções)` (cabelos, barbas, roupas, saia, batina); `fonte/avatar.js` traduz a `FICHA` (`fichaA`) e veste o esqueleto antigo. O jogo continua mexendo nos grupos antigos (q, b, c, bE, bD, pE, pD); na hora de desenhar, `corpoT` toca um movimento ou copia a pose antiga, e `prendeA`/`soltaA` põem os grupos no lugar só durante o desenho (chapéu e ferramenta acompanham). `ch:6` = três pontas. Extra de uma pessoa: `ex.op` e `ex.habito`. Quem não deve sumir de `AVS` fora da cena: `o.fica`.
34. Movimentos (29/12/2026): os 82 que o dono escolheu mais a corrida nova. `node fonte/gente/movimentos.cjs` faz `movimentos.json` (vai junto no artifact) a partir de `fonte/gente/movimentos_fonte.json` e alisa a altura do quadril (era o tranco do andar). Origem: Quaternius/Mesh2Motion, domínio público. `fonte/atos.js`: `quemA` (NPC) e `quemEu` (jogador) escolhem o movimento; `ACM` liga o nome da ação ao movimento, `BATE` é o instante da batida, `gesto(id)` toca uma vez, `o.ato={id}` prende um NPC em um movimento. Regras do dono: ginga só para mulher; amurada fora; vara pela metade e na mão esquerda ao recolher; picareta tem que encostar na pedra (`alinha`).
35. `fonte/mexe.js`: `PU` = corpo fora do andar comum. Botão `#pulo` (Espaço no PC): pula; armado andando esquiva ou rola (não leva dano); armado parado com lâmina defende (leva um quinto). `ESC` = escadas, gávea em `C.gav`, cordas de balançar em `CORDAS` (cais e rio) e `C.crd` (navio). `sobeEm` = subir em beirada.
36. `fonte/vida.js`: enxada, regador, lampião (`S.fer.regador`, `S.fer.lampiao`, no Mercado e no Ferreiro; acende sozinho de noite), água em volta de quem nada, soco, faca arremessada, náufrago (`NFG`, um por dia), coisas nas mesas das casas (`MESAL`), cepo de lenha (`CEPO`), roda de música das 18h30 às 23h30 (`MUS`), bêbado (`S.beb`).
37. Tranca de dois dedos (29/12/2026, regras do dono): `abreGz('cadeado'|'porta'|'cofre', dureza, aoAbrir, id)`, sempre 5 pinos sorteados por `id` (lugar, altura, força da mola, folga) e guardados em `S.tz.s`. Dedo esquerdo segura a chave de tensão do começo ao fim (`apertaZ`): soltou, os pinos caem; se a gazua estava forçando, quebra. Dedo direito enfia a gazua pela boca e empurra (`moveZ`). A gazua NUNCA atravessa o desenho: `cabeZ` diz onde a ponta cabe, `hasteZ` é o caminho da haste, e o pino se apoia nela. No fim os dois dedos descem juntos e devagar (`giraZ`). No PC, espaço = chave de tensão. Só 3 gazuas por tranca por dia (`podeZ`), não importa quantas se tem. A gazua entorta e muda de cor (`ten`): o dono gosta, manter.
38. Baú de outra pessoa é trancado: `bauT(id, aoAbrir, dureza)` abre a tela da senha de 3 números (3 tentativas por dia) ou gazua. Ilha (`ilh`), bandidos (`band`) e casas (`bc0`...). Baú do próprio jogador (casa dele, rancho, navio) abre direto.
39. Relação de 29/12/2026 (tarde). `fonte/cozinha.js`: fogo com inventário (`noFg(o)`, até 3 vagas, 4 no fogão), contagem na tela, fica pronto e espera; bancada e encomenda de loja também (`S.fila[lugar]`, `poeB_`/`pegaB_`); validade por leva (`vl`, `VALH`, `levaV` leva a idade junto; vale no porão e nos baús); água do rio crua faz mal (`S.doe`), na panela vira `aguaf`; pisar no fogo queima (`queimaT`).
40. `fonte/sobe.js`: escadas do cais (`ESCC`) e do costado em todas as embarcações (`sobeN`), subir em cima das coisas pelo próprio desenho (`tentaSubir`, `PU.k==='cima'`), luneta da gávea (`LNT`), marca de tiro (`marcaT`). Nadar cansa e, sem fôlego, tira vida.
41. `fonte/painelmar.js`: balde, furo, vela e mastro na tela (`#avn`), troca de bala (`#mubala`), aba Carga em duas telas (`painelCa`), e a trava de zoom, seleção e copiar do celular.
42. Luta: `d.per` em `quemEu` = pernas de um movimento com o golpe de outro. `punho` = mão limpa, sempre na roleta (nove casas).
43. Giz: `mo` = chuva lava a cor de casas, árvores e coisas (chão e mato só um pouco) e ela volta quando seca; `ln` = pela luneta, o que não foi visto aparece borrado e em cor.
44. Molas da tranca (`TMOL`): mole, média, dura, a que volta e a emperrada, embaralhadas a cada vez que se abre. Mola fraca demais fica mais difícil, não mais fácil: não baixar `mo` de 1.
45. Roteiro de teste (`fonte/roteiro.js`, pedido do dono em 29/12/2026): cartão em cima com UMA coisa por vez, "Ir" leva até o lugar, depois Sim ou Não; resultado se copia no alforje. É ferramenta de teste, não quadro de tarefa. Toda novidade entra em `ROTP`. Guardado em `mare_rot`.
46. `publica/`: monta a versão dos amigos no Vercel (`node monta.mjs`: baixa do GitHub na versão `VERSAO`, tira o roteiro e o `#debug`; o botão "Encher o alforje" fica, a pedido do dono em 29/12/2026, embaralha o código). Projeto `mare-brava` no Vercel, conta evertoncamara91-4353, pasta raiz `publica`: cada envio ao ramo `main` sobe sozinho, então só enviar o que foi testado.
47. Jogar junto (29/12/2026, primeira versão, a pedido do dono): `fonte/junto.js`. Só aparece no endereço do Vercel e em localhost (`JJON`); o artifact não deixa conectar. Alforje > "Jogar junto": os dois escrevem a mesma palavra, ou abrem o link `#sala=palavra`. Passa posição, movimento, roupa, nome, cavalo e navio (8 vezes por segundo, `estadoJJ`; quem recebe desenha 180 ms atrasado, `poeJP`). Dinheiro, bichos, bandidos, árvores cortadas e construções NÃO são divididos. Os recados vão fechados com a palavra da sala por três correios públicos de TESTE (`JJB`); trocar por servidor próprio antes de abrir para muita gente. Amigo: `pedeAm`/`respAm`, vale quando os dois aceitam (`amigoJ`), guardado em `mare_ami`. Chegando perto aparece "Conversar com Fulano"; aceitou, a voz liga dos dois lados. O botão `#voz` aparece com qualquer pessoa na sala, também com arma na mão (`tocaVz`). Soco de um toque não vale em jogador, só no modo punho. `VERJ`/`versao.json`: avisa quando há jogo novo. Voz de perto só entre amigos: WebRTC direto entre os aparelhos, some a 45 m (`LVZ`); sem servidor de repasse, pode não ligar em algumas redes de celular. Luta: `alvJ()` = bandidos + jogadores, quem leva faz a conta (`certoJ`, `d` tiro/golpe, `n` canhão), quem cai volta em outra praia sem perder dinheiro e fica 7 s sem levar dano. Recado que não pode se perder vai por `certo`. Teste: `testes/junto.py` (49). `publica/conexao.html` mostra se os correios respondem.
48. Computador (29/12/2026, pedido do dono): `fonte/pc.js`. Todo botão da tela tem tecla (letra no botão) e H abre a lista (`AJP`, aberta sozinha na primeira vez). Clique prende o mouse; `soltaP`/`voltaP` soltam e prendem ao abrir e fechar telas. No mar, clique é canhão e botão direito não faz nada. Botão novo na tela: dar tecla e escrever em `AJP`. Teste: `testes/pc.py` (23).
49. Fome, sede e cansaço (29/12/2026, pedido do dono): quase metade da velocidade de antes (por hora do jogo: fome 1,9, sede 2,6, cansaço 0,6), no trecho "computador e necessidades" do `gera.py`.
50. Mesmo mundo (29/12/2026, pedido do dono): `fonte/mesmo.js`. Quem está há mais tempo na sala manda no relógio (`chefeJ`): hora, estação, tempo, raio, vento, maré e ondas iguais (`mundoW`; `DDJ` = diferença de dia, o dia salvo de cada um não muda). Tripulação: só amigo sobe no navio (`sobeCJ`); `CAJ` = estou no navio de outro, `nauA()` vira uma cópia do navio dele e `deltaCJ` devolve ao dono o que o tripulante gastou ou consertou; timão, carga e viagem são do capitão. `JIN` = navio inimigo de outro jogador, visto por todos. `aqueceJ` desenha antes o que travaria na hora. Teste: `testes/mesmo.py` (36).
Antes de criar nome novo em um arquivo destes, conferir se já existe no `index.html`: tudo é um módulo só.

Ordem: `python3 fonte/arte/porto.py` e `python3 fonte/arte/frota.py --semcavalo` (só se mudou modelo; precisa de `pip install bpy`), depois `node fonte/arte/dieta.mjs`, depois `python3 -W ignore fonte/gera.py`, depois `node --check /tmp/chkp.mjs`.
`fonte/arte/modelos.py` e `novos.py` são do Lida. `porto.py` usa funções do primeiro. Os caminhos antigos neles não importam: não rodar direto.

## Nomes que mais aparecem no código
- `S`: tudo que é salvo (chave `mare_v1`). `S.eu`, `S.cav`, `S.nav` posições; `S.bordo` quando está no navio; `S.inv` inventário.
- `S.arm`: `tem` (corpo), `moc` (mochila), `bau` (guardadas no armeiro), `sel` (atual), `p` (balas na arma), `d` (estado 0 a 100), `q` e `pq` (idade da munição, 1 = nova).
- `MI`: mira e luta. `NAU`: física do navio. `ARMA`/`BRANCA`: tabela das armas. `alt(x,z)`: altura do chão. `mod(nome,pai)`: põe um modelo.
- Mundo: terra de -200 a 200, mar ao sul até z=440.
- `#debug` no fim do endereço libera `window.__g`; `window.__para=true` e `__g.quadro(dt)` avançam o jogo à mão.

## Números combinados
- Armas: 2 grandes nas costas, 3 pequenas na cintura, 3 na mochila.
- Munição comprada é nova, a de bandido é velha, e envelhece por dia. Velha: alcance, força e precisão menores, e às vezes falha.
- Ajuda da mira: leve de fábrica, só perto do alvo, nunca contra o dedo. Ajuste na roleta.
- A cavalo a precisão piora com a velocidade. A sniper atira montada, sem a luneta.

- Navio inimigo: só no mar aberto, com canhão a bordo, no máximo um por dia do jogo. Rende-se com 10% de casco. Você também pode se render.
- Jogo novo começa sem barco e com $40; save antigo ganha o navio médio.
- Velas: abrem ao subir a bordo ou ao suspender (empurrar o guia) e só recolhem ao atracar ou descer. Soltar o guia no mar NÃO recolhe.
- Vento, maré e correnteza saem do relógio do jogo (nada salvo). Maré: ciclo de 12,4 h, sobe e desce 0,3. Vento de cara nunca para o navio (metade da velocidade). Curva em `ROSA` (mar.js): popa muito, través bem, bochecha já anda (zigue-zague compensa), proa quase nada. Ondas crescem com o temporal.

## Frota pedida pelo dono (uma por vez, nesta ordem)
Desenho completo (frota, painel no mar, avaria, balas, postos, estaleiro, ordem e decisões): https://claude.ai/artifact/7eYuki2u9Xh82edsYD55h2. APROVADO pelo dono em 27/12/2026 ("pode fazer tudo"), com as sugestões que estão lá. Seguir a ordem da página. Ele edita a página: ler as mudanças antes de cada passo.
Regra do dono (26/12/2026): trancar a embarcação é função do capitão ou de quem ele autorizar; se ficou aberta, o assalto é consequência, com o dono no jogo ou fora. Nunca guardar sozinha na docagem. NENHUM texto do jogo (aviso, dica, fala, loja) pode contar ou lembrar disso.
1. Botinho: só ele, bem pequeno, pouca carga. É com ele que se começa.
2. Barco de um mastro e uma vela: ele mais dois, um pouco mais de carga.
3. Caravela.
4. Navio médio: pode ser o que já existe.
5. Nau.
6. Uma embarcação de exploração.
7. Uma embarcação de combate.
Prontos as sete (28/12/2026): `bote`, `barco`, `caravela`, `medio`, `nau`, `explora`, `combate`. As quatro novas foram adiantadas a pedido do dono. Classe nova = uma entrada em `CLS` (porto.js) mais o modelo; o inimigo usa as mesmas classes.
Passos da página já no jogo: 1 a 4. Próximo: 5 (tripulação nos postos), depois duelo, âncora e cadeado, online.

## Testes
Uma vez: `cd testes && npm install` e `pip install playwright pillow`. Servidor na raiz: `python3 -m http.server 8771`.
- `testes/tudo.py`: 112 conferências, tem que dar todas.
- `testes/macaco.py 3`: toques ao acaso (o número muda a sequência); a lista "ruim" tem que sair vazia.
- `testes/frota.py`: 41 conferências da frota, do estaleiro e do navio inimigo ("dano recebido" é sorte: erra às vezes, repetir). `testes/macaco.py 1 mar`: toques ao acaso no mar.
- `testes/roleta.py`, `arsenal.py`, `pontaria.py`, `arm.py`: armas. `nav.py`, `mar.py`: navio. `vento.py`: velas, vento, maré.
- `testes/fisica.py`: 108 conferências de sólidos, flutuação, danos e das sete embarcações.
- `testes/nado.py`: 29 conferências do nado, do chapéu e dos bichos na água. `testes/pesca.py`: 27 da vara e da aba Criar de pesca.
- `testes/oficio.py`: 25 conferências de árvore, pedra, mina e ferramentas.
- `testes/fogo.py`: 42 conferências de fogueira, fogão, panela e pratos.
- `testes/igreja.py`: 52 da igreja, do roubo e das pessoas. `testes/tranca.py`: 45 da fechadura e dos baús, com dois dedos de verdade. `testes/clima.py`: 16. `testes/joquei.py`: 22 (o robô corre de verdade, demora uns 5 minutos).
- `testes/praia.py`: 21 de nascer na praia, mapa como item, foz dos riachos e "Encher o alforje" (antigo "Material de teste", `kitT` em nasce.js, primeiro item do alforje: completa tudo, dá $30.000, conserta e abastece o navio e libera a igreja de novo).
- `testes/lojas.py` 45, `casas.py` 35, `obra.py` 54, `fazenda.py` 22, `bordo.py` 33, `duelo.py` 23, `ilha.py` 33. `testes/revisa.py` 23: todo balcão e porta se alcança andando, ninguém dentro de parede, peso do quadro na cidade.
- `testes/atos.py`: 51 da gente nova, dos movimentos, pulo, escada, corda, soco e náufrago.
- `testes/relacao.py`: 75 da relação de 29/12. `testes/roteiro.py [folha.jpg]`: 98, todo "Ir" do roteiro.
- `testes/giz.py`: 9 conferências do giz de cera. O robô desenha devagar (meio segundo por quadro).
- `testes/mapa.py`: 9 conferências do mapa.
- `testes/imagem.py`: 21 conferências dos níveis da imagem.
- `testes/some.py 80 3 /tmp`: compara fotos com e sem o corte do que não se vê, em lugares ao acaso; tem que dar "com diferença 0".
- `testes/pt.py cenas.json saida.jpg`: fotos do jogo. `testes/vm.py`: fotos de modelos.
O robô acha alvo com mira perfeita, então não prova sensação de jogo.

## Próximo da fila
Falta das páginas: mapa grande (tamanho ainda sem resposta do dono), carroceiros e navios mercantes, contrabando com tempo e vela negra, negócio próprio, fogo de bordo, músicas (ele manda os arquivos), limite de peso para carregar, online. Também: laço e pistola.
