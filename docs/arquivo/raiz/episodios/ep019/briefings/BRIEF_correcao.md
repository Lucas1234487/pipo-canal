# Correção ep019 (1 rodada só) — achados do QA-Claude em /home/claude/2026-11-29_H/qa_claude.md
Só cenas.json/mixagem (falas não mudam; NÃO mexa em aud/*.wav). Re-render, compose, qa_check APROVADO, novo upload.mp4 com pico <= -1 dBFS, meta.json só "duracao".
1. 21,9-22,9 s "TIVESSE" sai "TVESSE" (I colado no V): corrija (espaçamento da palavra ou quebra do texto). Se for bug do desenho do texto em kit2d (kerning do "I" depois de "T"), corrija no código para todos e diga qual arquivo.
2. 28,8-30,1 s: errado.ogg em 29,72 -> 29,60 e -6 dB; ohh 30,02 -3 dB; errado 28,82 -3 dB ("Impossível" tem que ficar claro).
3. 20,0-22,6 s: Ana não pode ficar parada: olhos_lado muda 0->1 a partir de 20,40 ("inverte"), com zoom/balanço e o carimbo batendo.
4. 56-58,9 s: suba os botões finais ~0,03 y para não encostar na cabeça da Pipo.
(O contador virar 4 meio segundo antes de "quarto" está OK; não mexa.)
Extraia de novo quadros 20,5 / 21,5 / 22,3 / 29,8 / 57,5 s numa folha qa_quadros/folha_corr.jpg e olhe. Apague frames/ no fim. "Correção:" curta no bilhete. Sem commit.
Retorno: até 6 linhas (o que mudou, arquivos de código mexidos, qa_check, tamanho, duração, pico).
