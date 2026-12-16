# Aval do Lucas (desde 12/12)

Um arquivo por dia de publicação: `AAAA-MM-DD.md`, criado às 08:00 da véspera pela rodada de pautas.

Formato:

```
# Aval 2026-12-14
| pilar | tema | gancho (1ª fala) | virada | prova de crença | charme | status |
|---|---|---|---|---|---|---|
| H | ... | ... | ... | ... | não | pendente |
```

**Trava no código (A6/A7, kit/guardrails.py `checa_aval`):** `troca` no status = FALHA ao produzir (a menos que o meta.json tenha `"aval_troca_atendida": true` depois de refazer o tema); `pipo_charme` no meta.json exige "ok" na coluna `charme` e no máx. 1 por semana (pastas irmãs a até 6 dias). Sem aval do dia = AVISO.

`status`: `pendente` (sem resposta), `ok`, ou `troca: <o que o Lucas pediu>`. A produção das 13:30 lê este arquivo: `ok` e `pendente` seguem; `troca` refaz o tema com o pedido dele. Quem grava a resposta: o Órion local (quando o Lucas responde na conversa) ou o próprio Lucas editando o arquivo.

`charme`: a rodada de pautas escreve `sugiro` no tema que combina com a Pipo charmosa (no máximo 1 por semana; PAUTAS.md, pedido de 12/12) ou `não`. Só vira `pipo_charme` se o Lucas responder ok para aquele tema; sem resposta, não entra.
