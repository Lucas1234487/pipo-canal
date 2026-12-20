# Juiz do roteiro: 2026-12-21_C "Mito ou verdade? ep. 1: o verão e a distância do Sol" (rubrica de 8 itens, docs/sistema/roteiro/juiz.md)

Aplicado pelo próprio roteirista (sem agente separado; "modo cego" = só roteiro.json + núcleo + espinha_20s + vetos do cartão myth-busting, sem reler o aval), sobre o roteiro.json MESTRE EM PORTUGUÊS. Tempos estimados a ~2,75 palavras/s (Antonio +4%), lead 0,15 e as pausas do roteiro: 62 palavras, ~23,6 s.

## 1ª passada
1. Arregala no 1º segundo? **SIM**: quadro 0 = o tio vermelho e suando na cadeira de praia, apontando um sol enorme e baixo logo acima do guarda-sol (a teoria dele desenhada no céu), rosto com emoção, entendível no mudo; carimbo "MITO?" no canto. 1ª fala "Seu tio jura: no verão, a Terra chega mais perto do Sol." (12 palavras, "seu", afirma o mito, sem número, saudação ou "você sabia"). Tema que a pessoa já repete (AN11: ~metade de 3.256 entrevistados acredita, fatos.md F1).
2. Esse é você? **SIM**: pra_quem_manda = o tio que jura no churrasco/na praia que é verão porque a Terra está perto do Sol; a 1ª fala aponta para ele ("Seu tio jura").
3. Tem virada? **SIM**: pico até 10 s (fala 4, ~8,5 s: a bola-Terra corre para o Sol e o sol incha no céu); mito construído com 3 provas (a areia quente, a órbita oval, janeiro mais perto, as duas últimas VERDADEIRAS) e "Ponto pro tio." até ~12,4 s (~52%); quebra seca "Só que, nesse janeiro, Nova York está no inverno." O fato chega pela história do tio na praia (AN9). A Pipo tem a história paralela do arco 3 (mede o pintinho que cresce a cada plano; `arco_pipo` 1/3 gravado) e estoura na fala 6, com a fita marcando a altura nova.
4. Ninguém desliza no meio? **NÃO**: "E a areia pega fogo." entra por "e" (teste D1: beat de "and then"); não responde à fala 1 nem abre a próxima, só ilustra.
5. Paga e fecha em loop, com assinatura? **SIM**: paga "então o que faz o verão" (a distância muda uns 3%; é a inclinação, o Sol bate mais de frente aqui); loop "Mesmo assim, todo dezembro," -> "Seu tio jura: ..."; último quadro = enquadramento do quadro 0; assinatura pula + pisca + estouro; cartão F7 "SEGUNDA: RAIO NÃO CAI DUAS VEZES NO MESMO LUGAR?" sem verbo de pedido.
6. Fato com fonte? **SIM**: fatos.md F2-F6 com 2+ fontes cada (NASA Space Place, PopSci, Cal Academy, Correio Braziliense). "Uns três por cento" (CA, CB); "Nova York no inverno" (NASA, CA, CB); "mais de frente" (CA, CB, NASA). 23,5° só na descrição (PS, CB). Sem dia de periélio.
7. O título cumpre? **SIM**: "Mito ou verdade? Verão é a Terra perto do Sol" (45 caracteres), escrito antes da fala; a fala responde (mito, e diz o que é).
8. Regra dura limpa? **SIM** (depois do gancho.py): a 1ª versão da fala 8 começava com "Manda a inclinação", que o kit/gancho.py lê como verbo de pedido ("manda") e reprovou; trocado por "É a inclinação: ..." antes do juiz. Pipo não fala; pintinho nunca em sofrimento; sem veto do cartão (não é mito de saúde, não abre com número); sem tema proibido; sem frase de IA.

## Revisão (a única permitida)
Item 4: fala 2 "E a areia pega fogo." -> "Prova: a areia pega fogo." (EN "Proof? The sand's on fire."). Agora a fala 2 responde à 1 (a prova do que o tio jura) e pede a próxima (mais provas). Nenhuma outra fala mudou; continua com 62 palavras.

## 2ª passada
4. **SIM**: 1 afirma -> 2 prova (pele) -> 3 prova (órbita) -> 4 prova (janeiro) -> 5 concede -> 6 "só que" -> 7 então não é a distância -> 8 então é o quê: a inclinação -> 9 mesmo assim (emenda). O último quinto (inclinação + loop + Pipo sob a asa) paga a lacuna e faria falta. Itens 1-3 e 5-8 sem mudança: **SIM**.

**Resultado: APROVADO.** `python3 kit/gancho.py fila/2026-12-21_C` = 0 (avisos: abertura sem palavra de contradição, porque o C abre afirmando o mito; sem decupagem.json e sem cenas.json, das próximas passadas). `python3 kit/story_loop.py fila/2026-12-21_C` = 0.

Riscos para a decupagem: (a) o sol da praia é desenho fixo do fundo_praia (circ 800,300): o "sol enorme e baixo" do quadro 0 e o inchaço da fala 4 pedem um sol extra por cima (adereço, não cenário novo); (b) o globo de neve e a neve caindo são adereços novos pequenos; (c) o pintinho = bicho galinha com escala crescendo por plano (~0,06 -> um pouco acima da Pipo, 0,244); (d) a fita métrica: há fita_magica em kit2d/cozinha_c.py para reaproveitar; (e) dois textos nos últimos ~1,5 s (pergunta de rever + cartão F7): pergunta embaixo fora do centro, cartão no canto de cima, carimbo da série no mesmo canto de sempre.
