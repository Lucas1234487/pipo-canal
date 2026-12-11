VEREDITO: CORRIGE
QA-Claude 11/12, EN e PT. REGRA DURA: nada (fatos F1-F4 sustentados, sem obra protegida, sem foto, gancho.py PASSA, parte automática aprovada nos 2 idiomas).
CORRIGE (o espectador vê, EN e PT):
1. T11, 17,9-21,3 s: a escala inverte. O tio, na frente e no centro, fica ~15% menor que a tia, que está no fundo, na lareira; ela vira gigante e ele "encolhe" justo no fecho que pede para rever. Correção: só no T11, tio = escala da tia da frente no T1 (~+11%) e tia = 0,9 dessa (a do tio no fundo no T1). Hoje gen_cenas.py l.23 fixa tio = 0,9*tia no vídeo todo.
2. T11, ~18,9-21,3 s: o balão "Zzz" tapa a testa/cabelo da tia. Mover para o lado direito da cabeça (tela x ~0,36, y ~0,40, como no T6).
GOSTO / não trava:
- Pílula "NOT IN BRAZIL / NO BRASIL, NÃO" não está no quadro 0 (aparece até 0,2-0,4 s). Se refizer, já deixar no quadro 0 (A2).
- T9-T11: o presente na mão do tio quase não mostra as mãos segurando.
- Gemini (3.8-flash) 5,2/10: áudio EN e pouco corte de plano. Nada a consertar nesta rodada.
Checklist: sem flutuação (há sombra de contato); fundo único coerente (festa na sala, verão); sem bloco com palavra; profundidade ok; virada semeada no quadro 0 (tio cochilando); título cumprido; legenda fora de rosto e Pipo, e separada das pílulas nos quadros vistos (os avisos do gancho.py não se confirmam).
PT: folha e quadros de 0 s e 17,3 s conferem com a EN; falas dentro do tempo da cena; pronúncia PT sem suspeitas (EN: só "the" ouvido como "a").
Não conferido: som de ouvido (movimento x efeito), só níveis e relatório de pronúncia.

## Rodada de correção (Diretor, 11/12)
Itens 1 e 2 corrigidos em gen_cenas.py (escalas e Zzz), render EN/PT refeito, qa_check aprovado, quadro conferido pelo Diretor. Liberado para a fila.
VEREDITO: APROVA
