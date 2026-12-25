# Como refazer
roteiro_fonte.py -> gera_roteiro.py -> voz.py e voz_en.py -> anim/cenas.py render <calendarios|samoa|datas> -> monta.sh p00 ... p06 (render.py e 2 passes) -> som.py -> mix.py pt|fb|en -> monta.sh junta -> gera_meta.py.
- Retomada: cada etapa pula o que já está pronto. Blocos dos trechos em /tmp/ld30/cena/bl_*, partes prontas em /tmp/ld30/ok. Para refazer uma parte, apagar o arquivo dela em ok/ (e o bloco, se for trecho novo). p07 é o encerramento (tem versão _fb: FB=1 python3 render.py fb).
- Mídia: licencas.json em /tmp/ld30/mid/src; fotos e bandeiras novas em anim/midias_novas.json (campo baixar) para /tmp/ld30/novo/f e /tmp/ld30/novo/src; Natural Earth 1:10m em /tmp/ld30/novo; texturas da Terra em /tmp/ld30/tx (8192x4096).
- Olhar antes de renderizar: python3 anim/cenas.py folha samoa 303,304.5
- Linha da data: IDL (hoje), IDL95 (1995 a 2011) e IDL94 em render.py, usadas em todos os mapas.
- Shorts: anim/base.py e curto.py com as cenas antigas (calendarios.py, samoa.py, datas.py). gera_meta.py só mexe neles com SHORTS=1. O som.py ainda lê os tempos de samoa.py e datas.py.
- Trilha: depois do som.py, só os primeiros 40 s mudaram em 25/12 (folhas de papel no lugar dos golpes); de 41 s em diante foi emendado o fundo original. Refazendo do zero, a trilha sai com as mesmas notas, com variação pequena de sorteio.
