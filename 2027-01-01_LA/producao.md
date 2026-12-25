# Como refazer e como retomar (2027-01-01_LA)
Estado em 25/12/2026: longo montado, pronto para o Lucas ver. Shorts aprovados por ele em 25/12 às 09h32: não mexer.

## Ordem do longo
roteiro_fonte.py -> gera_roteiro.py -> voz.py -> encerramento (cena_final_longo, tema papel, em /tmp/la01/fecho) -> partes.sh (9 partes) -> som_longo.py -> junta.sh -> gera_meta_longo.py -> capas.py a|b|c.
- Retomar: partes.sh pula o que já está em /tmp/la01/lp/pNN.mkv. Para refazer uma parte, apague o arquivo dela e rode `python3 longo.py parte N`. Depois apague /tmp/la01/v.ok e v_fb.ok e rode junta.sh.
- Partes: 0 tapa, 1 cap. 1, 2 cap. 2, 3 Jano, 4 resto do cap. 3, 5 cap. 4, 6 cap. 5, 7 folhinha, 8 cap. 7. Umas 5 imagens por segundo com 2 partes ao mesmo tempo.
- Mudou plano em edl.py: som_longo.py lê os mesmos tempos, então rode de novo.
- Olhar antes: `python3 longo.py folha 37.4,86,115 0.33 3` (sai em /tmp/la01/folha_longo.jpg).
- O som usa as trilhas dos shorts: `SO_FUNDO=1 python3 som.py tapa|palavra|jano` antes de som_longo.py.

## Mídia
licencas.json tem todos os itens usados, com a página lida em 25/12. Arquivos em /tmp/la01/src (vNNN.mp4 do Pixabay, mNNN.jpg do The Met, cNNN.jpg de Cleveland, den3.jpg do Art Institute); recortes rec_*.png feitos com grabCut.

## Motores
- relevo.py e tapa.py (muralha), papel.py (papel), palavra.py e jano.py (cenas em pé). tapa_h.py, palavra_h.py e jano_h.py recompõem para 16:9, ligadas por LONGO16=1.
- longo.py: mesa de papel, portas entre capítulos, etiquetas, legenda e Pipo.

## Shorts
curto.py <tapa|palavra|jano> corpo -> som -> final -> gera_meta.py. `audio` troca só o som de um vídeo pronto.

## Depois de publicar
Gravar o id do YouTube do longo em related_video no meta.json de 2027-01-01_K2, 2027-01-02_K2 e 2027-01-04_K2; no Facebook, link do longo na 1ª linha e no 1º comentário dos cortes.
