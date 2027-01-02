# C1 pronto para a produção de 11/01/2027 (vaga T1 de terça 12/01)

Esta pasta é a semente do vídeo. A branch `fila` não estava disponível para o Diretor em 01/01, então a semente fica no main. A produção de 11/01 copia esta pasta para `fila/2027-01-12_T1/` e segue a rotina de short próprio (docs/diretor/prompts/producao_diaria.md, passo 4S, com a regra de personagem fixo da REGRAS §12).

- `roteiro.json`: 1ª passada aprovada no calendário (voz, contrato, pauta, story_loop, falas e quadros, loop, capas, estampa). `python3 kit/gancho.py <pasta> --pilar T1` passou em 01/01 (0 falhas, 4 avisos: sem 2ª pessoa e sem contradição na abertura, que o formato de 1ª pessoa aceita; decupagem e cenas ainda não existem).
- `fatos.md`: 2 fontes.
- `meta.json`: textos por rede, horários das 4 redes, braços dos testes (capa IG A / YT B, semeado, sem tradução). Preencher no render os campos de `preencher_no_render`.

Falta, nesta ordem:
1. Quadro parado da Dona Celma (ficha em `docs/diretor/series/personagens_fixos.md` §3) no tamanho do celular, mostrado ao Lucas antes do render (REGRAS §4.22 d).
2. Decupagem (2ª passada do roteirista) e `kit/decupagem.py` = 0.
3. Produção 2D, tum-pim, marca Eco (`kit/marca_eco.py`), camadas (`camadas_produtor.json` x `qa_camadas.json`), QA, guardrails = 0, faixa EN do YouTube (REGRAS §2.1).
4. Duas capas (A e B) e 2 ou 3 aberturas para o Trial Reel do IG (aposta 3).
5. Agendar: YouTube 18:00, Instagram 21:30, TikTok 21:35, Facebook 15:07; link no canal de WhatsApp nos primeiros 10 min, se o canal já existir.

Nada foi renderizado.

Em 02/01/2027 a pasta passou de `2027-01-04_T1` para `2027-01-12_T1`: o Lucas aprovou o lote que empurra o calendário de testes 8 dias (`docs/diretor/pedidos_lucas/2027-01-02_lote_calendario.md`). Só mudaram as datas (pasta, horários do meta.json e este arquivo); roteiro, fatos e textos seguem iguais.
