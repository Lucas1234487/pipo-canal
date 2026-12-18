# Juiz do roteiro (versão curta desde 12/12)

Roda em contexto separado, sem as skills de geração. Recebe o roteiro anônimo, o núcleo, a espinha e os vetos do cartão. Responde cada item com SIM ou NÃO e, para cada NÃO, a frase do roteiro que viola. Não dá nota, não reescreve.

**Por que 8 itens (decisão do Lucas em 12/12, "enxugar"):** a rubrica tinha 22 itens e o agente de madrugada se perdia nela. Ficaram só os que mexem em views e em envio, mais as regras duras. A versão de 22 itens está em `arquivo/juiz_22_itens_ate_1212.md` e serve de consulta, não de checklist.

## Rubrica binária (todo SIM = aprova)
1. **Arregala os olhos no 1º segundo?** O quadro 0 mostra a cena mais estranha do vídeo, entendível no mudo, e a 1ª fala fala com "você" com contradição ou mito, sem número, saudação ou "did you know". O tema é algo que a pessoa já pensa, repete ou discute, não enquete nem curiosidade de calendário. (AN1, AN2, AN11, G1, G2, G4)
2. **Esse é você?** O `pra_quem` do contrato é um tipo de pessoa reconhecível, e o gancho ou o título aponta para ele. (AN8, F2)
3. **Tem virada?** Há um momento forte até 10 s (imagem estranha ou 1ª prova) e uma virada que revela algo que o espectador não esperava (mito -> verdade, inusitado); no mito (AN2b) a virada pode vir depois dos 40% da duração (Lucas, 18/12). No C, o fato chega por uma história com personagem. A Pipo tem a história paralela dela ligada ao tema e ao arco (`arco_pipo` no roteiro), e o estouro dela cai na virada. (AN2, AN3, AN9, AN10)
4. **Ninguém desliza no meio?** Cada fala responde a anterior e abre uma pergunta nova; nenhum trecho só explica; cortar o último quinto faria falta. (D1, D3)
5. **Paga e fecha em loop, com assinatura?** O final entrega o que o gancho prometeu, a última fala emenda na 1ª e o último segundo tem a assinatura da Pipo (pula + pisca + estouro); em série, o cartão do próximo episódio. (F1, F6, F7, L1, L2)
6. **Fato com fonte?** Cada afirmação central tem 2 fontes em fatos.md e a fala não exagera a fonte. (D4)
7. **O título cumpre?** Título até ~50 caracteres, escrito antes da fala, e a fala entrega o que ele promete.
8. **Regra dura limpa?** Sem verbo de pedido no áudio e na tela, Pipo não fala, nenhum veto do cartão nem tema proibido, sem frase de IA. (F4, P0, V3)

A checagem automática (`python3 kit/gancho.py <WORK>`) cobre parte dos itens 1, 5 e 8; o juiz não pula esses itens por isso.

## Revisão
No máximo **1** revisão, localizada: reescreve só os trechos com NÃO. Reprovou de novo: o Diretor decide (reescreve ele mesmo ou entra a reserva) e registra no handover. Não gera de novo em loop.

## Calibração (a régua é o público)
A cada semana, o G6 compara os itens do juiz com as views 72 h e o stayed dos vídeos da semana. Item que não separa os bons dos ruins em 2 semanas seguidas sai ou é reescrito; item novo só entra com evidência de dado.
