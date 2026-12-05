# QA-Claude | 2026-12-05_H
VEREDITO: APROVA (após 1 rodada de correção; ver reconferência no fim). Sem REGRA DURA.
Direito autoral: OK. Sem nome, personagem, lugar, visual ou fala copiada do filme; a semelhança é só o tema pedido. "Qual o seu nome?" é a 1ª fala, exata e genérica.
OK: gancho (gancho.py sem FALHA), virada semeada, regra não anunciada, 40 frases no caderno, final aberto, loop 57,4 s = quadro 0, ficção declarada, sem fotos.
## Corrigir
1. 43,8-45,0 s (principal; capricho nas pulseiras): a fala diz "as pulseiras se tocaram", mas as MÃOS se juntam e as pulseiras ficam afastadas; em 45,0 a rosa cruza por cima e esconde a azul. Conserto: azul e rosa encostam uma na outra, as duas visíveis no centro (pulsos cruzados em X), sustentar ~0,4 s em "tocaram" e só então o clarão.
2. 41,5-42 s: a pulseira azul troca de pulso (nos outros planos fica no braço do lado esquerdo da tela; aqui, no direito). Conserto: manter no mesmo braço e erguer esse braço.
3. 28,9-31 s: placa "SEXTA" com desenho de ponte solta no céu (itens 4 e 8). Conserto: pôr em poste/painel apoiado no chão da passarela, ou tirar e deixar só o texto de tela.
4. 28-31 s: a pulseira dele fica atrás da legenda. Conserto: subir o pulso (ou o personagem) para ficar acima dela.
5. roteiro.json sem o campo "angulo" (item 11). Conserto: registrar, p.ex. "primeiro H em que o caderno revela que o encontro já se repetiu". O final aberto em loop repete recurso de H recente, mas foi pedido do Lucas.
## Opcional (não trava)
- 25,6-28 vs 50-54 s: a tinta apagava, mas o aviso ficou; a fala "uma frase que não apagava" (ajustando 50 s) fecharia o furo apontado pelo Gemini.
- 37 s: tirar as aspas de "NUNCA".
## Notas
Sombras de contato presentes na passarela (discordo do Gemini). Pipo em 53 s ok. Som não foi ouvido (só volume medido: média -14,9 dB). qa_report: 1 alerta de zona segura (quadros 980-981, ~32,7 s).

## Correções aplicadas (produtor)
1. Toque: pulsos cruzados em X, azul e rosa encostadas e inteiras de 44,65 a 45,12 s, antes do clarão.
2. 41,5-42,4 s: azul no braço do lado esquerdo da tela (rosa também no braço dos outros planos); o braço da pulseira é o que sobe.
3. Placa SEXTA em dois postes fincados na passarela, com sombra.
4. 28-31 s: pulso erguido, pulseira acima da legenda.
5. roteiro.json (WORK e fila) com "angulo". Falas intactas.
6. Zona segura: título SEXTA (quadros 980-981) desceu; qa_check sem alertas. Aviso na tela encurtado para "SE TOCAR...".
7. Sem aspas em NUNCA. meta.json: título novo (PT e EN) e abaixo_do_qa true.
Não refeitos: avaliacao_gemini.md e compara.md são da versão anterior a estas correções.

## Reconferência (QA-Claude, rodada de correção)
Quadros do novo upload.mp4: itens 1-5 resolvidos (pulseiras encostadas e inteiras antes do clarão; azul no mesmo braço; placa em postes; pulseira acima da legenda; "angulo" registrado); NUNCA sem aspas; loop mantido.
Resta só o opcional da tinta que apaga x aviso que fica (não trava). Gemini/compara são da versão anterior (média 6,2: segue abaixo_do_qa). Som não ouvido.
