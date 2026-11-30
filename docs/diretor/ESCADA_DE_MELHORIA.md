# Escada de melhoria (Lucas, 30/11: "cada vídeo tem que ser melhor que o outro")

Regra: NENHUM vídeo sai igual ao anterior. Antes do roteiro, leia as 3 últimas linhas desta tabela. Cada vídeo:
1. ataca o ponto mais fraco do anterior do mesmo pilar (e o ponto fraco mais repetido da escada) com UMA mudança concreta e visível (motor, cenário, roteiro, som, ritmo), escrita em meta.json: "melhoria_aplicada" e "vs_anterior" (pasta do anterior);
2. depois do QA, o Gemini assiste o novo e o anterior do mesmo pilar e responde: qual é melhor, em quê, e qual o ponto mais fraco do novo (custo zero no limite do Claude);
3. o Diretor acrescenta 1 linha aqui. Se o Gemini disser que o novo NÃO é melhor, a próxima mudança é maior (troca de cenário, de estilo de animação, de estrutura) e o handover avisa.
Na semanal: os números (views, retenção, compartilhamentos) julgam a escada; o que subiu vira padrão (spec/motor), o que não subiu sai.
O guardrails trava vídeo sem "melhoria_aplicada" no meta.json.

| data | pasta | pilar | melhoria aplicada | Gemini: melhor que o anterior? | ponto mais fraco (alvo do próximo) |
|---|---|---|---|---|---|
| 30/11 | (base) | todos | regras do 08_HISTORIAS_E_VISUAL | - | personagens flutuando, fundo sem relação com a fala, objeto como bloco com nome escrito (panetone), cena final sorvete x açaí sem sentido |
| 30/11 | 2026-11-30_C (ep020) | C | um lugar só ligado à fala (quarto à noite), pessoa deitada com sombra de contato, pernilongo desenhado; motor: sombra de contato automática + objeto pernilongo | SIM (Gemini: fundo ligado à fala, profundidade e objetos desenhados melhores que a praia; piorou: Pipo pipoca solta no ar, corrigido antes de postar). Gemini 8,2, visual 7,5; QA-Claude CORRIGE -> APROVA | terço de baixo da tela vazio (chão + tapete sem ação) e fala "os ovos" sem ovos na tela |
| 30/11 | 2026-11-30_M (ep021) | M | 3 camadas de verdade: escrivaninha em primeiro plano (objeto novo do kit2d), moça sentada com sombra, calendário de parede desenhado virando nov->dez, objetos desenhados na mesa | SIM (Gemini: objetos mais integrados, fundo ligado à fala, personagens ancorados; piorou: poluição gráfica rua->gráfico, corrigida). Gemini 8,0, visual 7; QA-Claude CORRIGE (som: SFX sobre a voz, trilha inaudível) -> APROVA | gráfico 46 x 4 pequeno no quadro da parede (sem rótulo 46%); moça pequena atrás da mesa grande; som: master -15 LUFS |
| 30/11 | AVALIAÇÃO DO LUCAS | todos | ver docs/diretor/avaliacoes_lucas/2026-11-30.md | M: melhor gráfico até agora (INSPIRAÇÃO, não padrão; tudo que o Lucas elogia é ponto de partida); H: melhor história, gráfico péssimo; C: mediano | proporção/realismo (faixa de pedestre de lado, carro ao lado da pessoa, porta no teto); semear o plot no começo; quadro inicial do C; tema do M; tema "olho do lado" saturado |
| 30/11 | AVALIAÇÃO DO LUCAS (ep019) | H | - | da frase "quem caça olha pra frente, quem cuida olha pros lados" até o fim: história, efeitos e áudio maravilhosos (inspiração); Gemini deu 6,3: QA subavalia emoção e som | levar a virada emocional e o som desse trecho para o começo dos próximos H |
