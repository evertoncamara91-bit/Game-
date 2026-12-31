# Mar: física, navios, a bordo, frota

Os números dos itens são os antigos do `CLAUDE.md`. Regra do dono escrita aqui vale igual.

   Física (28/12/2026): `fonte/cascos.js` é GERADO por `fonte/arte/frota.py` (medidas dos cascos, usadas pelo desenho e pela física). `fonte/fisica.js`: sólidos feitos do próprio desenho (`fixaSolidos` no fim da carga; modelo novo que deva barrar o personagem entra em `SOLK`), `ROP` = pedras para o casco, `flutua` = seis boias (sobe e desce, arfagem, balanço), peso e alagamento em `afunda_`, água dentro dos barcos abertos (`porao`, `nivelP`, tampa invisível), furos/remendos (`A.fu`), rasgos da vela (`A.fv`, material `panoM`), mastro que lasca e tomba (`mastros`), redemoinho do remo (`poca`). Remada em `frota.js` (`remada`, `rema`), resistência da água em `navega`.
30. A bordo: `fonte/bordo.js` (equipamentos por lugar `EQL`/`EQP`, Segura!, proa, barril, kit, gancho, marujos `S.trp`, viagem `LGV`, tromba d'água). `fonte/duelo.js`: abordagem, ficar com o navio (só vencendo o duelo), frota que trabalha, forte do mar (`FOR`, vencer pinta o mar), cofre do banco de madrugada.
32. Navegar sozinho (29/12/2026, pedido do dono): `lemeS`/`lemeT` em `bordo.js`. O guia manda no leme do navio, não na câmera: frente anda, lado vira, trás freia. Soltou, mantém rumo e força (`CRZ`; o botinho a remo não) e diminui sozinho perto de terra ou do cais. Olhando para o lado, a câmera gira junto com o navio. Canhão (`bordada`): toque atira; SEGURAR mostra a outra bala com a quantidade, e tocar nela troca (pedido dele em 29/12; sem outra bala, segurar não muda nada), 1 bala por salva, usa o outro tipo quando um acaba, sem bala não recarrega, recarga de 5 s, procura inimigo ou forte (`alvoS`) mesmo sem olhar para ele. Teste: `testes/leme.py` (21). Nos testes, dirigir com `g.rumo(angulo)` e parar com `g.solta()`.
41. `fonte/painelmar.js`: balde, furo, vela e mastro na tela (`#avn`), troca de bala (`#mubala`), aba Carga em duas telas (`painelCa`), e a trava de zoom, seleção e copiar do celular.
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
- **Largar o cais (`largada.js`, 31/12/2026, pedido do dono):** ao pegar o timão encostado, o navio se afasta sozinho, de lado, em 3,6 s (`largaC`/`largaT`), e a vela pega aos poucos. Encostou andando, o casco escorrega na madeira e a proa vira para o lado livre (`deslizaC`); antes ele enganchava porque o empurrão era medido do ponto que batia até o meio do navio. `preN` devolve em `D` as partes do cais tocadas. Teste: `testes/cais.py` (22, as sete embarcações).
- **Revisão dos navios (31/12/2026, dois agentes; teste `testes/navios.py`, 33):** escada do timão sem canhão (combate 14, nau 8); quem embarca não nasce dentro do canhão; canhões alternam os bordos em `CANH`; `novaNau` tem um valor de `m` por mastro (antes o terceiro nunca quebrava) e `vesteN` completa jogo salvo antigo. Corda de balançar é filha do mastro (`C.crd`: `L`, `ga` = quanto sobe ao agarrar para passar da borda). Mastro 0 caiu: `caiMast` joga no mar quem está nele. Cabo entre mastros é código (`G.est`), some se um dos dois cair. Toco lascado (`G.TK`). Furo: desvia de canhão (`vaoF`) e aparece por dentro (`c.FI`).
- Inimigo: ao encostar dá ré (`I.re`); `sk` diminui quando anda. Com amigo na sala o mar não para com tela aberta (`mareP`). O amigo vê furo, rasgo, mastro, canhões e gávea (`desNJ` chama `aparencia`; altura no 4º número de `b`/`C`; mastros do inimigo em `I[9]`). Bala de jogador acerta mastro (`v:2`, `mt`) e respeita Segura! e reforço.
- FALTA (achado e não feito): "Segura!" para o tripulante; balanço da corda visto pelo amigo; mastro caído não tem conserto no mar; âncora não existe; água e dano fáceis demais (números propostos no plano, esperando o sim).
- Navios piratas: ramo `piratas` (`corvo` exploração, `carrasco` combate), esperando o sim da imagem.
