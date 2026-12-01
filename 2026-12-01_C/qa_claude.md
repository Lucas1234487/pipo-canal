# QA-Claude 2026-12-01_C (cheiro de casa de vó)
VEREDITO: CORRIGE (1 rodada; nenhuma REGRA DURA)

Técnica OK: 720x1280 h264/aac, 33,5 s, -15,2 LUFS (alvo ~-14, tolerável), pico -1,0 dBFS, sem silêncio longo, legenda legível sem corte. Qa automático aprovado.
Fatos OK: 5/5 afirmações com 2 fontes em fatos.md; fala não exagera ("única" é hipérbole do gancho, explicada na fala seguinte). Sem direito autoral, sem tema proibido, sem foto real.
Plot/emoção semeados nos 2 primeiros segundos (neto atingido pela onda, "SÓ ELA NÃO SENTE", medidor 0%). Fim na pergunta com 3 opções desenhadas. Gemini 8,5.

Achados corrigíveis:
1. ~26-30 s (quadros "casa de vó"/"você pequeno"): o neto "sentado no braço" da poltrona está atrás da vó, com a perna entrando no armário/roupas; sem apoio nem sombra de contato no braço. Reposicionar apoiado no braço (ou em pé no tapete, com sombra).
2. ~22-24 s ("lá da infância"): neto pequeno translúcido no colo da vó com um bolo flutuando sobre a cabeça dele; não está na mão nem no colo. Pôr o prato nas mãos/colo.
3. Roupas do armário (todas as cenas do armário, 0-2 s, 14-16 s, 28-34 s): cabides com formas de pílula/balão coloridos, não leem como roupa. Desenhar camisa/vestido nos cabides.
4. Bolinhas de naftalina: 4 círculos brancos alinhados na prateleira alta do armário, sem sombra nem prateleira legível a 1 s; no 'sólido>gás' (14-16 s) há 4 pontos sobre a tábua sem sombra. Dar sombra de contato e leve volume.
5. Pipo-milho/pipoca: no 0 s, 4 s, 10 s e 16-34 s fica na quina do braço da poltrona, sem sombra de contato visível; em 14 s está sobre o braço mas por cima da estante, sem elo com a cena. Sombra no braço.
6. Objeto rosa com vapor no tapete (todas as cenas) não é identificável (sabonete? bolo?) e não tem relação com a fala. Remover ou trocar por objeto da fala.
7. Relógio e quadros (0-2 s): sem sombra na parede (já apontado pelo Gemini); quadro 0 tem o texto "SÓ ELA NÃO SENTE" por cima do relógio, atrapalha a leitura do gancho. Subir o texto ou descer o relógio, e dar sombra leve.
8. Gato: cortado na borda esquerda em ~26 s e sem papel nas cenas centrais; fita de cheiro cobre o rosto da vó em 28 s. Ajustar enquadramento.
Livro "se desmanchando" (~10 s): flutua ao lado da estante; ancorar na prateleira ou mostrar caindo com intenção.
Mixagem: -15,2 LUFS, aceitável; subir ~1 dB a trilha em "você pequeno" (~26 s) como sugerido pelo Gemini é opcional.
Checagem 8 (posição impossível): nada fora de escala/lugar; porta, janela, armário e estante no chão/parede. Fundo conversa com a fala em todas as cenas.

## RECONFERÊNCIA (rodada de correção, sheet nova qa_sheet_pt.jpg; master -14,3 LUFS, pico -1,0 dBFS)
1. CORRIGIDO (26,0 s, 27,2 s, 28,7 s): neto em pé no tapete ao lado da poltrona, com sombra; nada entra no armário.
2. CORRIGIDO (22,7 s): bolo flutuante removido; o bolo está só na mesa de centro.
3. CORRIGIDO (0,2 s, 3,2 s, 13,7 s, 15,2 s, 27,2 s): cabides com camisas, vestido e casaco legíveis.
4. CORRIGIDO (13,7 s, 15,2 s, 10,7-12,2 s): naftalina em pratinho na prateleira com sombra de contato; livro apoiado na tábua, inclinado, com sombra e farelo; relógio e quadros com sombra leve de parede (0,2 s).
5. CORRIGIDO (3,2 s, 9,2 s, 16,7 s): sombra de contato maior na Pipo (sombra_larg 1,5; no braço escuro é discreta, mas presente); objeto rosa (pantufa) removido de todas as cenas.
6. CORRIGIDO (0,2 s): relógio movido para o canto direito e texto reduzido/deslocado, sem cobrir; gato em x=290 aos 24-26 s (sem corte); fita de cheiro aos 27,2 s sobe para a esquerda do coração, longe do rosto da vó.
7. CORRIGIDO: -15,1 para -14,3 LUFS (+0,9 dB, volume+limiter), pico -1,0 dBFS.
Validador: m.valida() agora acusa texto cobrindo relógio de parede e bicho cortado na borda (achados 6 e 8 repetidos viram checagem).
