# Protótipo: 6,6 segundos com texto longo (26/12/2026)

Teste visual do achado do estudo (`docs/diretor/modelo_receita/TRES_MODELOS.md`): vídeo de até 7 s com mais de 25 palavras na tela. Sem fala, em laço: o menino entra no quarto, esquece, volta para o corredor, lembra e entra de novo.

**v2 (26/12, 11h12), pedido do Lucas:** texto mais para cima, mais objetos embaixo e nada óbvio, para a pessoa querer achar o que acontece. Escondido na cena: o recado na parede diz o que ele foi buscar; a Pipo está entre os bichos da prateleira cortando bonequinhos de papel e congela quando ele olha; a noite inteira passa na janela e no relógio; o retrato segue ele com os olhos; o gato só acorda quando ele sai. Ele gostou do formato sem narrador. **v3 (11h21):** a tesoura voltou para o balão, porque sem ela a frase "pegar uma coisa" ficava solta.

 **Não é decisão de formato; o Lucas ainda vai dizer o que acha.**

- Texto: 35 palavras, em primeira pessoa. **v4 (11h47):** o fim virou "até esqueço quem eu sou", pedido do Lucas.
- Antes de publicar: conferir a explicação (passar pela porta e esquecer) com fonte e pôr na legenda.
- Refazer: `som.py` e `filme.py video saida.mkv` (temporários em /tmp/p7), depois juntar com a marca animada dentro da moldura do corredor (150 px em x=69, y=521, só os 1,95 s iniciais e o último quadro parado).

## Fato conferido (26/12)
- Radvansky, 2011: gente esquece mais depois de passar por uma porta do que andando a mesma distância no mesmo cômodo (British Psychological Society, resumo do estudo). Voltar ao cômodo de antes **não** trouxe a lembrança de volta.
- McFadyen, 2021 (BMC Psychology 9:41): repetiu com cuidado e só achou o efeito quando a memória já estava cheia.
- Na legenda: "um estudo achou, outro só achou com a cabeça cheia". **Não dizer** que voltar ajuda a lembrar: na animação isso é piada do laço.
