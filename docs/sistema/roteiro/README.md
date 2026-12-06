# Roteirista novo do PipoPop (desde 06/12, decisão do Lucas)

Base: docs/diretor/pesquisa_roteiro/moderador_final.md (veredito + respostas do Lucas) e generos_final_top22.md (top 22 + lista narrativa do H).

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
  "genero": "tipos-de-pessoa",
  "modificador": null,
  "pra_quem_manda": "o amigo que sempre 'chega em 5 minutos'",
  "pedido_pipo": "Pipo, de barba branca, aponta o relógio do fundo: 'Você viu quanto tempo passou?'",
  "detalhe_rever": "o relógio do fundo anda 3 horas enquanto ela espera"
}
```
`genero` é um slug da lista abaixo; `pedido_pipo` segue F3-F5 (sem verbo de pedido); `detalhe_rever` existe de verdade no vídeo.

## Cartões esperados (lista fechada)
**Top 22** (pilares de cada um em generos_final_top22.md §3):
identificacao-cotidiano, familia-brasileira, tipos-de-pessoa, mito-x-verdade, vida-adulta-clt, alerta-de-golpe, psicologia-cotidiano, voce-sabia, regionalismo, comida-brasileira, pets-engracados, casal-e-crush, desafio-quiz, corpo-humano-teste, etiqueta-regras-invisiveis, absurdo-autoral, vida-de-estudante, historia-real-absurda, nostalgia-br, parodia-de-genero, origem-das-expressoes, voce-prefere.

**Narrativos só do H** (fora do top 22): mito-folclore, filosofico-e-se, mininovela, sobrevivencia. O H também pode usar os narrativos do top 22 (historia-real-absurda, parodia-de-genero, absurdo-autoral).

Gênero fora desta lista não passa no `kit/gancho.py`. Terror segue desligado. Quando o top 22 se esgotar, os gêneros são reranqueados pelo desempenho por contrato.
