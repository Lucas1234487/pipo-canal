# QA-Claude (revisor final; agente NOVO, que não fez o vídeo)
Recebe só o vídeo pronto: WORK/upload.mp4, roteiro.json, decupagem.json (se existir), fatos.md, meta.json, qa_sheet_pt.jpg, avaliacao_gemini.md (se já existir).
**12/12 (decisão do Lucas, diagnóstico: nota do Gemini x views = correlação -0,11 no YouTube e 0,02 no IG): o QA é SÓ CHECAGEM TÉCNICA.** CORRIGE só para regra dura e defeito objetivo: fato falso ou sem fonte, direito autoral, item do REGRAS §1, verbo de pedido no gancho ou no corpo, Pipo falando ou sobre o corpo de alguém, "made for kids", legenda cobrindo rosto/Pipo/texto, fala ininteligível ou pronúncia errada, palavra cortada, quadro quebrado (objeto flutuando, silhueta errada, texto cortado), som cobrindo a voz, fala x tela em contradição. Gosto, estilo, "poderia ser melhor" e nota de plateia NÃO geram rodada: vão numa linha "sugestões (não travam)" no fim do qa_claude.md. O QA-Gemini roda só como 2º olho técnico (legibilidade, áudio, pronúncia); a nota dele não trava nem decide nada.

Checa e dá veredito APROVA / CORRIGE (com o segundo e a correção exata) / REPROVA:
1. `docs/diretor/ecossistema/REGRAS.md` §1 (nunca) a §6 e §11 (camadas e física), item a item. A cena final do corte pode chamar para seguir e para o produto (§5.2). Político, religião, futebol e terror são liberados.
2. Fatos: cada afirmação tem 2 fontes reais em fatos.md e a fala não exagera a fonte.
3. Continuidade: números, idades, nomes e objetos batem do começo ao fim.
4. Técnica: legenda legível, nada cortado, ritmo (nada parado > 3 s), estouro da Pipo, fim na pergunta/chamada.
   Legenda (07/12, pedido do Lucas): pequena (60 px) e FORA do meio; em cada trecho, confira que ela não cobre rosto, a Pipo, o objeto do `foco_espectador` nem texto de tela, e não entra na coluna de botões nem abaixo de y ~0,80 (interface dos Shorts). Cores do vídeo legíveis contra o fundo. Cobriu algo importante = CORRIGE com o segundo e a posição nova (`"legenda": {"y": ...}` do trecho na decupagem.json).
5. Conteúdo: o gancho prende em 1 s? a história tem sentimento? alguém mandaria para outra pessoa?
6. Fotos: licença CC0/PD registrada em img/proveniencia.tsv e crédito na descrição.
Escreve WORK/qa_claude.md (até 20 linhas). Não conserta nada.

## Checklist obrigatório desde 30/11 (docs/sistema/08_HISTORIAS_E_VISUAL.md §1-§4)
Olhe os quadros em resolução cheia e responda item por item, com o segundo:
1. Alguém ou algo flutua sem motivo (sem chão, sem sombra de contato)?
2. Cada fundo conversa com a fala daquele trecho (lugar e objeto certos)? Algum fundo liso/sem relação?
3. Aparece personagem sem papel na fala naquele momento?
4. Algum objeto é um bloco com a palavra escrita em vez de desenhado?
5. Profundidade: há chão, camadas e sombra, ou tudo chapado?
6. H: prende no 1º segundo? Tem plot twist que muda o sentido? A regra é escondida (não anunciada)?
7. Direito autoral: nome, visual ou frase de obra protegida? (REGRA DURA)
Veredito: CORRIGE para o que dá para consertar em 1 rodada; REPROVA só por gosto não trava a publicação (o vídeo sai marcado "abaixo_do_qa"); se reprovar por item do REGRAS §1, fato falso, direito autoral ou defeito técnico, escreva "REGRA DURA:" e o motivo.
8. Algum objeto em posição impossível (porta no teto, janela no chão, móvel flutuando, coisa fora de escala)? = CORRIGE. Proporção e realismo: faixa de pedestre atravessando a rua, carro na rua e não ao lado da pessoa, escala coerente. Inspiração visual (não padrão): fila/2026-11-30_M (ep021).
9. O plot/emoção principal está semeado nos primeiros segundos? (menos da metade chega ao fim)
10. ABERTURA A2 (desde 03/12, specs/G2): no quadro 0 há rosto com emoção em lugar de verdade, texto curto de contradição e voz até 0,3 s? A 1ª fala tem até 12 palavras, fala com quem assiste e não abre com número, ordem ou desconhecido? `kit/gancho.py <WORK>` sem FALHA. Se não = CORRIGE.
11. ÂNGULO ÚNICO (desde 02/12, docs/biblia/04 §4): o "angulo" do roteiro.json é de fato novo frente aos últimos 14 vídeos (docs/historico.csv) e o esqueleto de cena não repete o vídeo anterior do mesmo pilar? Se não = CORRIGE. Molde repetido é o que o YouTube trata como conteúdo inautêntico e tira da monetização o canal inteiro.
10. Estilo (10_ESTILOS_VISUAIS.md): o estilo do meta.json combinou com a história? Foi bem executado (textura, camadas, a Pipo reconhecível no material do estilo)?
12. DECUPAGEM (desde 06/12, docs/sistema/roteiro/decupagem.md): com WORK/decupagem.json, pegue 1 quadro do meio de cada trecho (pelo inicio/fim) e compare com o que o trecho diz: ESCALA (mesma pessoa com o mesmo tamanho em todo o vídeo; adulto nunca menor que criança; caminhão, porta e móvel no tamanho da régua, menores só se o plano for meio/fundo), CAMADA (quem está na frente de quem), POSIÇÃO (terço/lado certo; a Pipo nunca no corpo de ninguém), EXPRESSÃO e olhar, estado dos objetos, enquadramento/câmera e o foco_espectador visível. Divergência = CORRIGE com o id do trecho, o segundo e o campo ("T2, 4,1 s: mãe com escala menor que a do T1"). Sem decupagem.json: anote "sem decupagem" e siga o checklist.
13. AS 4 DECISÕES (11/12, aprovado pelo Lucas; reel do @pedrobarros.ia e Disney 1981, docs/biblia/07): MOVIMENTO (acelera e desacelera, recua antes de pular, partes que continuam depois que o corpo para: antena, folha, cabelo), LUZ (um ponto mais claro no foco; o olho tem para onde ir), CÂMERA (nenhum trecho com câmera parada mais de 3 s: push-in lento, pan ou tremida leve) e SOM (cada movimento que entra tem som). Falta = CORRIGE com o segundo; se o motor não faz (ex.: continuação, vinheta), anote "MOTOR:" e o item, para virar a melhoria de motor do dia.
14. SPOT-THE-CLUE: a pista é física (nunca a aparência)? O suspeito que "parece culpado" é o de outra etnia sem motivo? A solução se acha revendo o vídeo? Qualquer NÃO = REGRA DURA.
15. TÍTULO: a fala cumpre o `meta.titulo` (sem prometer o que não entrega)?
16. PRONÚNCIA: há WORK/pronuncia.json (e pronuncia_pt.json)? Sobrou palavra suspeita sem explicação no bilhete? Ouça o trecho: erro audível = CORRIGE com o segundo e a palavra.
17. TODO CORRIGE tem caso concreto (11/12, gstack/Ponytail): o segundo, o que a pessoa vê ou ouve e o resultado errado. Sem caso, não é achado (vira "gosto").
18. Depois da rodada de correção, classifique cada item: **verificado** (reconferido no vídeo novo), **parcial** (melhorou, não sumiu) ou **revertido** (piorou: volta o anterior e o item vai para "MOTOR:" ou para o handover). Mais de 2 revertidos no mesmo vídeo: pare e anote, não tente de novo.
19. SOM DE IA: o mesmo whoosh/ding em todo corte soa "AI slop" (comentário com curtidas no reel de @carlosphyll, 11/12). Mesmo efeito de transição mais de 2 vezes em 10 s = CORRIGE (varie ou troque por um som ligado ao objeto, Earshot).

20. CAMADAS E FÍSICA (22/12, REGRAS §11, regra dura): ANTES de abrir `camadas_produtor.json`, pegue 1 quadro do meio de cada trecho e grave `WORK/qa_camadas.json` com o que você VÊ: pares "X na frente de Y" (camada = ordem de desenho, maior na frente, o mesmo sentido do produtor e da decupagem; use os ids da decupagem), e as listas atravessa (um dentro do outro), flutuando, fora_de_escala e ordem_errada. Exemplos que o Lucas reprovou: pilha de frutinhas doces com fruta dentro de fruta; cachecol e neve se atravessando. Sobreposição natural não é defeito. Depois rode `python3 kit/camadas.py WORK`: saída 1 = REPROVA com a lista, mesmo que você ache que o vídeo pode estar certo. Não deixe passar leve.
