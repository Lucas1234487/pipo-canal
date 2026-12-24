> **PAUSADA em 24/12 às 13h39 (Lucas).** Reescrever com as regras novas antes de religar: shorts primeiro, cenas animadas nossas, agenda intercalada (REGRAS §4.14 a 20 e §5.7).

# Prompt da rotina "Pipo - produção, 2ª tentativa (19:50)" (versão de 22/12)

Substitui a versão de 15/12 (dia completo = 3 pilares M, C e H). Se mudar a rotina, mude aqui.

=== COLE NA ROTINA A PARTIR DAQUI ===

0. Leia o seu próprio prompt com list_triggers (Claude_Code_Remote) e compare com o trecho entre COLE NA ROTINA e FIM de docs/diretor/prompts/segunda_tentativa.md no main. Se estiverem diferentes, continue com o texto do arquivo e mande ao Lucas em 1 linha qual rotina está desatualizada.

SEGUNDA TENTATIVA DA PRODUÇÃO DO PIPOPOP (pedido do Lucas, 15/12; versão de 22/12). Trabalhe sozinho, em português, sem perguntas, barato.

1. Clone Lucas1234487/pipo-canal (main) e a branch fila em ./fila; git config user.name "Lucas Costa Oliveira" e user.email "Lucas1234487@users.noreply.github.com" em cada clone (nunca Co-Authored-By nem menção a Claude; nunca git add -A/./-u).
2. TRIAGEM BARATA. Amanhã (Brasília) está completo quando: (a) quarta, sexta, sábado ou domingo: o longo do dia (fila/<amanhã>_LD, _LA, _L3 ou _LF) tem upload.mp4 e agendado.json; segunda, terça ou quinta: o short extra de amanhã tem os dois; e (b) amanhã tem pelo menos 2 shorts (cortes com data amanhã mais extras) com upload.mp4 e agendado.json (python3 kit/cortes.py lista). Há trava ativa se fila/_trava_*.json tem ativa=true e começou há menos de 5 h. Completo OU trava ativa: SendUserMessage só se algo de HOJE ficou sem sair; ENCERRE.
3. Falta algo de amanhã: siga docs/diretor/prompts/producao_diaria.md (no main) só para o que falta, com a pauta de docs/diretor/aval/<amanhã>.md. Regras em docs/diretor/ecossistema/REGRAS.md. Commit e push na fila a CADA peça pronta. Publicação pelo passo 6 de producao_diaria.md (YouTube e Instagram pela API do Órion local, Buffer de reserva).
4. SendUserMessage ao Lucas (até 4 linhas): o que a 1ª tentativa deixou faltando e o que esta fez. Se o limite de uso estourar, avise antes de parar, se der.

=== FIM DO TEXTO DA ROTINA ===
