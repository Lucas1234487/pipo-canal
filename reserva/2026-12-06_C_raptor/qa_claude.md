# QA-Claude, C 2026-12-06 (c-tela-raptor), 720x1280, 16,9 s
VEREDITO: APROVA (após correção; ver reconferência)

Quadros em resolução cheia vistos: 0,1,3,4,5,6,7,8,9,10,12,13,14,15,16 s.
Piso/fatos/ângulo: gancho.py A2 PASSA; 57 palavras; 3 fatos com 2 fontes e fala conservadora ("uns quinze", "bem maior"); bicho próprio, sem obra protegida; foto_real false; angulo novo vs 05/12_C.

Checklist visual:
1. Flutuar: NÃO de fato. Bicho, Pipo, rapaz, balança e banco têm sombra de contato. A régua (5-6 s) está em pé no chão atrás da Pipo, apoiada (o Gemini errou). Só a geladeira/armário têm sombra mais difusa, aceitável.
2. Fundos: uma cozinha só, liga com a fala. OK.
3. Personagem sem papel: o rapaz some de 3 s a 14 s, mas o roteiro previa (susto, some, volta no fecho de loop). Aceito.
4. Bloco de texto: "DEINONYCHUS" é um rótulo pequeno num desenho preso na geladeira, não um cartaz-bloco. OK. O "pôster anatômico fora de lugar" do Gemini é este desenho, e está no lugar (geladeira com pino).
5. Profundidade: chão xadrez, sombra e rodapé dão camadas. MAS ~30% inferior do quadro é faixa marrom vazia (zona da legenda) em todas as cenas = vazio morto.
8. Escala/posição: peru da ceia e bicho na mesma altura, ok.
9. Plot semeado no 0 s: sim (sombra + "NÃO ERA GIGANTE").
11. Ângulo único: ok.

PROBLEMAS PARA CORRIGIR
A) 7-11 s: o "primo grande" do desenho (verde, pescoço longo, de quatro) parece sauropode/Nessie, não um raptor maior; contradiz "primo americano bem maior". Redesenhar: mesmo bicho emplumado/garra, 3x maior, ao lado do pequeno, ainda silhueta genérica.
B) ESTILO (item 10): meta.json diz "maquete", mas a execução é vetor flat padrão (sem tilt-shift, textura, brinquedo/diorama; só desfoque no fundo). A razão do estilo (escala como piada) não se vê. Aplicar tilt-shift e textura de maquete nos objetos, ou corrigir meta.estilo/estilo_motivo para o que foi feito.
C) 0-3 s e 14-17 s: Pipo flutua no balcão em pé sem sombra própria (quadro 0). Colocar sombra de contato no balcão.
D) Duração 16,9 s fica abaixo do piso 20 s do C (08_HISTORIAS §24), mas dentro do alvo do gancho.py (18-26 s, E4). Aceitável; não alongar com enrolação.

Gemini 7/10 conferido: acertou a faixa vazia e o primo; errou régua flutuando e "pôster fora de lugar".

## RECONFERÊNCIA (Diretor, 06/12, após 1 rodada de correção)
VEREDITO: APROVA. Maquete agora com tilt-shift/brilho; faixa marrom removida; Pipo com tampo e sombra. Resíduo: o "primo" no cartaz da geladeira ainda lembra um bicho aquático (pequeno, 1 s); registrado como lição.
