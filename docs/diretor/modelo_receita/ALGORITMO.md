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

## Onde parei (12h10, limite de uso das 5 horas)
1. **Testar a ideia:** trocar o alvo do `estouro_grande.py` por "nota do algoritmo" (envio e salvo com esses pesos, mais o ritmo do 1º dia) e ver se o acerto em estouro sobe acima de 64,6%. Só vale se subir em canal novo.
2. **Kuaishou:** `show_cnt` (quantas vezes o app mostrou) contra terminar, ficar pouco, seguir, mandar, salvar e "não me mostre".
3. **YouTube e Instagram:** conferir com `dados/yt_curvas_2026-12-26.json` e as curvas dos nossos.
4. **Instagram pelo caminho oficial:** a API Business Discovery da Meta devolve `view_count` dos Reels de outras contas profissionais. Falta ler a página de regras de uso e os limites antes de propor. Cadastro de desenvolvedor e termos são do Lucas. Raspar está fora: os termos proíbem e o risco é da conta dele.
5. `longo_base.py` estava baixando a YouNiverse (CC BY 4.0, Zenodo 4650046): refazer com `PIPO_ML=/tmp/pm python3 longo_base.py --gb 3.4`.
6. `perguntas_todos.py` (as 44 perguntas para todos os vídeos) escrito, falta terminar o teste antes de pôr na fila do PC.
7. `le_frase.py` (rede que lê a frase, em torch): 57,2% só com texto, 40% dos dados e 1 volta; falta rodar inteira.
