# Rotina semanal de domingo (21:47): texto pronto

O Lucas cola o bloco abaixo como prompt da rotina semanal de domingo 21:47 (a que já existe). Nada aqui publica, posta ou manda mensagem em nome dele.

---

```
Rotina semanal do PipoPop (domingo 21:47). Guardrail semanal, regras R54 a R57. Siga na ordem e não pule passo.

1. Coleta. Se houver métrica nova de 7 dias (YouTube Analytics, Instagram, Facebook, Metricool ou CSV do Studio em dados/),
   registre com `python3 kit/dados.py metrica <pasta> <rede> 7d '<json>'`. Use só janela de 7 dias. Se não houver dado novo,
   não invente: anote "sem coleta nesta semana" e siga.

2. Rode o guardrail ANTES de qualquer agente:
   python3 kit/guardrail.py --fila <checkout da branch fila>
   Guarde o código de saída: 0 verde ou aviso, 1 plano de ação (N2), 2 trava (N3), 3 chamar o Lucas (N4), 4 erro do script.
   Saída 4: pare, conserte o arquivo ilegível que o erro apontar e rode de novo. Saída 4 nunca é verde.

3. Leia docs/diretor/semanal/<semana>.md, que acabou de ser gerado. As 5 primeiras linhas dizem processo, resultado, nível,
   mudanças a ler e falta de dado.

4. Leia as mudanças que vencem nesta semana (lista do relatório), uma por uma, com o número do relatório:
   python3 kit/mudanca.py ler <id> --resultado manteve|reverteu|inconclusivo --nota "<sinal, número e n>, ver docs/diretor/semanal/<semana>.md"
   Alvo sem dado: `--adiar --nota "<motivo com número>"` (uma vez; na segunda fecha inconclusiva).
   Reverteu: desfaça a mudança no molde, spec ou portão e registre a reversão como mudança do tipo remocao.

5. Registre de 1 a 3 mudanças novas para a semana que começa, cada uma com dado de origem:
   python3 kit/mudanca.py registrar --tipo <conteudo|formato|visual|roteiro|distribuicao|processo|produto|remocao> \
     --o-que "<o que o espectador ou o pipeline percebe de diferente>" \
     --por-que "<número do relatório>, ver docs/diretor/semanal/<semana>.md" \
     --hipotese "<causa e efeito em uma frase>" --alvo <S1..S6|P1..P5> --rede <youtube|instagram|facebook|todas> \
     --criterio "<numérico, com n mínimo>" --reverter "<numérico>" --alcance "<quais vídeos>" \
     --controle <antes_depois|bracos|nenhum> --leitura <AAAA-MM-DD, até 21 dias>
   Consolidar o que deu certo e remover o que não ajuda contam como mudança. Mudança que fere regra do Lucas não entra
   sem o ok dele. Se o comando recusar, leia o motivo e corrija; não contorne.

6. Rode de novo `python3 kit/guardrail.py --fila <...>` para o relatório já mostrar as mudanças registradas.

7. Conforme o nível final:
   - N0 ou N1: responda cada aviso em 1 linha no ESTADO (docs/diretor/ESTADO.md via kit/estado.py).
   - N2 (saída 1): grave docs/diretor/semanal/<semana>_plano.md até terça, com causa provável (com número), 1 a 3 mudanças
     (registradas no passo 5) e quem faz cada uma. Sem o plano, a próxima semana vira N3.
   - N3 (saída 2): o arquivo dados/trava_semanal.json existe. Ele segura só novidade (estilo, série, lugar, produto ou
     experimento novo). Publicação diária, cortes, extras e o longo do calendário seguem normalmente. Resolva a pendência
     que o relatório aponta e rode o guardrail de novo.
   - N4 (saída 3): escreva para a sessão principal (Órion) um aviso curto para "decisões para o Lucas": o que foi tentado,
     os números, a próxima aposta e a recomendação. Quem fala com o Lucas é a sessão principal, nunca o script.

8. Commit só de dados/mudancas.jsonl, dados/guardrail_historico.jsonl, dados/trava_semanal.json (se existir ou sumir),
   docs/diretor/MUDANCAS.md e docs/diretor/semanal/. Mensagem: "semanal <semana>: <processo>, <resultado>, <nível>".
   Sem segredo, e-mail, telefone ou senha em nenhum arquivo.

9. Mande para o painel do Órion só as 5 linhas do topo do relatório.
```

---

## Vigia de segunda (10:17)

A vigia já existe. Acrescentar ao prompt dela, como primeiro passo:

```
Rode `python3 kit/guardrail.py --semana <semana ISO que terminou ontem> --so-processo --fila <...>`.
Se sair 2, a semana fechou sem mudança registrada (ou com leitura vencida há mais de 7 dias): a trava de novidades foi gravada.
Não apague a trava à mão; ela sai quando a pendência for resolvida e o guardrail rodar de novo.
```

Mudança registrada até segunda 10:17 ainda conta para a semana anterior.

---

## Integração pendente

O portão por vídeo (`kit/guardrails.py`, com s) ainda não lê a trava. A sessão principal deve colar o trecho abaixo dentro de `def checa(pasta, pilar=None):`, logo depois da linha `R = Res()` e ANTES do `if eh_longo(pasta): return checa_longo(pasta, R)`, para valer também para os longos:

```python
    # Guardrail semanal (kit/guardrail.py, 19/12): com dados/trava_semanal.json (N3), segura só NOVIDADE (meta.novidade).
    # Cortes, extras e longo do calendário sem novidade nunca são travados: a publicação diária não para (R26).
    try:
        import guardrail as _semanal
        _mp = os.path.join(pasta, "meta.json")
        _meta_trava = json.load(open(_mp, encoding="utf-8")) if os.path.exists(_mp) else {}
        _trava, _motivo = _semanal.checa_trava(_meta_trava, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    except Exception as _e:
        _trava, _motivo = False, ""
        R.aviso("semanal_trava", f"não consegui ler a trava semanal: {_e}")
    if _trava:
        R.falha("semanal_reprovado", _motivo)
```

E um teste para `kit/testes/` junto (precisa de `meta.json` com `"novidade": "série nova"` numa pasta sintética e de `dados/trava_semanal.json` na raiz; o teste `test_trava_segura_novidade_e_deixa_passar_o_corte_comum` em `test_guardrail_semanal.py` já cobre a função `checa_trava`).

Para a trava funcionar, quem produz marca a novidade no `meta.json`: `"novidade": "<o que é novo>"` (estilo, série, lugar, produto ou experimento novo). Sem o campo, nada é travado.

Outros alinhamentos que o 44 (seção 3.3) pede no portão, para o guardrail semanal não acusar falha causada pelo próprio portão:
- `LONGOS` (1 por semana, terça) e `LIMITES_LONGO` precisam refletir o formato novo: 4 longos (qua dark, sex animação, sáb 3D, dom curta), de 8:00 a 10:30 (a curta pode ser menor). O `kit/guardrail.py` usa `LONGO_DIAS` e `DURACAO_LONGO` próprios por enquanto; quando o portão for atualizado, trocar pelas constantes dele.
- `melhoria_aplicada` no `meta.json` pode apontar para o id da mudança (M-2026-W52-1) quando o vídeo faz parte dela.
