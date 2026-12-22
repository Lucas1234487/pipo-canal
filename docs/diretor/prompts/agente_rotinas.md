# Prompt para um agente trocar o texto das rotinas do PipoPop (22/12/2026)

Pedido do Lucas (22/12, 11:02): "Não quero que essas falhas de fluxo se repitam. Me dá o prompt para um agente fazer essas edições." A falha de 21 e 22/12 foi uma só: os textos novos ficaram no repositório e as rotinas seguiram rodando com os textos antigos (produção de 15/12, pautas de 15/12, semanal de 07/12). Cole o bloco abaixo numa sessão do Claude Code que tenha as ferramentas de rotinas (list_triggers, get_trigger, update_trigger), por exemplo a do PC, que já trocou a vigia e a 2ª tentativa.

=== COLE NO AGENTE A PARTIR DAQUI ===

Troque o texto (prompt) de 5 rotinas do canal PipoPop pelo texto novo que está no repositório. Pedido do Lucas em 22/12: "Não quero que essas falhas de fluxo se repitam". Trabalhe sozinho, em português, e faça só isto.

1. Clone Lucas1234487/pipo-canal (main) ou dê git pull. Para cada arquivo abaixo, o texto novo é exatamente o trecho entre a linha "=== COLE NA ROTINA A PARTIR DAQUI ===" e a linha "=== FIM DO TEXTO DA ROTINA ===" (sem essas duas linhas, sem espaços a mais no começo e no fim):
   - docs/diretor/prompts/producao_diaria.md -> rotina "Pipo - produção diária (3 vídeos 2D)" (13:30), id trig_01YFehW6mXcaBeE2VLdHBV1o
   - docs/diretor/prompts/segunda_tentativa.md -> rotina "Pipo - produção, 2ª tentativa (19:50)", id trig_01WDs3qSykGHdogaVYYFhoNw
   - docs/diretor/prompts/vigia.md -> rotina "Pipo - vigia (sync e fallback)" (10:17), id trig_01VbvLZduQX2iT3NhzJG7sAv
   - docs/diretor/prompts/pautas_dia.md -> rotina "Pipo - pautas do dia (aval do Lucas)" (08:00), id trig_01CdrBhPJ5S23v5HiwEL9G4A
   - docs/diretor/prompts/semanal.md -> rotina "Pipo - semanal (pesquisa, métricas, pautas)" (domingo 21:47), id trig_01Cw6a8UgQnrnvcmaqWKrfBM
   Se um arquivo não tiver as duas linhas de marca, não mexa naquela rotina e avise.
2. Para cada rotina: leia com get_trigger e confira que o id e o nome batem com a lista acima. Se o prompt atual já for igual ao texto novo, pule. Se não, troque SÓ o prompt com update_trigger. Não mude horário, modelo, conectores, permissões nem o estado ligado/desligado. Não dispare nenhuma rotina e não mexa em nenhuma outra.
3. Depois de trocar, leia de novo com get_trigger e confira que o prompt salvo é igual, caractere por caractere, ao trecho do arquivo. Diferente: tente mais uma vez; se continuar diferente, pare e avise qual.
4. A produção roda às 13:30 de Brasília. Comece por ela; se faltar menos de 10 minutos para 13:30 quando chegar lá, faça a troca mesmo assim e diga no relatório.
5. Grave docs/diretor/prompts/ROTINAS_ATUALIZADAS.md com uma linha por rotina: nome, id, data e hora (Brasília) da troca e os 12 primeiros caracteres do sha256 do texto colado. Commit e push no main com git config user.name "Lucas Costa Oliveira" e user.email "Lucas1234487@users.noreply.github.com"; nunca Co-Authored-By nem menção a Claude; adicione só esse arquivo.
6. Responda ao Lucas em até 5 linhas: quais rotinas foram trocadas, quais já estavam certas, e qualquer erro.

Daqui em diante, regra: quando alguém mudar um destes 5 arquivos no repositório, a mesma pessoa ou sessão troca a rotina correspondente no mesmo dia e atualiza ROTINAS_ATUALIZADAS.md. Arquivo novo sem rotina trocada é falha de fluxo.

=== FIM DO TEXTO DO AGENTE ===
