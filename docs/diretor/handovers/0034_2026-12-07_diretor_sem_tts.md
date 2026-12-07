# Handover 0034 (07/12, Diretor agendado): produção de 08/12 NÃO rodou, TTS bloqueado na nuvem
MUDOU HOJE:
- Posse ok (main + fila, autoria do Lucas, chaves Gemini/Buffer gravadas em ~/.pipo). Sem trava anterior.
- BLOQUEIO: o edge-tts (WebSocket para speech.platform.bing.com) falha na nuvem. O proxy não aceita WebSocket (/root/.ccr/README.md: "report, do not work around"). Sem tts.py não há voz, timing, render nem faixa PT. Não improvisei outra voz: trocar o motor de TTS mexe na identidade do canal e é decisão do Lucas/Órion.
- Entregue: fila/social/banner_en.png (2048x1152, arte da Pipo, "Weird-but-true science, explained fast." + "Shorts daily · Long videos Tue · Fri · Sun").
- NÃO produzidos nem agendados: os 3 shorts de 08/12 (nenhuma pasta criada; pesquisador, roteirista e produtor não foram disparados para não gastar tokens sem poder renderizar). Gêneros não escolhidos (dados.py tabela não trouxe linhas úteis; sem estouro para repetir).
CUSTO: ~0 agentes; só o Diretor (Sonnet).
PROPOSTA DO DIRETOR:
1. Rodar a produção num ambiente com WebSocket liberado (PC do Lucas/Órion), ou liberar speech.platform.bing.com no proxy da nuvem, ou o Lucas aprovar um TTS por HTTPS (ex.: Gemini TTS) com vozes variadas equivalentes. Meu voto: liberar o domínio; é a opção que não muda a voz do canal.
2. 08/12 provavelmente fica sem short novo; se o Órion produzir à mão, a ordem sugerida é 1 weird-but-true (C), 1 relatable-pov/M, 1 what-if, todos 20 s.
3. Sem corte de grade proposto: o gargalo é de ambiente, não de orçamento.
LIÇÃO (Diretor): antes de abrir a rodada, testar tts.py (edge-tts) com 1 frase; se falhar, avisar na hora e não montar pesquisa/roteiro.
