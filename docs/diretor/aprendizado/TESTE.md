# Teste do ciclo de aprendizado nos vídeos já publicados (regras escritas em 02/01/2027, antes de rodar)

**Pergunta:** se o ciclo existisse desde novembro, ele teria escolhido vídeos que pulam menos?

- **Dados:** reels do Instagram, 1ª publicação de cada vídeo, alcance de 100 ou mais, sem longo. Resultado = pulo nos 3 s menos a mediana dos 14 reels anteriores.
- **Ordem do tempo:** a previsão de um vídeo só usa vídeos publicados 48 h ou mais antes dele. Começa quando há 10.
- **Três versões:** só a base pública; só os nossos; a base corrigida pelos nossos. A que vai para o fluxo é a terceira, ganhe ou perca: as outras duas dizem de onde vem o acerto.
- **Duas medidas:** correlação de ordem entre previsto e real; e escolher 1 de 4 vídeos vizinhos, contra a média dos 4.
- **Teria ajudado:** a terceira versão escolhe vídeos com 2 pontos ou mais a menos de pulo que a média do grupo, com acaso de até 10%. Abaixo disso, o ciclo registra e ordena, mas não reprova ideia sozinho.
- **YouTube:** a mesma conta com "escolheram assistir", só para conferir.

**O que já era conhecido:** os números dos cortes foram vistos antes de escrever as marcas `recorte`, `contexto`, `corte` e `comprido`. Nelas o teste não é prova limpa; só os próximos cortes provam.

## Resultado (02/01/2027, `python3 kit/aprender.py testar`)
| Instagram, 77 previsões | Correlação | Escolher 1 de 4 | Acaso |
|---|---|---|---|
| Só a base pública | +0,11 | −2,0 pontos de pulo | 11% |
| Só os nossos | +0,10 | −0,9 | 32% |
| Base corrigida pelos nossos | +0,17 | −0,2 | 48% |

**Não teria ajudado**, pela regra escrita antes. A base sozinha foi a que chegou mais perto, e os nossos números ainda não somam. No YouTube (45 previsões), a base sozinha escolheu 4,3 pontos melhor (acaso de 6%) e a corrigida, 3,2 (14%): mesmo recado. Por isso a nota só ordena, e não reprova ideia sozinha. Refazer quando houver mais 30 reels.

## Previsão escrita antes: cortes de 02 a 10/01
Já estão agendados e ninguém mexe neles. São 9 recortados do longo (02, 03, 04, 05, 06, 07, 08, 09 e 10/01, todos `_K1`) e 2 com cena própria (`2027-01-02_K2` e `2027-01-04_K2`).
- **Previsão:** no Instagram, o pulo mediano dos recortados fica 4 pontos ou mais acima do dos shorts próprios dos mesmos dias (sem reprise).
- **Se der menos de 2 pontos,** a trava da imagem recortada sai do `kit/aprender.py`.
- **Ler em 13/01** com `cortes_contra_proprios.py`, trocando o período.

## Previsão registrada em 02/01/2027, antes de publicar: as 9 amostras do laboratório
O Lucas viu as 9 antes do público, gostou mais do coelho que some e não entendeu muito as outras 8. Saem todas sem mudança ("Não mude os 8, poste assim, vamos testar").
- **Previsão:** no Instagram, o coelho tem pulo menor que a mediana das outras 8, cada uma medida contra a mediana dos 14 reels anteriores a ela, com 48 h ou mais.
- **Leitura:** quando as 9 tiverem 48 h (o Confete de Sol sai perto de 06/02; sem ele, lê com 8 e marca como parcial).
- **Quanto vale:** é 1 vídeo contra 8. Acertar só por sorte acontece em cerca de metade das vezes. Serve para somar às outras notas dele, não vira regra sozinho.
