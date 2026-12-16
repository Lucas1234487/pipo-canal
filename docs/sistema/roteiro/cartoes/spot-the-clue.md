# Spot the clue: cozy whodunit em 2 partes (mistério de pista, série)
- pilares: H (parte 1, ~45-55 s) + C (parte 2, a solução, ~20 s)
- origem: reel "Caso 06: O acampamento" de @apistaestaaqui (11/12, 17,6 mil curtidas em 1 dia, comentários resolvendo o caso). Recriar com a nossa cara: nada de copiar caso, personagem ou layout.
- promessa: "Three suspects. One detail gives it away. Will you notice?"
- pra quem manda: o amigo que se acha detetive (o rival observador); não é o fã de true crime (real-mystery)
- motores de lacuna: depoimento x evidência, contradição escondida no cenário
- estrutura da parte 1:
  1. 0-6 s: os 3 suspeitos lado a lado com etiqueta colorida A/B/C + o que aconteceu, em 1 frase ("Someone ate Grandma's pie. One detail gives them away."). A Pipo de lupa e chapéu de detetive.
  2. lugar e hora numa tarja ("9-10 PM · thunderstorm").
  3. 1 depoimento curto por suspeito, cada um com etiqueta nome + função ("NINA, the photographer") e a cena dele.
  4. a evidência física aparece SEM explicar (chão seco embaixo do carro, vela ainda inteira, neve sem pegada). A Pipo reage igual a tudo (sem estouro na pista; ver imparcialidade).
  5. cartões A/B/C na tela + "Who's lying?" + tarja pequena "Answer in part 2".
- parte 2 (vídeo seguinte, já produzida e na fila ANTES de postar a parte 1; regra de série do G2): abre com o cartão A/B/C e o "you said...", mostra a pista com zoom e paga em 1 frase. Loop normal.
- **IMPARCIALIDADE (12/12, Lucas, ep. 1 reprovado: "ta muito obvio que nao e a Tess"; "o usuario deve ser o detetive"; "voce nao sabe brincar")** - regra dura, vale acima do resto deste cartão:
  - O narrador NUNCA conduz: proibido "you'll think it's X", "look closer at...", "notice the...", "but wait", qualquer frase que aponte, absolva ou acuse um suspeito. Ele só apresenta fatos na mesma voz para todos.
  - Os 3 suspeitos têm o MESMO tempo de tela (±1 s), o mesmo número de falas e o mesmo tratamento de câmera; nenhum close a mais no culpado nem no inocente.
  - A pista decisiva aparece UMA vez, sem destaque (sem zoom, brilho, som, estouro da Pipo ou repetição). Repetir um detalhe (ex.: a porta de entrada) entrega o caso. A Pipo não estoura na pista: reage igual a tudo.
  - Pelo menos 2 pistas falsas plausíveis (uma contra cada inocente), mostradas com o mesmo peso da verdadeira.
  - Teste antes do render: o juiz lê a parte 1 sem saber o culpado e diz quem foi; se acertar com certeza na 1ª leitura, está óbvio demais e volta. O certo é dar para 2 suspeitos.
- **Trava A4 (kit/contrato_roteiro.py, FALHA):** o roteiro.json declara `contrato.suspeitos` ({"A": s, "B": s, "C": s}, tempo de tela em segundos, diferença máx. ±20%) e `contrato.pista_decisiva` (palavra-chave; aparece no máx. 1 vez entre falas e textos de tela); frases de condução (you'll think, look closer, notice the, but wait, olhe melhor, você vai achar...) na fala dão FALHA.
- vetos (duros):
  - **sem crime violento, corpo, sangue ou vítima**: o caso é leve e doméstico (torta comida, vaso quebrado, presente aberto antes do Natal, cachorro solto, troféu sumido). Terror desligado como em real-mystery.
  - **a pista é sempre FÍSICA** (chão, horário, objeto, clima), **nunca a aparência** de alguém. Em 11/12 o 3º comentário mais curtido do reel original (589) dizia que a polícia pegaria o suspeito negro "porque ele é negro". Por isso: elenco variado, culpado sorteado entre os 3, e o suspeito que "parece culpado" (sujo, mal-humorado) não pode ser sempre o de outra etnia. O QA-Claude confere.
  - uma solução só, que se acha no vídeo (rever mostra a pista); sem pegadinha que depende de saber algo de fora.
  - pergunta sem verbo de pedido no vídeo ("Who's lying?"); o "comment A, B or C" só fora do vídeo, conforme o experimento E-FUNIL (textos_por_rede.md).
- estilo: quadro_investigacao ou pipopop. Série: `"serie": {"id": "clue-NN", "parte": 1|2}` no meta.json.
- exemplo de pauta: "The missing pie" (3 netos, cozinha, a pista é a farinha só num dos aventais lavados... sem rosto culpado).
