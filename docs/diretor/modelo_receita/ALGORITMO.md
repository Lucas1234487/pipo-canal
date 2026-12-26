# Como o algoritmo reage (26/12/2026, em andamento)

Ideia do Lucas (12h06): simular a conta do algoritmo e usar a equação como alvo das outras MLs. A fórmula exata é por pessoa e ninguém de fora tem; o que dá para medir é a reação.

## TikTok, dia a dia (primeira conta)
Cerca de 350 mil vídeos, sempre contra o próprio canal. Quanto as views que **ainda vão vir** mudam quando o sinal dobra:

| Fim do dia | Envio por view | Salvo por view | Curtida por view | Comentário por view | Ritmo de hoje |
|---|---|---|---|---|---|
| dia da postagem | 1,15 | 1,10 | 0,87 | 1,00 | |
| 1º dia | 1,10 | 1,08 | 1,03 | 1,02 | 1,10 |
| 2º dia | 1,06 | 1,06 | 0,99 | 1,01 | 1,32 |
| 4º dia | 1,05 | 1,05 | 1,00 | 1,00 | 1,39 |

Leitura: **envio e salvo é que puxam**; curtida e comentário quase não mudam nada. Depois do 2º dia manda o embalo que o vídeo já tem. Os sinais explicam pouco do total (de 9% para 13% no 1º dia, dentro do canal): há muita sorte no meio. É relação, não prova de causa.

## Kuaishou, a medida mais limpa que existe
KuaiRand-Pure: o app mostrou 7.583 vídeos **ao acaso** para 27 mil pessoas, 1,2 milhão de vezes. Isso dá a reação verdadeira a cada vídeo, sem o filtro do algoritmo. Depois comparei com quantas vezes o app escolheu mostrar cada um por conta própria (mediana de 638 mil vezes no mês), descontando idade e duração do vídeo.

Subir 1 degrau (1 desvio) no sinal multiplica as vezes em que o app mostra:

| Sinal | Multiplica por | Faixa | Medida confiável? |
|---|---|---|---|
| **Ficou bastante** (long view) | **1,66** | 1,58 a 1,75 | sim (0,87) |
| **Foi ao perfil** | 1,42 | 1,21 a 1,65 | pouco (0,23) |
| **Curtiu** | 1,38 | 1,18 a 1,62 | pouco (0,17) |
| **Comentou** | 1,19 | 1,04 a 1,35 | pouco (0,07) |
| Mandou | 1,03 | 0,92 a 1,15 | quase nada (0,04): não dá para concluir |
| Seguiu | 0,82 | 0,69 a 0,99 | quase nada (0,04): não dá para concluir |
| "Não quero ver" | 0,96 | 0,86 a 1,07 | quase nada (0,09) |

Todos juntos explicam **20%** do que o app mostrou. O resto é gosto de cada pessoa, sorte e coisas que a base não traz.

**A equação que sai daqui:** o que mais pesa é a pessoa ficar vendo. É o que o modelo 1 (quem fica) prevê. Envio e salvo, que puxam no TikTok, não dá para medir nessa base.

## Onde parei (12h10, limite de uso das 5 horas)
1. **Testar a ideia:** trocar o alvo do `estouro_grande.py` por "nota do algoritmo" (envio e salvo com esses pesos, mais o ritmo do 1º dia) e ver se o acerto em estouro sobe acima de 64,6%. Só vale se subir em canal novo.
2. **Kuaishou:** `show_cnt` (quantas vezes o app mostrou) contra terminar, ficar pouco, seguir, mandar, salvar e "não me mostre".
3. **YouTube e Instagram:** conferir com `dados/yt_curvas_2026-12-26.json` e as curvas dos nossos.
4. **Instagram pelo caminho oficial:** a API Business Discovery da Meta devolve `view_count` dos Reels de outras contas profissionais. Falta ler a página de regras de uso e os limites antes de propor. Cadastro de desenvolvedor e termos são do Lucas. Raspar está fora: os termos proíbem e o risco é da conta dele.
5. `longo_base.py` estava baixando a YouNiverse (CC BY 4.0, Zenodo 4650046): refazer com `PIPO_ML=/tmp/pm python3 longo_base.py --gb 3.4`.
6. `perguntas_todos.py` (as 44 perguntas para todos os vídeos) escrito, falta terminar o teste antes de pôr na fila do PC.
7. `le_frase.py` (rede que lê a frase, em torch): 57,2% só com texto, 40% dos dados e 1 volta; falta rodar inteira.
