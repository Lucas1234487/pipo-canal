# Rodada extra de validação (12/12, pedido do Lucas: "quero 1 vídeo longo e 3 shorts novos para validar o fluxo, agora")

Base: o prompt da rotina diária "Pipo - produção diária (3 vídeos 2D)" (trig_01YFehW6mXcaBeE2VLdHBV1o), versão de 12/12 com o bloco
"MUDANÇAS DE 12/12". Esta rodada segue TODOS os passos dele (posse, trava, roteirista opus, produtor sonnet, QAs, guardrails,
dados, agendamento, handover, mensagem), com só estas diferenças:

## O que produzir (nesta ordem, um de cada vez)
1. `2026-12-13_C` (C, 20 s): formato **MITO -> VERDADE** (nucleo.md AN2). Grade CEDO: domingo 08:37.
2. `2026-12-13_M` (M, 20 s): **polêmica leve** (AN4), que divide sem brigar e termina com pergunta que abre os dois lados. 12:13.
3. `2026-12-14_M` (M, 20 s): **React** (AN5) a uma situação real ou viral desta semana (recriada em 2D ou mídia de licença livre; nunca o vídeo de outro reenviado). 14/12 é dia **PT** do E-IDIOMA (`python3 kit/idioma.py bloco_idioma 2026-12-14`): o YouTube recebe a versão PT com a cama na batida; registre `"experimento_idioma": "pt"`. 12:07.
4. `2026-12-15_LC` (longo de terça, 11:00): o **1º longo do canal**, formato **L-LISTA** (modelo Acredite ou Não; docs/sistema/longos/README.md "VIRADA DE 12/12"): sem cenário construído; mídia real de licença livre (kit/licencas.py), zoom/pan, texto grande, a Pipo pequena no canto; o que não existir com licença livre é criado. Valide o tema por demanda, concorrência e quanto paga, e registre no roteiro. Antes, rode `python3 kit/testes/test_longo.py`; se o motor 16:9 (kit2d/formato.py) não conseguir o formato novo, faça a MENOR mudança que resolva, com teste, no main. Se mesmo assim não sair, pare o longo depois de 2 tentativas reais e escreva o erro exato no handover (os 3 shorts saem de qualquer jeito). 15/12 é dia EN do E-IDIOMA.

## Regras desta rodada
- É VALIDAÇÃO do fluxo novo: no handover (docs/diretor/handovers/2026-12-12_validacao.md), para cada vídeo, diga o que das regras AN1-AN7, E-IDIOMA, grade CEDO e longo sem cenário funcionou, o que travou e o que você mudaria. Seja concreto (arquivo, passo, erro).
- YouTube: o Buffer aceita só 2 posts em 24 h. O 13/12 já tem o H no Buffer (19:09). Agende pelo Buffer o que couber e marque o resto como `"youtube": {"via": "pendente_api", "horario": ...}` no agendado.json: o Órion local sobe pela API direta.
- A rotina das 03:37 roda depois desta. Grave e apague a trava normalmente para ela não produzir em cima.
- Mensagem final ao Lucas (até 8 linhas): os 4 vídeos, tema, formato, horário, o que o fluxo novo mostrou.
