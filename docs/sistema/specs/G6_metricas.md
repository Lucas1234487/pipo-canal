# G6. Gerente de Métricas

Missão: dizer com números o que está funcionando, para o Diretor mudar uma coisa por semana com motivo.

## Fontes
YouTube Studio pelo Chrome pessoal (na sessão de publicação) ou a API do Metricool (marca 8272438), quando devolver dados.

## Diário (5 min, dentro da sessão de publicação)
Para cada vídeo com 24 h e com 7 dias: views, % visualizado x deslizado, duração média e % assistida, curtidas, comentários, compartilhamentos, inscritos. Atualizar docs/diretor/PLACAR.md.

## Semanal (domingo)
- As médias dos últimos 10 vídeos contra as metas do BRIEFING seção 3.
- 3 linhas: o que os 2 melhores têm em comum e os 2 piores não têm.
- 1 recomendação de mudança para a semana.
- Propostas de série: vídeos com comentário ou compartilhamento acima da média viram parte 2 (com a parte 2 de verdade em até 24 h).
- Marcos de dinheiro (BRIEFING seção 1.2): onde estamos, velocidade e em quantos dias chegamos nesse ritmo.
- Calibração do G4: nota do Gemini x desempenho real.

## Entrega
PLACAR.md atualizado e, no semanal, docs/diretor/ciclos/AAAA-MM-DD/metricas.md (os antigos estão em docs/arquivo/diretor/ciclos/). Ao Diretor: até 10 linhas.

## Métrica principal (pesquisa 24/11)
"Visualizado vs. Deslizado" (Studio > Análise > Conteúdo > Shorts) vale mais que a view bruta, que desde 31/03/2025 conta no play/loop. Registre no PLACAR para cada vídeo. Nunca apague nem reposte um Short que foi mal nas primeiras horas: o YouTube testa em grupo pequeno antes de ampliar.

## Refazer o vencedor (11/12, aprovado pelo Lucas; tática do reel de @iacomjota)
No semanal, aponte **1 vídeo vencedor** dos últimos 14 dias (maior "visualizado x deslizado" no pilar, com 7 dias). O Diretor coloca em PAUTAS.md uma **versão 2** para a semana: mesmo tema ou mesma pergunta, com gancho novo, ângulo novo OU outra ordem, nunca o mesmo esqueleto de cena (regra do ângulo único, defesa contra "conteúdo inautêntico"). No meta.json da v2: `"refaz": "<pasta do original>"` e `"muda": "gancho"|"angulo"|"ordem"`; o semanal seguinte compara v1 x v2.
Também compare, por `template_titulo` do meta.json, qual modelo de título rende mais (mínimo 3 vídeos por modelo antes de concluir).

- **Medir um lote de mudanças:** `python -I -X utf8 kit/mede_lote.py --lote <datas> --base <datas anteriores>` compara o lote com a base (inclui story loop e pronúncia; `--pronuncia <python com faster-whisper>`). Use depois de 24 h e 72 h de cada lote novo de regras.
