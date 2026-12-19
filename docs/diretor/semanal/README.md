# Guardrail semanal: como ler

Pedido do Lucas em 19/12/2026: "guardrail que rode toda semana, guardrail.py mesmo, que valide se a gente está melhorando ou não". Regras R54 a R57. Especificação completa em ecossistema/44_guardrail_semanal.md.

Dois arquivos com nome parecido, papéis diferentes:
- `kit/guardrails.py` (com s): portão POR VÍDEO, antes de agendar.
- `kit/guardrail.py` (sem s): a SEMANA inteira, depois do fato. Sem modelo de IA, só leitura de arquivo e conta.

## O que cada relatório tem

Um arquivo por semana ISO nesta pasta: `AAAA-Www.md` (gerado, não editar). As 5 primeiras linhas bastam:

1. **Processo** (APROVADO ou REPROVADO): a gente olhou o dado, mudou alguma coisa com hipótese escrita antes e leu no prazo.
2. **Resultado** da coorte da semana passada (vídeos que já têm 7 dias): MELHOROU, IGUAL, PIOROU, SEM DADO ou BASE EM FORMACAO.
3. **Nível** de N0 a N4 e o código de saída.
4. **Mudanças a ler nesta semana.**
5. **Falta de dado**: o que não deu para medir e por quê.

Embaixo vêm as tabelas: sinais por rede, regras do calendário e o que falta.

## Processo

APROVADO quando:
- a semana tem pelo menos 1 mudança nova registrada com `kit/mudanca.py` (P2; vale até segunda 10:17);
- nenhuma leitura está vencida há mais de 7 dias (P3);
- nenhum critério foi editado depois do registro (o hash de pré-registro bate).

Qualquer um desses falhando: REPROVADO. Falha de calendário (P1) não reprova, mas sobe o nível.

## Resultado

Sinais de taxa, nunca total, por rede (YouTube por idioma até o E-IDIOMA fechar em 01/01/2027):

| Sinal | O quê | Conta | Muda de verdade a partir de |
|---|---|---|---|
| S1 | gancho | YT "ficaram para ver"; IG e FB 100 menos "pulou nos 3 s" (mediana por vídeo) | 3 pontos |
| S2 | retenção | % médio visto (mediana por vídeo) | 3 pontos |
| S3 | ressonância | (compartilhamentos + salvamentos) por alcance; no YT, compartilhamentos por view | 25% a mais ou a menos |
| S4 | conversão | seguidores ganhos por view | 25% |
| S5 | ponte short para longo | views do longo vindas de Shorts por view dos cortes | 25% |
| S6 | profundidade do longo | minutos assistidos por view | 0,5 min |

Como decide:
- Coorte da semana passada contra as 4 coortes anteriores (janela móvel; o canal compete com ele mesmo).
- Porcentagens (S1, S2, S6): diferença das medianas com intervalo de 95% por bootstrap de 2.000 reamostras, semente fixa. Mínimo de 8 vídeos.
- Contagens (S3, S4, S5): razão das taxas com intervalo de Poisson. Mínimo de 10 eventos somando coorte e base.
- MELHOROU ou PIOROU só quando o intervalo inteiro fica de um lado e a diferença passa do mínimo que importa. O resto é IGUAL.
- Longos: janela de 4 semanas contra as 4 anteriores; o longo da semana aparece só como posição (acima do 75º percentil, no meio, abaixo do 25º).
- Só entra métrica de 7 dias. Janelas `parcial_*`, 24h e 72h ficam fora.
- SEM DADO nunca vira zero e nunca vira PIOROU.

Resultado da semana:
- **MELHOROU**: o sinal-alvo de alguma mudança que vence nesta semana melhorou e nenhum sinal-guarda (S1, S3) piorou.
- **PIOROU**: um sinal-guarda piorou em 2 redes, ou 2 sinais pioraram na mesma rede.
- **SEM DADO**: menos de 3 sinais com dado na rede principal (YouTube).
- **IGUAL**: o resto. A maioria das semanas vai dar IGUAL: é o tamanho do canal, não falta de trabalho.
- **BASE EM FORMACAO**: nas 4 primeiras semanas do formato novo (a partir de 21/12/2026) o guardrail só coleta; os números aparecem sem veredito. A base antiga de shorts nunca é régua do formato novo.

## Níveis e o que cada um pede

| Nível | Quando | O que fazer | Saída |
|---|---|---|---|
| N0 verde | processo aprovado e nada piorou | nada além do registro da semana | 0 |
| N1 aviso | 1 sinal piorou, 1 regra conferível falhou, ou leitura atrasada até 3 dias | o Diretor responde em 1 linha na semanal | 0 |
| N2 plano de ação | mesmo sinal-alvo IGUAL ou PIOROU 2 semanas seguidas; P1 abaixo de 85%; leitura vencida há mais de 3 dias; foco de tema (P4) em aviso 2 semanas | gravar `AAAA-Www_plano.md` nesta pasta até terça: causa provável com número, 1 a 3 mudanças, quem faz | 1 |
| N3 trava | processo REPROVADO; plano de N2 não feito; a mesma regra dura falhou 2 semanas seguidas | `dados/trava_semanal.json` passa a existir: o portão segura só NOVIDADE (estilo, série, lugar, produto, experimento novo). Publicação diária, cortes e extras nunca param | 2 |
| N4 chamar o Lucas | 3 semanas seguidas com sinal-guarda PIOROU; 4 semanas sem nenhum MELHOROU; SEM DADO na rede principal 2 semanas seguidas; N3 duas vezes no mês | linha em "decisões para o Lucas" no painel e aviso curto pelo app (quem manda é a sessão principal, nunca o script), com o que foi tentado, os números e a próxima aposta | 3 |

Saída 4 é erro do próprio script (arquivo ilegível, por exemplo). Nunca é lida como verde.

A trava sai sozinha: na próxima rodada que não der N3, o arquivo é apagado.

## Comandos

```
python3 kit/guardrail.py                                  # fecha a semana atual (domingo à noite)
python3 kit/guardrail.py --semana 2026-W52 --fila <checkout da branch fila>
python3 kit/guardrail.py --semana 2026-W52 --so-processo  # vigia de segunda 10:17: só processo, não apaga o relatório de domingo
python3 kit/guardrail.py --sem-escrever                   # só mostra, não grava nada
python3 kit/mudanca.py registrar ...                      # ver ROTINA.md
python3 kit/mudanca.py ler M-2026-W52-1 --resultado manteve|reverteu|inconclusivo --nota "..."
python3 kit/mudanca.py listar --abertas
```

A pasta `fila/` fica em outra branch. Sem `--fila`, as regras que leem `meta.json` ficam SEM DADO e o relatório avisa.

## Mudança: o que conta e o que não conta

- Conta: mudança de conteúdo, formato, visual, roteiro, distribuição, processo, produto, e também **remoção** (tirar o que não ajuda) e **consolidação** (fixar o que deu certo, com critério de não regressão).
- Não conta: mudança sem número e sem arquivo de origem no "por quê"; o comando recusa.
- Teto de 3 por semana; no máximo 2 com braço de controle abertas ao mesmo tempo.
- Não dá para abrir mudança num sinal que tem leitura vencida: ler antes de mexer de novo.
- Inconclusivo é resultado honesto. A mesma hipótese inconclusiva 2 vezes fecha como sem efeito e não volta.
- Mudança que fere uma regra do Lucas (ex.: corte sem a cena final) só com o ok dele.

## O que ainda depende de dado que não existe

- Métricas de 7 dias por vídeo: YouTube sem número desde 14/12; `dados/metricas.jsonl` vai até 13/12. Precisa da coleta no Órion local (YouTube Analytics, Graph API do Instagram) ou do Metricool, com o CSV do Studio como reserva.
- S2 (`pct_visto`), S4 (`seguidores_ganhos`) e S5 (`views_vindas_de_shorts`, `views_cortes`) nunca foram coletados.
- Campos do formato novo nos `meta.json`: `estilo_longo`, `rotatividade`, `pesquisa_tendencia`, `checklist_qualidade`, `fio_semana`, `liga_com`, `origem`, `longo_pai`, `loop`, `cena_final`, `link_longo`, `data_roteiro`, `ferramentas`, `novidade`. Quem produz grava; até lá a regra correspondente sai SEM DADO.
- Não conferido pelo script: R24 (corte casa com o trecho do longo, precisa dos mp4), R13, R10, R12, R32, R36 e R37, loja e estampas. Ficam para o revisor.
