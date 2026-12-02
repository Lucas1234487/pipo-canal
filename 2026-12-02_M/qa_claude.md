# QA-Claude 2026-12-02_M (31,73 s)
VEREDITO: CORRIGE (leve, 1 rodada). Sem REGRA DURA: sem tema proibido, direito autoral, fato falso nem defeito técnico.

Técnica medida (ffmpeg): -14,3 LUFS integrado, true peak -1,5 dBTP (alvo -14 / <= -1: OK). LRA 3,0. Sem quadro parado >3 s (freezedetect 1,5 s: nada), sem silêncio >0,4 s. Final (31,6 s) limpo: celular na almofada, sem botão extra.

Gemini (nota 6,4), conferido em quadro cheio:
- 0:01 e 0:14 "Pipo flutuando": FALSO POSITIVO. Espiga (0:01) e pipoca (0:14) estão sentadas no braço do sofá, base encostada, sombra de contato.
- 0:04 "quadro da parede muda de padrão": FALSO POSITIVO (painel de azulejos coloridos é o mesmo em todo o vídeo).
- 0:01-0:10 "Pipo sem papel": FALSO POSITIVO leve (reage e dá tapinha; ponta de mascote ok).
- 0:04 e 0:22 "disco como caixote": PARCIAL, ver correção 1 (desenhado, mas fora de escala).

Checklist 1-9:
1 flutuar: nada flutua (Pipo, celular e LP apoiados). 2 fundo: sala única, bate com a fala. 3 personagem sem papel: criança só entra em 18,2 s ("filhos"), com papel. 4 bloco com palavra: etiqueta "2014" é só detalhe do LP desenhado, ok. 5 profundidade: tapete, mesa, sofá, sombras, ok.
6 (H) não se aplica. 7 direito autoral: nada de marca/obra; "Deezer" só como fonte em texto. 8 posição/escala: LP de capa quase do tamanho do tronco do homem (0:04 e 0:22), fora de escala = CORRIGE. 9 semente: "DE NOVO?" + capa "2014" + "retrospectiva" em 0:00-0:04, emoção plantada.
Continuidade: homem (camiseta laranja, cabelo castanho) e criança (roupa roxa) iguais do início ao fim; fone só a partir de 19,7 s (coerente com a fala). "30 ANOS E MEIO" enorme e legível (12,2-15,2 s); 24/pico e 6 em 10 batem com fatos.md. Nenhum texto sobre rosto; legenda cai no tronco/mãos, nunca no rosto.

CORREÇÕES EXATAS:
1. 4,2-6,0 s e 22,7-24,0 s: reduzir o LP/capa a ~1/2 do tamanho atual (hoje ~tronco do homem) e baixar para o topo da legenda não ser tocado (a capa sobe até a faixa "MESMA DA ÉPOCA" / "MÚSICA VELHA É").
2. 13,7-15,2 s: a linha de fonte "Deezer, 1.000 pessoas no Reino Unido (2018)" está minúscula e sobre prateleira/planta; aumentar ~30% e dar fundo escuro atrás do texto (precisa ler em celular).
3. 25,7-28,7 s: "Seis em cada dez" soa verdade universal; trocar a fala por "Na mesma pesquisa, seis em cada dez dizem estar presos nas mesmas músicas" (a fala deve soar como "uma pesquisa", ano só na tela).
4. fatos.md (fatos 2 e 3): 2ª fonte (Louder, Mixmag) "achada na busca, não aberta". Abrir e registrar como lida, ou trocar por fonte lida; só então manter "via ... Louder" na descrição.
5. 28,7 s: texto do topo "QUAL A SUA MAIS REPETIDA?" repete a legenda "MAIS REPETIDA?" na mesma tela; pode ficar só um.
Menor, opcional: Gemini 0:02-0:03 achou o início arrastado; sem evidência no quadro (corte a cada ~1,5 s), manter.

## RECONFERÊNCIA (Diretor, 02/12) — correção da rodada 1 aplicada
LP reduzido e apoiado abaixo da legenda; fonte "Deezer 2018" 44 px; fala "Na mesma pesquisa, seis em cada dez..."; texto duplicado removido; fatos reabertos (Louder fora, Mixmag + MBW); master -14,0 LUFS / -1,9 dBTP; qa_check sem alertas.
VEREDITO: APROVA (após correção)
