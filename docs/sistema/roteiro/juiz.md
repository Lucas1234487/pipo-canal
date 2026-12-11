# Juiz do roteiro

Roda em contexto separado, sem as skills de geração. Recebe o roteiro (ou os candidatos) anônimo e embaralhado, o núcleo, a espinha e os vetos do cartão. Responde cada item com SIM ou NÃO e, para cada NÃO, a frase do roteiro que viola. Não dá nota, não reescreve.

## Rubrica binária (todo SIM = aprova)
1. Quadro 0 tem rosto com emoção num lugar de verdade e se entende no mudo? (G1)
2. A 1ª fala fala com "você" e tem contradição, sem abrir com número, ordem ou saudação? (G2, G4)
3. A lacuna está clara até 2 s? (G3)
4. Cada beat passa no teste do "mas/então"? (D1)
5. O corpo entrega o que o gancho prometeu? (D2)
6. O final paga a lacuna do gancho? (F1)
7. Pra quem a pessoa manda está claro (um tipo de pessoa nomeado ou óbvio)? (F2)
8. Há um detalhe real que recompensa rever, e ele existe no vídeo? (F2, F5)
9. O pedido da Pipo é um só, nos últimos ~1,5 s, dentro do loop, como gesto ou pergunta? (F3)
10. Sem verbo de pedido no áudio e no texto da tela (comenta, curte, compartilha, marca, salva, manda pra quem, vota, segue)? (F4)
11. A última fala emenda na 1ª e o final abre L' que o recomeço responde? (L1, L2)
12. Segue os tempos da espinha do pilar (E20 ou E60)?
13. Nenhum veto do cartão foi violado? Gênero e modificador batem com o bloco "contrato"?
14. Voz limpa e segura: sem frase de IA, gíria forçada, fato batido, terror ou tema vetado? (V1-V3)
15. **Story Loop** (H obrigatório; C/M se houver o campo): cada loop tem em jogo, grande pergunta com dois lados plausíveis, finta e novo gancho? No H, há pelo menos 2 loops em cascata?
16. Há um obstáculo ou "vilão" claro (pessoa, regra, relógio, bicho) contra quem a história anda? (H; no C/M, a crença errada pode ser o vilão)
17. A cena aparece ANTES da explicação (mostra, depois diz)? Frase que explica algo que ainda não apareceu na tela = NÃO.
18. **Corte de 20%:** tente cortar o último quinto da fala. Se o vídeo continua pagando a lacuna sem ele, NÃO (o trecho sobra e sai).
19. O título do meta.json foi escrito antes da fala, e a fala cumpre o título (sem prometer o que não entrega)?
20. **Frase a frase:** cada fala responde a anterior e abre uma pergunta nova? Aponte a fala que só fecha (ponto de saída).
21. Há um pico (contraste, opinião contrária ou número chocante) até 10 s?
22. O corpo tem 2 ou mais detalhes concretos (número, nome, lugar, data) e frases de tamanhos diferentes? (kit/texto_humano.py avisa)

A checagem automática (`python kit/gancho.py <WORK>`) cobre parte dos itens 2, 10, 11 e 13; o juiz não pula esses itens por isso.

## Revisão
No máximo **1** revisão, localizada: reescreve só os trechos com NÃO. Reprovou de novo: o Diretor decide (reescreve ele mesmo ou entra a reserva) e registra o caso no handover. Não gera de novo em loop.

## Calibração
1. **Retroteste às cegas:** o juiz recebe 10 pares de vídeos já publicados (melhor x pior em "visto x deslizado"), cada par do mesmo pilar e da mesma rede, sem métricas nem datas. Aplica a rubrica e diz qual do par é o melhor.
2. **Aprovado com ≥ 8 de 10** pares certos (ou ≥ 15 de 20). Abaixo disso, corrige a rubrica (não o gerador) e retesta com pares novos.
3. Checagem contínua: o juiz concorda com o Lucas em pelo menos 2 de 3 vídeos que ele avaliar.

## Fluxo
- **Até a calibração passar:** N=1 + juiz. Um roteiro, a rubrica, no máximo 1 revisão.
- **Depois (híbrido):** 3 pares gancho+final de motores diferentes; a checagem automática e os itens G/F/L eliminam os que violam o núcleo; entre os aprovados, o juiz escolhe 1; escreve-se 1 roteiro inteiro e ele passa por 1 auditoria. Se o juiz falhar numa recalibração, o fluxo volta ao N=1.
