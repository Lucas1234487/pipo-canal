# QA-Claude 2026-12-02_C (35,9 s, 720x1280). Quadros em resolução cheia (ffmpeg).
VEREDITO: CORRIGE (1 rodada; sem REGRA DURA: sem tema proibido, sem direito autoral, fato central sustentado, técnica ok).
Áudio (ebur128): -15,1 LUFS (alvo -14: 1,1 LU abaixo, LRA 2,4), true peak -1,1 dBTP (ok, <= -1). Subir ganho ~+1 dB sem passar de -1,0 dBTP (limitar).
Alertas do qa_check: (a) rosto na faixa da legenda q.638 (21,27 s) = FALSO POSITIVO: é o flash/fade do estouro; rostos acabam em y~770 e a legenda fica em y~795-845. (b) Pipo encostando em texto desde q.708 (23,6 s) = DEFEITO REAL, pequeno: cabeça da Pipo cobre a fonte "Conway, Cowan e Bunting, 2001" (y~985) até ~25,7 s.
Gemini, confirmado nos quadros: 0:01 "faixa amarrada na cabeça" FALSO (é a fitinha MARCOS vinda da colega, objeto citado). 0:13 fone "colado" FALSO (fone vermelho com conchas, ok). 0:19 "nuvens com mesas" FALSO (são as mesinhas de trabalho do roteiro). 0:26 "ovelha" FALSO (é a Pipo pipoca, 21,3 s em diante). 0:31 flutua sem sombra: PARCIAL (há sombra de contato, mas sem chão/bufê atrás dele). 0:00-0:04 chapado: PARCIAL. 0:05 volume e 0:26 clique: não verificável/sem defeito de pico.
Checklist 08 §1-§4:
1 Flutua: só o final (30,7-35,9 s): Marcos em fundo desfocado sem linha de chão; bufê reduzido a um canto. Pipo ok (apoiada).
2 Fundos: todos festa/bufê; ok. Quadro 16,5-18,6 s: 2/3 da tela vazios, só 3 bonequinhos minúsculos na mesa; fraco, não errado.
3 Personagem sem papel: nenhum (colegas são os "ruídos"; Pipo reage).
4 Bloco com palavra: só MARCOS (permitido). "1 EM CADA 3" solto no vazio e rótulos PRESTA ATENÇÃO/IGNORA são texto, não objeto: aceitável.
5 Profundidade: bufê em 1º plano e sombras ok; os 5 colegas em fila, mesma pose (0-4,5 s) = chapado leve.
6/9 N/A (C). Plot semeado: 0-1,7 s já tem nome cochichado + "COMO ELE OUVIU ISSO?"; a virada (foco vazando) aparece só aos 27 s, mas o gancho do 1º segundo se entende.
7 Direito autoral: nada protegido (Marcos, porteiro, coxinha genéricos).
8 Posição impossível: nenhuma. Escala dos bonequinhos sobre a mesa (16,5 s) é intencional.
Fatos: F1 ok (Conway 2001 PDF + Springer são o MESMO artigo; Moray/tutor2u completa). F2 fraco: 2ª fonte é agregador (data.zhenzhi.com); trocar por Wood e Cowan 1995 ou outra fonte aberta. Fala "foco vazando" é leitura dos autores, dita com humor: ok.
Continuidade: DEFEITO: Marcos é o de camiseta azul/cabelo loiro em 1,7-3,2 s (etiqueta MARCOS e cara de susto), mas é o de camiseta verde/cabelo castanho de 12-35 s (fone, final). Trocar 0-4,5 s para o verde ser o Marcos (ou trocar a etiqueta/susto). Nome, Pipo espiga->pipoca em "menos": ok. Sem crachá/copo na mão como no roteiro: leve.
CORREÇÕES EXATAS:
1. 23,6-25,7 s: mover Pipo para a esquerda/baixo ou subir a fonte "Conway..." acima da cabeça dela (y~950); placa amarela "65%/20%" atrás da menina (y~960) está ilegível: aumentar ou tirar.
2. 30,7-35,9 s (5,2 s parado): cortar em 2 planos (ex.: corte aos ~33,0 s com zoom na orelha/fitinha) e dar chão ao Marcos (bufê/mesa atrás dele); falta o texto de topo "VOCÊ VIRA NA HORA?" do roteiro: pôr aos 31,0 s.
3. 12,4-16,3 s (4,0 s no mesmo plano, só troca rótulo): inserir corte aos ~14,3 s. 16,5-18,6 s: aumentar os 3 bonequinhos ou preencher o vazio.
4. Áudio: +1 dB de ganho (alvo -14 LUFS), pico <= -1,0 dBTP.

## RECONFERÊNCIA (Diretor, 02/12, após correção da rodada 1) — quadros 14,8 s / 24 s / 32,5 s
Corrigido: fonte "Conway" legível e placas 65%/20% no primeiro plano; Marcos igual (verde/castanho) do início ao fim; final com movimento, texto "VOCÊ VIRA NA HORA?" e bufê; áudio -14,2 LUFS / -1,2 dBTP; F2 com 2ª fonte (Engle/Georgia Tech). Resíduo leve: "PRESTA ATENÇÃO" encosta no rosto da colega aos ~14 s; pés do Marcos atrás do bufê no final (vira lição para o molde).
VEREDITO: APROVA (após correção)
