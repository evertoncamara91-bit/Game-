# Como os filmes da abertura foram feitos
Só é preciso para refazer. O jogo usa os prontos, em `abre/`.
1. Copiar `index.html` do jogo para uma pasta à parte, com `modelos.json`, `movimentos.json`, `arte.json` e `testes`, e trocar nele: mais nomes em `window.__g` (os que `palco.js`, `cenas*.js` e `atelie.js` usam com `g.`), `NP=1400`, `NCH=2600`, opacidade das partículas .86, `pg=1` em `corpoT` e `if(a.o.posF)a.o.posF(a);` antes de `pele_(a)` em `poseA`.
2. `r60.py nome...` grava as tomadas (`F.C` em `cenas.js` e `cenas2.js`) em 60 quadros por segundo; `deriva` e `nasce`/`entra` com `SAI=h2`. `folha2.py` faz uma folha de fotos.
3. `logo/camadas.py` separa o logo do dono (`degola_gemini.jpg`) em letras, água e azul; `letra.py` é a letra de lâmina das legendas; `motion.py` anima; `filmes.py` monta os 8 e diz as durações, que vão para `fonte/abertura.json`.
Os caminhos dentro dos arquivos são os de quando foram feitos: ajustar.
