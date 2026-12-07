# Roteirista novo do PipoPop (desde 06/12, decisão do Lucas)

Base: docs/diretor/pesquisa_roteiro/moderador_final.md (veredito + respostas do Lucas) e generos_final_top22.md (top 22 + lista narrativa do H).

## Virada para o inglês (07/12, decisão do Lucas; vale sobre o resto deste arquivo)
- O vídeo **nasce em inglês** (público EUA): `roteiro.json` em EN com `"lang": "en"`, `"voz"` (en-US) e `"voz_pt"` (pt-BR) escolhidas na lista de `kit/idioma.py` (VOZES), a mais adequada ao tema. Depois do juiz, o roteirista escreve `roteiro_pt.json` (`{"lines": [...]}`, 1 fala PT por fala EN, localizada, métrico/°C/R$) para a faixa PT do YouTube e a versão PT do IG/FB.
- **A Pipo não fala** (núcleo P0, F3): o pedido final é gesto + pergunta do narrador ou da tela.
- **Gêneros:** a lista fechada é a tabela de `cartoes/INDICE.md` (o `kit/contrato_roteiro.py` lê de lá; trocar a lista = trocar a tabela). Coluna 1 = slug; coluna "pilares" só "H" = gênero só do H. A lista atual é a dos EUA (22 slugs em inglês).
- **Tema:** o banco de pautas brasileiro foi apagado. O Diretor escolhe o gênero; o pesquisador de tendências (G1: Google Trends, YouTube e Reddit dos EUA; do Brasil quando o M for brasileiro) traz 3 opções de tema dentro dele e o roteirista escolhe a melhor. Bloco `"pauta": {"tema", "tendencia": {"fonte", "sinal"}, "atencao": {...}}` (kit/pauta.py).
- Tetos de palavras em EN (estimados, recalibrar no piloto): 1ª frase até 10; C/M até 66 palavras (`kit/gancho.py` REGRAS["en"]).

## Como a pré-produção monta o roteirista
1. **Pilar → espinha (regra fixa):** M e C → `espinha_20s.md`; H → `espinha_60s.md`.
2. **O Diretor escolhe 1 cartão** da lista fechada abaixo (`cartoes/<slug>.md`), olhando a pauta e o histórico recente para não repetir. Registra o motivo em 1 linha.
3. **No máximo 1 modificador**, e só de ritmo: `endorfina` (satisfying) ou `visual`. Nunca dois tons.
4. **Carrega no prompt:** `nucleo.md` + espinha + cartão (+ modificador). Teto: **~1.500 tokens** de instrução por geração. Nada de colar a G2 antiga, a Bíblia ou exemplos longos junto.
5. **Juiz** (`juiz.md`) em contexto separado; no máximo 1 revisão.
6. **Texto fora do vídeo** por rede: `textos_por_rede.md`.
7. **Decupagem (2ª passada, depois do juiz):** o mesmo roteirista escreve `decupagem.json` com a história fechada (`decupagem.md`); `python -I kit/decupagem.py <WORK>`.
8. **Checagem automática:** `python kit/gancho.py <WORK>` (cobra o bloco "contrato", o loop e os verbos de pedido proibidos).

Precedência (nucleo.md): núcleo > cartão > espinha > motor > modificador.

## Bloco "contrato" no roteiro.json (obrigatório)
```json
"contrato": {
  "genero": "types-of-people",
  "modificador": null,
  "pra_quem_manda": "the friend who is always 'five minutes away'",
  "pedido_pipo": "Pipo, with a white beard, points at the wall clock and raises an eyebrow; screen: 'Did you see how long it took?'",
  "detalhe_rever": "the wall clock jumps 3 hours while she waits"
}
```
`genero` é um slug de `cartoes/INDICE.md`; `pedido_pipo` segue F3-F5 (GESTO da Pipo + pergunta do narrador ou da tela; a Pipo não fala; sem verbo de pedido em EN nem PT); `detalhe_rever` existe de verdade no vídeo.

## Cartões esperados (lista fechada)
A lista é a tabela de **`cartoes/INDICE.md`** (22 gêneros de shorts para os EUA desde 07/12; a lista BR de 06/12 está em `cartoes_br/`, arquivo morto). O `kit/contrato_roteiro.py` lê o INDICE na hora: gênero fora da tabela não passa no `kit/gancho.py`. O H não tem gênero próprio: usa a linha "como vira H" dos cartões com H. O M veste o gênero com o assunto da semana, alternando EUA e Brasil. Sem limite de repetição do mesmo gênero no mesmo pilar enquanto estiver funcionando; 3 gêneros novos testados por semana (sabatina 07/12). Terror segue desligado.

## Longos (desde 07/12)
O roteiro do longo usa peças próprias, carregadas junto com `nucleo.md`: `nucleo_longo.md` (regras NL; suspende L1/L2), `espinha_longo.md` (ELC terça, ELH sexta, ELK compilado), um cartão de `cartoes_longo/INDICE.md` e o juiz `juiz_longo.md` (com a decupagem por capítulo). As decisões e o resto do pipeline dos longos: `docs/sistema/longos/README.md`. Nada disso muda as regras dos shorts.
