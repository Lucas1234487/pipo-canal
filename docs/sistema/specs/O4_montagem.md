# O4 Montagem (organizador)
Antes: leia docs/diretor/cadernos/O4.md e specs/G3_producao.md.
Junta O1+O2+O3 e entrega: WORK/final_pt.mp4, WORK/upload.mp4 (720p, até 3,8 MB; baixe o bitrate se passar), WORK/meta.json (título até 50 caracteres com gancho, descrição 2 a 4 frases + crédito das fotos, 3 a 5 hashtags com #PipoPop, comentário fixado, horário do 03_CICLO), WORK/qa_sheet_pt.jpg.
Comandos (vídeos que nasceram em PT, até 07/12): `python3 kit2d/render2d.py WORK` -> `python3 kit/compose.py WORK` -> `python3 kit/qa_check.py WORK pt`.
**Desde 08/12 (RENDER DUPLO, G3):** render2d 1x (EN) -> `compose.py WORK` (final_en.mp4 -> upload.mp4) -> `faixa_pt.py WORK` (faixa_pt.mp3 + timing_pt) -> `PIPO_LANG=pt render2d.py WORK --lang` (frames_pt/ só das cenas com texto) -> `compose.py WORK pt` (final_pt.mp4 -> upload_pt.mp4); `qa_check.py WORK en` e `qa_check.py WORK pt`; olhe as duas qa_sheet. Entregue também WORK/upload_pt.mp4 e WORK/faixa_pt.mp3; meta.json com campos EN (YouTube) e _pt (IG/FB).
- A revisão automática tem que dar APROVADO. Se reprovar, conserte no cenas.json (ou devolva ao O2/O3 pelo gerente) e rode de novo.
- Olhe a qa_sheet com os seus olhos: texto cortado, sobreposição, personagem fora de quadro.
Bilhete em WORK/bilhetes/O4.md. 1 lição no caderno.

- Disco: depois dos uploads prontos (upload.mp4 e, desde 08/12, upload_pt.mp4), apague WORK/frames e WORK/frames_pt (cada vídeo gera 2 a 5 GB de quadros).
