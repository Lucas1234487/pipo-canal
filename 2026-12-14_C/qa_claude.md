# QA-Claude 2026-12-14_C (parte 2 de clue-01) - veredito: CORRIGE (1 item, só PT)
## CORRIGE
- T6, PT, ~16,3-18,6 s: a etiqueta "PRA VOVÓ" (texto escuro com contorno escuro grosso) vira borrão e o Ó se lê como Ô: a 360 px aparece "PRA VOVÔ" (presente para o avô, contradiz a fala).
  Correção: gen_cenas.py linha 162, inverter as cores (cor="#FFF6E6", fundo="#1E1A22") ou tirar o contorno; rerenderizar e conferir o Ó a 360 px. A EN ("FOR GRANDMA") usa o mesmo estilo e melhora junto.
## Conferido (OK)
- Mudo a 360 px: tarja "SNOW STOPPED 8:00 / 0 FOOTPRINTS" (PT "20H / 0 PEGADAS"), entrada lisa, pá com capuz em zoom (T4) e anel pulando de B para A. Solução se entende.
- Sem neve caindo nos quadros (2 qps em 0-10,5 s e 17,5-20 s); relógio em 9:00.
- Legenda não cobre a pista (pá e neve livres; T4 em y 0,70 passa no corrimão). Pipo não cobre a pá.
- Continuidade com a parte 1 (2026-12-13_H): mesma janela, carro, pá, prato, vovó, Tess, Marco; 8:00 -> 9:00. Pista física; culpado não é o "nervoso".
- Fatos: ficção declarada, 2 fontes para a neve; título cumprido; sem obra protegida.
## Notas (não travam)
- kit/gancho.py dá FALHA "quadro 0 chapado": falso positivo a meu ver (quadro 0 é cozinha com janela e vovó); avisos de vovó pequena e sorrindo valem para a próxima.
- MOTOR: texto de etiqueta escura em fundo claro não deve receber contorno escuro.
- Áudio não ouvido (nem som de transição): pronuncia_pt transcreveu "a Tess" como "até isso" nas falas 0 e 5; vale uma escuta.
- Gemini (2.5-flash) deu 6,0: "pá gigante" e "cortiça destoa" são gosto; a pá é a mesma da parte 1 e a cortiça é o quadro de investigação.

Rodada de correção feita (1): rótulo PT "PRA VOVÓ" com fundo escuro, legível a 360 px (conferido pelo Diretor). Liberado para a fila.
DECISÃO DO DIRETOR: o alerta do QA-Gemini sobre neve voltando a cair não se confirmou nos quadros.
