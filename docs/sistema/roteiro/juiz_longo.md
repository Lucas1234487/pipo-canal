# Juiz do roteiro LONGO (e decupagem por capítulo)

Mesma máquina do `juiz.md` (contexto separado, sem as skills de geração, roteiro anônimo, SIM ou NÃO por item com a frase que viola em cada NÃO; não dá nota, não reescreve). Recebe: `nucleo.md` + `nucleo_longo.md`, a espinha do tipo (`espinha_longo.md`: ELC, ELH ou ELK), os vetos do cartão de longo e o roteiro com os tempos estimados de cada capítulo.

## Rubrica binária (todo SIM = aprova)
**Abertura**
1. A promessa central está paga ou encaminhada até 0:10, sem vinheta, saudação ou "in this video"? (LA1, G4)
2. Título e miniatura previstos batem com o que se vê e se ouve nos 10 primeiros segundos? (LA2)
3. Se há short de origem, os 10 primeiros segundos retomam a pergunta dele? (LA1; "não se aplica" conta como SIM)
4. O mapa abre um loop grande claro até ~0:45? (LA3)

**Capítulos**
5. São 4 a 6 capítulos, cada um nascido de uma pergunta que se manda a um amigo e com pelo menos 1 fato novo (não releitura de short)? (LC1)
6. Cada capítulo passa no teste do "but/so" e termina em re-gancho? (LC2, D1)
7. Nenhum trecho passa de 90 s sem lacuna nova, e a nova abre antes de a anterior fechar? (LC3)
8. Há recap de 1 frase a cada 2 capítulos e o penúltimo capítulo é a virada ou a escala? (LC4, LC5)
9. Os capítulos estão marcados como ligados ou desligados conforme o cartão? (LC6)

**Final**
10. O payoff fecha o loop grande do mapa com resposta concreta, sem epílogo? (LF1)
11. A tela final aponta o próximo longo (pergunta de conteúdo + gesto da Pipo para o elemento de vídeo) e não tem loop? (LF2, LF3)
12. Sem verbo de pedido de engajamento no áudio e no texto da tela, nas duas línguas, e nenhum gesto para botões? (F4)

**Pipo, narrador e mídia**
13. A Pipo é trama secundária muda, com mini-arco próprio, sem tapar o assunto e sem nenhuma fala? (LP1, LP2, P0)
14. Só o narrador fala, com voz da lista e tom que casa com o tema, em ritmo de documentário? (LN1, LN2)
15. Toda mídia pronta citada está em `licencas.json` com licença PD, CC0 ou CC BY conferida na página do item, e o crédito de CC BY está na descrição? (LM1 a LM3)
16. O fato central de cada capítulo tem 2 fontes em `fatos.md`? (LM4, D4)

**Política e segurança**
17. A estrutura varia em relação aos últimos longos do canal (abertura, ordem, tipo de virada) e não repete situação com o mesmo desfecho? (LC7)
18. Há valor original suficiente para não parecer template? No compilado: abertura, pontes com fato novo e payoff somam pelo menos ~2 min novos, e os shorts entram sem loop e sem pedido final. (LC1, ELK)
19. Voz limpa e segura: sem gore nos gêneros de borda, nada do REGRAS §1, sem cara de "made for kids"? (V1-V3, LT2, LT3)
20. Nenhum veto do cartão foi violado e o bloco `contrato_longo` bate com o roteiro (gênero, tipo, ligados, loop grande, próximo longo)?

## Revisão
No máximo **1 revisão por capítulo**, localizada: reescreve só os capítulos com NÃO (itens 1 a 4 contam como "capítulo 0", 10 a 12 como "capítulo final"). Reprovou de novo: o Diretor decide (reescreve ou adia o longo; dia sem longo pronto fica só com shorts) e registra no handover. Nada de gerar de novo em loop.

## Calibração
Não há longo publicado para o retroteste às cegas do `juiz.md`: **a calibrar com o 1º longo**. Até lá:
1. N=1 + juiz + o Lucas lê o 1º roteiro de terça e o 1º de sexta.
2. Depois de publicados, comparar os itens com NÃO perdoados contra o relatório de momentos-chave do YouTube (queda na Intro de 30 s, vales a cada re-gancho). Item que não prevê queda nenhuma em 4 longos vira candidato a sair; queda sem item que a explique vira item novo.
3. Meta inicial de leitura: APV ≥30% (faixa 5-15 min da AIR, pesquisa 01). Os números do canal entram aqui quando existirem.

## Marcação dos cortes (item 20 da sabatina)
Na revisão de cada longo aprovado, DOIS revisores em contextos separados (um com esta rubrica, um com `juiz.md` de short) marcam os trechos que viram corte: `{"de": "C2T3", "ate": "C2T9", "revisor": "longo"|"short", "por_que": "...", "abertura": "1ª fala", "topo": "frase no alto", "cena_propria": true|false}`, em `capitulos.json` → `cortes_candidatos`. O trecho precisa ter um começo que se sustente sozinho (o corte ganha abertura própria, loop e gesto final depois). Pipeline e fila com data: item 3 do A FAZER dos longos.

---

# Decupagem por capítulo (longo)

Vale tudo de `decupagem.md` (2ª passada, só depois do juiz; régua única de proporção; schema do trecho e do elemento; Pipo nunca no corpo de ninguém), com estas mudanças. A decupagem de shorts não muda.

## Arquivos
- **Um `WORK/decupagem_capNN.json` por capítulo** (`cap00` = cold open + mapa; `capNN` = capítulo NN; o último = payoff + tela final), escritos em passadas separadas: cada uma cabe no teto de ~1.500 tokens de instrução e, se a cota de 5 h estourar, a produção retoma do capítulo seguinte. Um produtor por capítulo (moderador_r1, P4).
- **`WORK/capitulos.json`** (índice do longo):
```json
{
  "tipo": "oC",
  "genero": "what-if-long",
  "capitulos_ligados": true,
  "promessa_0_10": "...",
  "loop_grande": "...",
  "short_origem": null,
  "capitulos": [
    {"n": 0, "titulo": "Cold open", "inicio": 0.0, "fim": 44.0, "pergunta": "...", "re_gancho": "...", "arquivo": "decupagem_cap00.json"},
    {"n": 1, "titulo": "The first second", "inicio": 44.0, "fim": 150.0, "pergunta": "...", "re_gancho": "...", "recompensa": "...", "arquivo": "decupagem_cap01.json"}
  ],
  "cortes_candidatos": []
}
```
Os `titulo`/`inicio` dos capítulos viram os timestamps da descrição só quando `capitulos_ligados` = true.

## O que muda no trecho
- **Ids com prefixo do capítulo:** `C1T1`, `C1T2`... (únicos no longo todo, para a marcação de cortes).
- **Tempos absolutos do longo** (não do capítulo): o 1º trecho de `capNN` começa no `inicio` do capítulo e o último termina no `fim`; capítulos colados, sem buraco nem sobreposição entre arquivos (tolerância 0,06 s).
- **Duração do trecho:** ~3 a 8 s (LN2), panorâmica e zoom lento contam como mudança.
- **Sem `loop`** no último trecho e sem `pipo.gesto_final` fora do capítulo final; no último trecho do capítulo final, `pipo.gesto_final` = o gesto da tela final (LF2).
- **Elemento novo `tipo: "midia"`** para mídia pronta: `{id, tipo: "midia", arquivo, licenca_id (id em licencas.json), recorte, plano, camada, movimento}`. Mídia sem `licenca_id` = falha.
- **`pipo`** em todo trecho em que ela aparece, com `{onde, reacao, arco}` (`arco` = em que passo do mini-arco ela está; LP1).
- **`cast`:** o mesmo em todos os capítulos (repetido no topo de cada arquivo; mesma pessoa, mesma escala).
- **Régua em 16:9:** a escala relativa (adulto = 1,0) vale igual; o px (`altura_px`) e as zonas seguras do quadro horizontal saem com o motor 16:9 (item 1 do A FAZER dos longos). O compilado de domingo é vertical: régua dos shorts.

## Validação
`python -I kit/decupagem.py WORK` (07/12) valida o longo quando há `capitulos.json` e não há `decupagem.json`: índice, cada `decupagem_capNN.json` (regras duras de `decupagem.md` + as mudanças acima), continuidade entre capítulos, cast igual e `cortes_candidatos`. O capítulo de payoff + tela final pode vir separado com `"final": true` (não conta entre os 4 a 6); sem ele, o último capítulo é o final. No compilado, o short reaproveitado entra como trecho `{"id", "inicio", "fim", "bloco_short": "<pasta>", "corte": [a, b]}` (`docs/sistema/longos/compilado.md`). A marcação de cortes aceita também `id`, `abertura` e `fecho` (`docs/sistema/longos/cortes.md`).
