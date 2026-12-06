# Handover do lote dos 18 estilos (05/12/2026, 19h25 a 22h15)

Resultado: os 18 estilos estão implementados, com teste e prévia, e foram para a main. Os 18 kit2d/testes/estilo_*/teste.py e kit/testes passam (45, test_guardas incluído).
Mosaico: kit2d/testes/estilos_mosaico.jpg. As previa.mp4 de 4 s ficam só locais (estão no .gitignore).
Música ambiente de leve ligada em todos os vídeos: kit/audio_estilo.py, compose.py e faixa_en.py. Fica cerca de 25 dB abaixo da voz nas prévias. Sem "estilo" no cenas.json o comportamento é o antigo.

## Custo (tokens por agente, Sonnet, em sequência)
| Agente | Estilos | Tokens |
|---|---|---|
| A1 | infra + papel_recortado, quadro_investigacao, mapa_antigo | 240 mil (acima dos 150 mil por causa da infra) |
| A2 | vhs_analog_horror, giz_lousa, livro_popup | 173 mil |
| A3 | teatro_sombras, hq_quadrinho, aquarela | 148 mil (1ª tentativa cortada às 19h52 pelo limite de uso de 5 h; refeita às 21h30) |
| A4 | vaso_grego, isometrico_lofi, espaco_3d | 160 mil |
| A5 | maquete, neon_cinema, caderno_checklist | 172 mil |
| A6 | infografico_vintage, fliperama_8bit, massinha | 163 mil |
Total: cerca de 1,06 milhão de tokens nos agentes, mais o que a 1ª tentativa do A3 gastou antes de ser cortada.

## Mais bonitos
hq_quadrinho, espaco_3d e neon_cinema (depois deles: isometrico_lofi e fliperama_8bit).

## O que ficou fraco (polir primeiro, 1 por dia)
- Chapéus: as pontas do cabelo de milho ainda aparecem em alguns (fliperama_8bit, neon_cinema, aquarela e teatro_sombras, que usa coroa). Vale corrigir de uma vez em acessorios.py (máscara da cabeça).
- vaso_grego: o "elmo" parece um boné ou chapéu, não um elmo grego, e o cipreste parece uma folha. É o mais fraco.
- maquete: a Pipo fica grande demais em relação às casinhas (proporção) e a base é verde chapada.
- massinha: só o cenário tem cara de massinha; falta a marca de dedo e o brilho estarem mais visíveis.
- aquarela: as manchas parecem blobs digitais.
- livro_popup: não tem a página virando (só o levantar das camadas).
- teatro_sombras: as silhuetas são estáticas e o cenário é escuro.
- mapa_antigo: a Pipo fica em pé sobre o mapa sem um chão claro.
- vhs: a Pipo não leva o efeito de fita (é de propósito: ela não muda).
- Cada estilo tem lugares alternativos (cidade, floresta etc.), mas só o lugar padrão da prévia foi olhado em imagem.
- O teste_escrivaninha já falhava antes do lote (não investigado).

## Notas do Lucas (06/12)
Ele discordou da minha lista de fracos: maquete levou 9 e massinha 8. Os de verdade mais fracos para ele: teatro_sombras 4 (silhuetas precisam se mover, presas a varetas com sombra, como mão humana), fliperama_8bit 5.5 (precisa ser pixel art de verdade; só textos, lua e chapéu estão bons), quadro_investigacao 6, vhs 7, vaso_grego 7. Os preferidos: aquarela e isometrico_lofi 10, papel_recortado 9.5. Ordem de polimento em 10_ESTILOS.
Atualização (06/12): corte 5; infografico_vintage liberado e por último na fila de polimento; escolha às cegas de 2 candidatos por kit2d/estilos/escolher.py (notas em notas_lucas.json, fora do estilos.json).
