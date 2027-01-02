# Bíblia dos personagens fixos (aposta 1, janeiro de 2027)

Série de shorts com 3 personagens fixos próprios: Dona Celma (síndica do coque), Brito (cobrador da pochete) e Jurema (padeira da nuvem). Aprovada pelo Lucas em 01/01/2027 junto com o calendário (`docs/diretor/CALENDARIO_2027-01.md`; pedido literal em `docs/diretor/pedidos_lucas/2027-01-01_calendario_janeiro.md`). Em 02/01/2027 o Lucas aprovou empurrar o calendário 8 dias (`docs/diretor/pedidos_lucas/2027-01-02_lote_calendario.md`): os 12 episódios saem de 12 a 23/01 e a decisão da aposta 1 é em 26/01; as datas abaixo já estão corrigidas (no texto copiado do roteirista, só as datas mudaram). Base: `pesquisa/20_sintese.md` §4, aposta 1 (fora do repo, na pasta de pesquisa do Diretor). Cartão do formato: `sistema/roteiro/cartoes/personagem-fixo.md`.

Vale REGRAS.md em tudo. Esta bíblia só fixa o que é da série.

## 1. Regras da série (o que nunca muda)

1. Cada episódio fecha sozinho: pergunta no começo, resposta (o fato) no fim. O que fica aberto é quem é o personagem (a "ponta"), nunca o que aconteceu no episódio. Nada de "parte 2".
2. O fato verdadeiro é a resposta do mistério (REGRAS §2.2), com 2 fontes no `fatos.md` (REGRAS §4.6). A ficção é declarada: a legenda termina com "Personagens fictícios. O fato é real." (REGRAS §1.2).
3. Narrador em 1ª pessoa, adulto, fixo por personagem. Os personagens-título quase não falam: Dona Celma e Jurema no máximo 3 palavras por episódio; Brito frases curtas.
4. Tom adulto (REGRAS §1.5, §2.3): humor seco, nada de voz fininha, cor de desenho infantil ou moral de fábula.
5. Pipo pequena ao fundo em todo episódio (REGRAS §6.2), no mundo da cena (§4.18), nunca fala nem resolve nada. Tum-pim no 1º segundo e quando ela aparece ou reage (§6.4); marca Eco no comecinho (§6.6). Pipo nunca na capa.
6. Tempo: 0 a 1 s tum-pim + Eco; 0 a 4 s pergunta; 4 a 5 s virada; 5 a ~40 s investigação; ~40 a 48 s resposta com o fato; últimos 3 a 5 s ponta. Duração 45 a 55 s.
7. Sem cena final (short próprio, REGRAS §3.4 e §5.6): o fecho é a ponta, e o último quadro emenda no 1º (loop suave, campo `loop` do roteiro.json). Sem verbo de pedido em fala ou tela (a pergunta ABC vai na legenda).
8. Nome do personagem no título e na tela desde o 1º episódio. Mesma hora de postagem todo dia (vaga T1).
9. Português em tudo; nenhum vídeo ou texto em inglês nos dias de teste. A faixa de áudio EN do YouTube segue a REGRAS §2.1.
10. Fogo, gás e raio: só o perigo explicado, nunca o passo a passo (C1, C2, J3, C4).
11. Nomes inventados (Celma, Brito, Jurema, Caio, Luana, Dudu, Padaria Pão de Ouro, Condomínio Jardim das Acácias, linha 7): o portão confere se algum bate com perfil, marca ou pessoa real antes de publicar (REGRAS §1.3 e §1.4). Nada de Wesley, cuia, escola, olho amarelo ou sorriso gigante (não copiar a referência).
12. Direção de arte (REGRAS §4.22): a ficha visual abaixo é a direção escolhida da série; o motivo escrito para reusar a cara entre episódios é ser série de personagem fixo (a âncora visual é o que se testa). Antes do 1º render de cada personagem, 1 quadro parado no tamanho do celular vai ao Lucas (C1 até 11/01, B1 até 12/01, J1 até 13/01; datas de 02/01, depois do calendário +8 dias). Cenário novo de cada episódio segue a Biblioteca de lugares (1 lugar novo por semana; a série fixa 3 lugares: prédio, ônibus 7, padaria).
13. Camadas e física pela REGRAS §11, com os números de camada de cada ficha. O produtor grava `camadas_produtor.json`; o QA grava o dele sem abrir o do produtor.

## 2. Vozes (kit/idioma.py VOZES pt, +8 de velocidade, REGRAS §9.2)

| narrador | personagem | voz | ajuste |
|---|---|---|---|
| Caio, 24, morador do 203 | Dona Celma | pt-BR-AntonioNeural | rate +8%, pitch -2Hz (voz padrão) |
| Luana, 22, estudante de enfermagem | Brito | pt-BR-FranciscaNeural | rate +8% |
| Dudu, 19, caixa novo | Jurema | pt-BR-AntonioNeural | rate +10%, pitch +2Hz (mais jovem; só há 1 voz masculina PT no motor) |

A voz de cada narrador não muda nos 4 episódios. Fala dos personagens-título: mesma voz do narrador com pitch deslocado (Celma +3Hz, Brito -4Hz, Jurema +1Hz), ou só na tela.

## 3. Fichas visuais (resumo para o produtor)

| | Dona Celma | Brito | Jurema |
|---|---|---|---|
| traço absurdo fixo | coque grisalho-lilás, círculo de 1,3x a altura da cabeça até o ombro, com um objeto espetado que muda por episódio; passa de lado nas portas | pochete amarela do tamanho de mala de bordo, do umbigo ao joelho, que nunca acaba | nuvem de farinha na altura das canelas, sempre; pegadas brancas; nunca se vê o pé |
| silhueta (legível em preto chapado) | baixa (1,55 m), corpo em pera | magro e alto (1,85 m), curvado, braços compridos | alta e larga (1,75 m), ombros largos, touca de chef amassada |
| cores | coque #B9A7C9, contorno #6E5A80; pele #C68E62; cardigã #D9A23B; saia #4A4A52; chinelo azul-marinho; óculos #C0392B na corrente | pochete #F2C230, zíper prata, faixa preta; camisa #8FB7D9; calça #1F2F4A; pele #6B4430; bigode grisalho; boné azul-marinho com "7" amarelo | nuvem #F4EFE6, sombra #D9CFC0; avental #A8432F; camiseta branca; pele #9C6B4E; cabelo preto preso; farinha nas bochechas |
| roupa fixa | cardigã abotoado até em cima; prancheta transparente debaixo do braço | uniforme; crachá "BRITO · desde 1979"; caneta atrás da orelha | avental com bolso; pano de prato xadrez no ombro |
| expressão | séria, sobrancelha levantada, nunca sorri de boca aberta | calma total, olhos meio fechados, fala baixa | sorriso de canto, olhar de quem sabe demais |
| camadas | coque = mesma camada da cabeça; objeto espetado +1 acima do coque, sem atravessar; na porta ela gira, o coque nunca atravessa o batente | braço na pochete: pochete NA FRENTE do braço (camada maior), boca do zíper recorte escuro, braço nunca sai do outro lado; catraca na frente da perna | nuvem na frente das pernas e atrás do balcão; farinha não atravessa o vidro da vitrine; pegadas = decalque na camada do chão, sem sombra |
| lugar fixo | Condomínio Jardim das Acácias (4 andares, sem elevador): escada, corredor do 2º, hall com quadro de avisos, portaria | ônibus da linha 7 (Vila Esperança x Terminal), 6h10: catraca, corredor, janela com amanhecer, ponto final | Padaria Pão de Ouro, 5h: balcão, vitrine, forno a lenha, calçada |
| Pipo | adesivo minúsculo na prancheta ou vasinho no parapeito do hall | chaveirinho no zíper da pochete ou adesivo no vidro do fundo | saquinho de pipoca na prateleira de cima ou ímã na geladeira |
| segredo (nunca dito) | mora no apartamento sem número do térreo; sabe dos problemas antes; o que tira do coque é sempre o que vai precisar; aviso assinado por ela em 1974 | crachá "desde 1979" e parece ter 40; nunca desce do ônibus | pão pronto às 4h50 e ninguém a viu chegar; idêntica à foto de 1962; pegadas vão até o forno e não voltam |

## 4. Capas (aposta 2 dentro da aposta 1)

Palavra gigante em grotesca pesada, no máximo 5 palavras, rosto do personagem com a âncora visual ocupando 1/3 do quadro e a cena estranha já visível. Capa A = aviso/ordem; B = como a casa faz hoje. Semana 1 (12 a 18/01): A no Instagram, B no YouTube; semana 2 (19 a 23/01): invertido. As capas estão na tabela do §5 de cada episódio e no §4 da fonte, copiadas abaixo.

## 5. Personagens e episódios (texto do roteirista, 01/01/2027, copiado sem mudança de conteúdo)

#### 2. Os personagens

#### 2.1 Dona Celma, a síndica do coque

- **Lugar fixo:** Condomínio Jardim das Acácias, prédio de 4 andares sem elevador, interior de SP. Cenários que se repetem: escada, corredor do 2º andar, hall com quadro de avisos, portaria.
- **Traço absurdo e fixo:** um **coque grisalho-lilás enorme, quase da altura dela**, perfeitamente redondo, com coisas espetadas que mudam por episódio (lápis, chave, um leque, um guarda-chuva fechado). Ela passa de lado nas portas. Ninguém comenta.
- **Quem narra:** Caio, 24 anos, morador novo do 203, trabalha em casa. Ironia leve, um pouco medroso dela.
- **Formato do episódio:** chega uma **regra absurda no grupo do prédio** ("Síndica: regra nova."). Caio acha loucura, investiga, e no fim descobre que a regra tem um motivo real (o fato). Sempre um detalhe mostra que ela sabia **antes** de o problema acontecer.
- **Segredo (nunca dito):** ela mora no apartamento sem número do térreo, que não aparece na planta; sabe dos problemas antes deles; e o que ela tira do coque é sempre exatamente o que vai precisar.
- **O que o público vai teorizar:** o que tem dentro do coque; se ela é de verdade a síndica ou o próprio prédio; se ela vê o futuro; há quanto tempo ela é síndica (o quadro de avisos tem um aviso assinado por ela em 1974).
- **Ficha visual 2D:**
  - Silhueta: mulher baixa (1,55 m pela régua), corpo em forma de pera, o coque é um círculo perfeito de 1,3x a altura da cabeça até o ombro. Silhueta tem de ser legível em preto chapado.
  - Cores: coque #B9A7C9 (lilás acinzentado) com contorno #6E5A80; pele morena clara #C68E62; cardigã mostarda #D9A23B fixo; saia cinza-chumbo #4A4A52; chinelo de dedo azul-marinho; óculos de aro vermelho #C0392B pendurados numa corrente.
  - Roupa fixa: cardigã mostarda abotoado até em cima, prancheta de plástico transparente sempre debaixo do braço.
  - Expressão padrão: séria, sobrancelha levantada, nunca sorri de boca aberta. Fala curta.
  - Camadas: o coque é parte da cabeça (mesma camada); objetos espetados ficam 1 camada acima do coque, sem atravessar o outro lado. Ao passar por porta, ela gira o corpo; o coque nunca atravessa o batente.
  - Pipo: mora como adesivo minúsculo na prancheta dela, ou como vaso pequeno no parapeito do hall.

#### 2.2 Brito, o cobrador da pochete

- **Lugar fixo:** ônibus da linha 7 (Vila Esperança x Terminal), 6h10 da manhã, banco da catraca. Cenários: catraca, corredor do ônibus, janela com o amanhecer, ponto final.
- **Traço absurdo e fixo:** uma **pochete amarela gigante**, do tamanho de uma mala de bordo, presa na cintura, que **nunca acaba**. Ele tira dela exatamente o que o passageiro precisa. Nunca se vê o fundo.
- **Quem narra:** Luana, 22 anos, estudante de enfermagem, pega o 7 todo dia no mesmo banco. Cansada, esperta, desconfiada.
- **Formato do episódio:** um passageiro tem um problema ou uma pergunta; Brito, sem olhar, enfia o braço até o ombro na pochete e tira algo estranho. Luana não entende; no fim entende, e o objeto era a resposta (o fato).
- **Segredo:** o crachá dele diz "Cobrador desde 1979", mas ele parece ter 40 anos. Ninguém nunca o viu descer do ônibus; no ponto final ele continua sentado. Cobrador quase não existe mais e ele continua lá.
- **O que o público vai teorizar:** a idade real dele; se ele mora no ônibus; o que tem no fundo da pochete; se a linha 7 existe de verdade.
- **Ficha visual 2D:**
  - Silhueta: homem magro e alto (1,85 m), curvado sobre a catraca, braços compridos; a pochete é um retângulo amarelo de cantos arredondados que ocupa do umbigo até o joelho.
  - Cores: pochete #F2C230 com zíper prateado e faixa preta; camisa de uniforme azul-claro #8FB7D9 com listra azul-marinho no bolso; calça azul-marinho #1F2F4A; pele negra #6B4430; bigode grosso grisalho; boné azul-marinho com "7" bordado em amarelo.
  - Roupa fixa: uniforme, crachá plastificado no peito (legível: "BRITO · desde 1979"), caneta atrás da orelha.
  - Expressão padrão: calma total, olhos meio fechados, fala baixa e pausada.
  - Camadas: quando o braço entra na pochete, a pochete fica NA FRENTE do braço (camada maior) e a boca do zíper é um recorte escuro; o braço nunca aparece saindo do outro lado. A catraca fica na frente da perna dele.
  - Pipo: chaveirinho pendurado no zíper da pochete, ou adesivo pequeno no vidro do fundo do ônibus.

#### 2.3 Jurema, a padeira da nuvem

- **Lugar fixo:** Padaria Pão de Ouro, esquina de bairro, balcão com vitrine de vidro, forno a lenha no fundo, 5h da manhã. Cenários: balcão, vitrine, porta do forno, calçada.
- **Traço absurdo e fixo:** ela anda **sempre dentro de uma nuvem de farinha** que a acompanha, e deixa **pegadas brancas** por onde passa. Nunca se vê os pés dela, só a nuvem na altura das canelas.
- **Quem narra:** Dudu, 19 anos, novo ajudante de caixa no primeiro emprego. Falante, curioso, um pouco atrapalhado.
- **Formato do episódio:** Jurema faz ou proíbe algo esquisito na padaria; Dudu tenta entender; no fim descobre o motivo real (o fato), e sempre tem uma pegada branca num lugar impossível (no teto, na porta do forno por dentro).
- **Segredo:** a padaria abre às 5h, o pão está pronto às 4h50 e ninguém nunca a viu chegar. Nas fotos antigas da parede, a mulher no balcão em 1962 é idêntica a ela. E as pegadas vão até a porta do forno e não voltam.
- **O que o público vai teorizar:** se ela dorme no forno; se é feita de farinha; se é a mesma da foto de 1962; de onde vem a nuvem.
- **Ficha visual 2D:**
  - Silhueta: mulher alta e larga (1,75 m), ombros largos, braços fortes; touca branca alta, tipo chef, mas amassada; a nuvem é uma forma orgânica branca-creme na altura das canelas, sempre presente.
  - Cores: nuvem #F4EFE6 com sombra #D9CFC0; avental vermelho-tijolo #A8432F fixo; camiseta branca; pele parda #9C6B4E; cabelo preto preso, sobrancelhas grossas; bochechas sempre com farinha.
  - Roupa fixa: avental vermelho-tijolo com bolso, pano de prato xadrez no ombro.
  - Expressão padrão: sorriso de canto, olhar de quem sabe demais, fala pouco e manda muito.
  - Camadas: a nuvem fica NA FRENTE das pernas dela e ATRÁS do balcão; farinha não atravessa vidro da vitrine. Pegadas são decalques no chão (camada do chão), com sombra de contato zero.
  - Pipo: saquinho de pipoca pequeno na prateleira de cima, atrás do balcão, ou ímã na porta da geladeira da padaria.

### 3. Os episódios

Estrutura de tempo comum: 0,0 a 1,0 s tum-pim + marca Eco; 0 a 4 s pergunta; 4 a 5 s virada; 5 a ~40 s investigação; ~40 a 48 s resposta com o fato; últimos 3 a 5 s ponta sobre o personagem. Sem cena final da Pipo (é short próprio, REGRAS 3.4); fecho é a ponta.

---

### C1 · A síndica proibiu água (ter 12/01)

- **Capa A:** NÃO DEIXA NA JANELA
- **Capa B:** Garrafa d'água pode pegar fogo?
- **1º quadro (sem som):** celular em primeiro plano com notificação do grupo "Síndica: PROIBIDO garrafa de água na janela." Atrás, no parapeito do 203, uma garrafa PET cheia brilhando de sol, e um pontinho de luz numa almofada.
- **1ª frase (0 a 4 s):** "A síndica do meu prédio proibiu água."
- **Virada (4 a 5 s):** "E às duas da tarde a minha almofada começou a fumaçar."
- **Roteiro:**
  - 0 a 4 s · Caio lendo o grupo, revirando os olhos. "A síndica do meu prédio proibiu água."
  - 4 a 5 s · Corte seco: fio de fumaça subindo da almofada. "E às duas da tarde a minha almofada começou a fumaçar."
  - 5 a 12 s · Flashback de manhã: Dona Celma passa no corredor de lado, por causa do coque. "Essa é a Dona Celma. Síndica. O coque é assim mesmo, ninguém pergunta."
  - 12 a 20 s · Caio deixa a garrafa no parapeito de propósito. "Eu achei que era implicância. Deixei a garrafa lá. Por pirraça."
  - 20 a 28 s · Sol batendo na garrafa, raio de luz fino se juntando num ponto na almofada. "Só que garrafa cheia de água, no sol, vira lupa."
  - 28 a 38 s · Close no ponto de luz que escurece. "Ela junta a luz num ponto só. E esse ponto esquenta até queimar tecido."
  - 38 a 45 s · Caio joga a garrafa pra longe, abana a fumaça. "Bombeiros nos Estados Unidos queimaram papel com uma garrafinha dessas, só pra provar."
  - 45 a 52 s · Campainha. Dona Celma na porta, de lado, tira do coque um extintor pequeno. "A pergunta é: como ela sabia? Ela estava na porta antes de tocar a campainha."
- **Pipo:** adesivo minúsculo na prancheta de Dona Celma, visível no 5 a 12 s; vira o rosto para a câmera quando a fumaça sobe (tum-pim).
- **Fato:** garrafa transparente com água, no sol, funciona como lente e pode concentrar luz até queimar um assento; o Corpo de Bombeiros de Midwest City (Oklahoma) reproduziu o efeito queimando papel.
- **Fonte:** https://cbsnews.com/news/that-bottled-water-in-your-car-could-start-a-fire-firefighters-warn (conferida em 01/01/2027).
- **Final:** Celma entrega o extintor sem dizer nada e vai embora de lado. Ponta: o extintor tem etiqueta de inspeção com a data de amanhã.
- **Legenda:** "O que a Dona Celma guarda no coque? A) um extintor B) o prédio inteiro C) a planta do apartamento sem número. Personagens fictícios. O fato é real."
- **Estampa:** a garrafa PET no parapeito com o raio de luz virando um ponto, silhueta do coque ao fundo; texto "NÃO DEIXA NA JANELA".

### B1 · O cobrador não deixa ler (qua 13/01)

- **Capa A:** NÃO LÊ NO ÔNIBUS
- **Capa B:** Por que ler no ônibus dá enjoo?
- **1º quadro:** corredor do ônibus às 6h10, Brito com o braço enfiado até o ombro na pochete amarela gigante; uma passageira verde de enjoo segurando o celular.
- **1ª frase:** "O cobrador do 7 arrancou o celular da mão de uma moça."
- **Virada:** "E devolveu um pedaço do céu."
- **Roteiro:**
  - 0 a 4 s · Luana no banco, olhando de lado. "O cobrador do 7 arrancou o celular da mão de uma moça."
  - 4 a 5 s · Brito tira da pochete um cartão com um horizonte pintado. "E devolveu um pedaço do céu."
  - 5 a 12 s · Apresentação: crachá "BRITO · desde 1979", pochete. "Esse é o Brito. Cobrador. Sim, ainda existe. Não, ninguém sabe o fundo dessa pochete."
  - 12 a 20 s · A moça lendo, ficando verde, ônibus balançando. "Ela estava lendo desde o terminal. Na terceira curva, ficou dessa cor."
  - 20 a 30 s · Corte ilustrativo: ouvido interno balançando x olhos parados na tela. "O ouvido de dentro sente o ônibus mexer. O olho, grudado na tela, diz que está tudo parado. O cérebro recebe duas notícias diferentes e passa mal."
  - 30 a 40 s · Brito aponta a janela da frente; a moça olha o horizonte, a cor volta. "O jeito é olhar longe, pra frente, pra um ponto fixo. E parar de ler."
  - 40 a 47 s · Ela sorri, devolve o cartão. Brito guarda o celular... na pochete. "Ela melhorou em dois pontos."
  - 47 a 53 s · A moça desce. Luana percebe que o celular ficou na pochete. "O celular dela? Ele disse que devolve 'quando ela precisar'. Isso foi em março."
- **Pipo:** chaveirinho no zíper da pochete, balança na curva (tum-pim quando aparece).
- **Fato:** enjoo de movimento acontece quando o ouvido interno manda ao cérebro sinais que não batem com o que os olhos veem; o NHS recomenda olhar um ponto fixo à frente, como o horizonte, e não ler nem usar telas.
- **Fonte:** https://www.nhs.uk/conditions/motion-sickness/ (conferida em 01/01/2027).
- **Final:** plano do fundo da pochete, escuro, com um brilho de tela de celular lá no fundo. Ponta: "Em março?" / "Março de 1998."
- **Legenda:** "Há quanto tempo o Brito é cobrador do 7? A) desde 1979 B) desde sempre C) ele é o ônibus. Personagens fictícios. O fato é real."
- **Estampa:** Brito de perfil com o braço sumindo na pochete amarela e o amanhecer na janela; texto "NÃO LÊ NO ÔNIBUS".

### J1 · Pão francês, não (qui 14/01)

- **Capa A:** NÃO PEDE ESSE PÃO
- **Capa B:** Pão francês é francês?
- **1º quadro:** turista de mochila no balcão, apontando o pão; Jurema na nuvem de farinha, braços cruzados, pegadas brancas no chão.
- **1ª frase:** "Um francês entrou na padaria e pediu pão francês."
- **Virada:** "A Jurema disse que não vendia."
- **Roteiro:**
  - 0 a 4 s · Dudu no caixa. "Um francês entrou na padaria e pediu pão francês."
  - 4 a 5 s · Jurema balança a cabeça. "A Jurema disse que não vendia."
  - 5 a 12 s · Apresentação da Jurema: nuvem, pegadas. "Essa é a Jurema. Dona do balcão. Essa nuvem vem com ela. Eu nunca vi o pé dela."
  - 12 a 20 s · Dudu aponta a vitrine lotada de pão francês. "A vitrine estava CHEIA de pão francês. Eu achei que ela tinha pirado."
  - 20 a 32 s · Jurema entrega um pão ao francês; ele olha, estranha, fala "connais pas". "Ela deu um pro homem. Ele olhou e disse que nunca tinha visto aquilo na vida."
  - 32 a 44 s · Ilustração: baguete comprida x pãozinho brasileiro. "Esse pão não existe na França. Ele é brasileiro. A história mais contada: no começo do século 20, gente rica voltava da Europa querendo o pão de lá, e os padeiros daqui inventaram esse."
  - 44 a 50 s · O francês come e fecha os olhos. "Ele levou doze."
  - 50 a 55 s · Dudu olha a foto de 1962 na parede: mulher idêntica à Jurema no mesmo balcão. "E aí eu reparei quem estava atrás do balcão na foto da inauguração."
- **Pipo:** saquinho de pipoca na prateleira de cima; estremece quando o francês morde (tum-pim).
- **Fato:** o pão francês é criação brasileira, inspirada nos pães da França do começo do século 20; não existe na França com esse nome nem nesse formato. A origem exata é incerta (várias versões), então a fala diz "a história mais contada".
- **Fontes:** https://www.tudogostoso.com.br/noticias/nao-peca-pao-frances-em-paris-entenda-o-motivo-curioso-pelo-qual-esse-pao-nao-existe-na-franca-a28619.htm e https://en.wikipedia.org/wiki/P%C3%A3o_franc%C3%AAs (esta diz que a origem exata é desconhecida e traz as teorias; conferidas em 01/01/2027).
- **Final:** close na foto de 1962. Ponta: as mesmas pegadas brancas estão no chão da foto.
- **Legenda:** "Quem é a mulher da foto de 1962? A) a avó da Jurema B) a própria Jurema C) ninguém, é farinha. Personagens fictícios. O fato é real."
- **Estampa:** pãozinho francês gigante com boina e bandeira do Brasil, em halftone, texto "NÃO É FRANCÊS".

### C2 · O balde do 203 (sex 15/01)

- **Capa A:** NÃO MISTURA ISSO
- **Capa B:** Água sanitária com vinagre limpa mais?
- **1º quadro:** corredor do 2º andar, Caio de luvas amarelas segurando um frasco de água sanitária e um de vinagre sobre um balde; ao fundo, a silhueta redonda do coque na escada.
- **1ª frase:** "A síndica invadiu minha faxina."
- **Virada:** "Ela tirou do coque uma máscara de gás."
- **Roteiro:**
  - 0 a 4 s · "A síndica invadiu minha faxina."
  - 4 a 5 s · Celma puxa do coque uma máscara. "Ela tirou do coque uma máscara de gás."
  - 5 a 12 s · Regra no grupo: "Síndica: PROIBIDO balde no corredor com 2 produtos." "Um dia antes, tinha chegado isso. Eu nem tinha balde."
  - 12 a 20 s · Caio comprou balde, água sanitária e vinagre; vídeo de dica na internet. "Comprei o balde. Vi um vídeo dizendo que água sanitária com vinagre limpa o dobro."
  - 20 a 30 s · Celma tampa o balde com a prancheta. "Ela tampou o balde e abriu todas as janelas do andar."
  - 30 a 42 s · Ilustração: as duas garrafas, uma nuvem verde-clara saindo. "Água sanitária com vinagre solta gás cloro. Com desinfetante, pode soltar cloramina. Arde olho, garganta, pulmão. Não limpa o dobro. Te manda pro pronto-socorro."
  - 42 a 48 s · Caio separa os frascos. "Cada produto no seu dia. Com janela aberta."
  - 48 a 54 s · Celma vai embora de lado; Caio nota que o vídeo de "dica" no celular dele foi apagado. "E o vídeo que eu vi? Sumiu da internet. Na mesma hora."
- **Pipo:** vasinho no parapeito do hall, a folha dela murcha quando o cheiro sobe e volta quando a janela abre (tum-pim).
- **Fato:** misturar água sanitária com vinagre libera gás cloro; com desinfetante, gás cloramina, que causa problemas respiratórios. A Anvisa alerta que misturas caseiras de limpeza podem ser perigosas.
- **Fonte:** https://sbtnews.sbt.com.br/noticia/saude/misturas-caseiras-de-limpeza-podem-ser-perigosas-alerta-anvisa (conferida em 01/01/2027; as combinações estão no texto da matéria, que cita o alerta da Anvisa).
- **Final:** Celma, já na escada, guarda a máscara no coque. Ponta: o coque engole a máscara inteira, sem volume a mais.
- **Legenda:** "Como a Dona Celma sabia do balde antes de eu comprar? A) câmera B) ela lê o futuro C) ela é o prédio. Personagens fictícios. O fato é real."
- **Estampa:** dois frascos se olhando como num duelo de faroeste com uma nuvem verde entre eles; texto "NÃO MISTURA".

### B2 · Os pontinhos da janela (sáb 16/01)

- **Capa A:** NÃO RASPA ISSO
- **Capa B:** Pra que servem esses pontinhos?
- **1º quadro:** close extremo da borda do vidro do ônibus, pontinhos pretos em degradê, uma unha raspando; o reflexo do Brito com a pochete no vidro.
- **1ª frase:** "Um cara tentou raspar os pontinhos pretos da janela."
- **Virada:** "O Brito tirou da pochete um para-brisa inteiro."
- **Roteiro:**
  - 0 a 4 s · Luana. "Um cara tentou raspar os pontinhos pretos da janela." (passageiro adulto, ~25 anos, de fone)
  - 4 a 5 s · Brito puxa da pochete um para-brisa do tamanho dele. "O Brito tirou da pochete um para-brisa inteiro."
  - 5 a 14 s · "Eu juro. Um para-brisa. De uma pochete." O para-brisa inclinado no corredor, passageiros se encolhendo.
  - 14 a 24 s · Brito aponta a faixa preta da borda. "A faixa preta e os pontinhos têm nome: frit. É esmalte de cerâmica, assado no vidro."
  - 24 a 34 s · Ilustração: cola por trás da faixa, raios de sol batendo e sendo barrados. "Atrás dela fica a cola que prende o vidro. E sol estraga cola. A faixa faz sombra pra cola."
  - 34 a 42 s · Degradê de pontos, termômetro virando de vermelho a verde. "E os pontinhos? Fazem a passagem do preto quente pro vidro claro ser devagar. Vidro esquentando desigual pode deformar ou trincar."
  - 42 a 48 s · O passageiro guarda a unha, envergonhado. "O cara pediu desculpa pra janela."
  - 48 a 54 s · Brito devolve o para-brisa para a pochete; ela nem estufa. Luana: "Perguntei onde ele arrumou um para-brisa. Ele disse: 'do ônibus de 1979. Guardei'."
- **Pipo:** adesivo pequeno no vidro do fundo, entre os pontinhos (tum-pim quando a câmera passa).
- **Fato:** a faixa preta com pontinhos nas bordas de para-brisas (frit) protege a cola do vidro da luz ultravioleta e o degradê de pontos distribui o calor aos poucos, evitando que o vidro esquente desigual e deforme ou trinque.
- **Fonte:** https://hackaday.com/2024/01/18/tech-in-plain-sight-windshield-frit (conferida em 01/01/2027).
- **Final:** plano do Brito olhando a janela, reflexo dele nos pontinhos. Ponta: no reflexo, ele aparece mais velho, de cabelo branco; fora do vidro, 40 anos.
- **Legenda:** "O que mais o Brito guarda do ônibus de 1979? A) o motorista B) a linha inteira C) os passageiros. Personagens fictícios. O fato é real."
- **Estampa:** janela de ônibus em halftone com o degradê de pontos formando o número 7; texto "NÃO RASPA".

### J2 · A geladeira proibida (dom 17/01)

- **Capa A:** NÃO BOTA NA GELADEIRA
- **Capa B:** Pão na geladeira dura mais?
- **1º quadro:** geladeira da padaria com um cadeado enorme e um aviso escrito a mão "PÃO AQUI NÃO"; pegada branca na porta da geladeira, a 2 metros de altura.
- **1ª frase:** "A Jurema acorrentou a geladeira."
- **Virada:** "Só pra ninguém guardar pão lá dentro."
- **Roteiro:**
  - 0 a 4 s · Dudu. "A Jurema acorrentou a geladeira."
  - 4 a 5 s · "Só pra ninguém guardar pão lá dentro."
  - 5 a 12 s · Dudu tenta esconder sacola de pão na geladeira, a corrente cai no pé dele. "Eu queria levar pão pra minha mãe no outro dia. Pensei: geladeira conserva."
  - 12 a 20 s · A nuvem de farinha surge atrás dele. "A nuvem chegou antes dela."
  - 20 a 34 s · Jurema faz um experimento: dois pães, um na geladeira, um no saco no balcão. Dia seguinte: o da geladeira bate na mesa como pedra. "Ela fez o teste. No outro dia, o da geladeira estava duro igual tijolo."
  - 34 a 44 s · Ilustração: grãos de amido se reorganizando como cristais. "Pão endurece porque o amido de dentro se reorganiza e endurece. E no frio de geladeira, esse processo acelera muito."
  - 44 a 50 s · "Pão é no saco, e o que sobrar vai pro freezer. Geladeira, nunca."
  - 50 a 55 s · Dudu olha a pegada na porta da geladeira, no alto. "Ah, a pegada? Fica a dois metros do chão. Ela tem um e setenta e cinco."
- **Pipo:** ímã pequeno na porta da geladeira, ao lado do cadeado (tum-pim quando a corrente cai).
- **Fato:** o envelhecimento do pão está ligado à retrogradação do amido (o amido se reorganiza e endurece), e entre -8 °C e 8 °C, faixa da geladeira, esse processo fica muito mais rápido.
- **Fonte:** https://en.wikipedia.org/wiki/Retrogradation_(starch) (conferida em 01/01/2027: "between −8 °C and 8 °C the aging process is enhanced drastically"). Não dizer que o freezer "para" o envelhecimento; dizer só "vai pro freezer" como costume de padaria.
- **Final:** Jurema tranca de novo o cadeado e some na nuvem. Ponta: as pegadas dela sobem pela parede.
- **Legenda:** "Como a pegada da Jurema foi parar a 2 metros do chão? A) ela flutua B) ela andou na parede C) não é dela. Personagens fictícios. O fato é real."
- **Estampa:** geladeira com corrente e cadeado, pãozinho preso dentro olhando pela janela; texto "PÃO AQUI NÃO".

### C3 · Pratinho seco também (seg 18/01)

- **Capa A:** NÃO GUARDA ESSE PRATINHO
- **Capa B:** Ovo de mosquito vive 1 ano?
- **1º quadro:** Dona Celma no corredor, coque com uma escovinha espetada, esfregando um pratinho de vaso COMPLETAMENTE SECO; Caio atrás, confuso.
- **1ª frase:** "A síndica esfregou um pratinho que estava seco."
- **Virada:** "Seco há um ano."
- **Roteiro:**
  - 0 a 4 s · "A síndica esfregou um pratinho que estava seco."
  - 4 a 5 s · Close no pratinho empoeirado, etiqueta "jan/2026". "Seco há um ano."
  - 5 a 12 s · Grupo: "Síndica: TODO pratinho de planta vai ser esfregado. Inclusive os secos." "Inclusive os secos. Ela grifou."
  - 12 a 22 s · Caio: "Mosquito da dengue precisa de água parada, né? Sem água, sem mosquito. Eu achei que tinha pegado ela no erro."
  - 22 a 34 s · Lupa (tirada do coque) sobre a borda do pratinho: pontinhos pretos grudados na parede. "Só que o mosquito bota o ovo na parede do pratinho, logo acima da água. A água seca. O ovo fica."
  - 34 a 42 s · Calendário virando. "E o ovo espera. Fora da água, o ovo do Aedes pode sobreviver até 450 dias. Mais de um ano."
  - 42 a 48 s · Primeira chuva, água no pratinho, larvas. "Chove, enche, e eles nascem como se nada tivesse acontecido. Por isso esfrega, não só esvazia."
  - 48 a 55 s · Caio esfregando o dele. Celma já está no 4º andar, esfregando outro. "Ela esfregou os 16 apartamentos. Em 4 minutos. Sem elevador."
- **Pipo:** vasinho no parapeito do hall, o pratinho dela é o primeiro esfregado (tum-pim).
- **Fato:** na natureza, os ovos do Aedes aegypti podem sobreviver até 450 dias fora da água (Instituto Oswaldo Cruz, Fiocruz), por isso pratinhos e recipientes precisam ser esfregados, não só esvaziados.
- **Fonte:** https://www.ioc.fiocruz.br/en/dengue/textos/oportunista.html (conferida em 01/01/2027: "A. aegypti eggs can survive up to 450 days out of water"). A instrução "esfregar as paredes" é prática de combate à dengue; se o Diretor quiser 2ª fonte em português, buscar no site do Ministério da Saúde antes da produção.
- **Final:** plano do quadro de avisos do hall: um aviso amarelado sobre dengue assinado "C." com data de 1986. Ponta: a letra é idêntica à de hoje.
- **Legenda:** "Há quanto tempo a Dona Celma é síndica? A) 5 anos B) desde 1986 C) desde antes do prédio. Personagens fictícios. O fato é real."
- **Estampa:** pratinho de vaso visto de cima com os ovinhos formando um relógio; texto "SECO NÃO BASTA".

### B3 · O troco de um centavo (ter 19/01)

- **Capa A:** NÃO JOGA ESSA MOEDA
- **Capa B:** Moeda de 1 centavo ainda vale?
- **1º quadro:** mão do Brito estendendo uma moedinha de 1 centavo, cor de cobre, brilhando; o passageiro de terno olhando com desprezo.
- **1ª frase:** "O Brito deu troco de um centavo."
- **Virada:** "E o cara de terno jogou a moeda no chão."
- **Roteiro:**
  - 0 a 4 s · Luana. "O Brito deu troco de um centavo."
  - 4 a 5 s · "E o cara de terno jogou a moeda no chão."
  - 5 a 14 s · Brito se abaixa, pega, limpa na camisa, olha a moeda contra a luz. "O Brito pegou como se fosse ouro."
  - 14 a 22 s · O passageiro: "Isso nem existe mais." Brito, calmo: "Existe. Não fabricam mais."
  - 22 a 34 s · Ilustração: fábrica de moedas parando. "O Brasil parou de fabricar a moeda de 1 centavo em 2004. Cada uma custava quase 9 centavos pra fazer."
  - 34 a 42 s · Cofrinho gigante com bilhões de moedinhas. "Mas ela não sumiu: ainda tem mais de 3 bilhões delas por aí. Esquecidas em gaveta."
  - 42 a 48 s · Brito guarda a moeda na pochete; ouve-se um "plim" muito longe, lá no fundo. "Ele guardou. E a gente ouviu ela cair. Demorou três segundos."
  - 48 a 54 s · O passageiro de terno desce; Brito sorri de leve. "Ele disse que aquele homem vai precisar dela. Em 2031."
- **Pipo:** chaveirinho no zíper; quando a moeda cai lá dentro, ela balança (tum-pim).
- **Fato:** a produção da moeda de 1 centavo foi encerrada em 2004 para cortar custos (cada uma custava quase R$ 0,09 para fazer), e cerca de 3,19 bilhões delas ainda estão em circulação.
- **Fonte:** https://jornaldebrasilia.com.br/noticias/economia/brasil-gastou-quase-r-009-em-cada-moeda-de-1-centavo-ate-suspender-producao-em-2004/ (Jornal de Brasília com Folhapress, 15/02/2025; conferida em 01/01/2027). Não afirmar "continua valendo como dinheiro" na fala sem 2ª fonte do Banco Central; a fala usa "não fabricam mais" e "ainda tem mais de 3 bilhões por aí".
- **Final:** plano do fundo da pochete, escuro, uma montanha de moedinhas brilhando. Ponta: em cima da montanha, uma moeda com o ano "2031".
- **Legenda:** "O que tem no fundo da pochete do Brito? A) moedas do futuro B) o troco de todo mundo desde 1979 C) outra linha 7. Personagens fictícios. O fato é real."
- **Estampa:** moeda de 1 centavo gigante em halftone cor de cobre, com uma pochete amarela pequena ao lado; texto "NÃO JOGA FORA".

### J3 · Ninguém acende vela (qua 20/01)

- **Capa A:** NÃO ACENDE AQUI
- **Capa B:** Farinha pode explodir?
- **1º quadro:** bolo de aniversário no balcão com uma vela, um isqueiro a centímetros; ao fundo, a nuvem de farinha da Jurema ENORME, ocupando meia padaria, e a mão dela aberta dizendo "para".
- **1ª frase:** "Era o meu aniversário e a Jurema proibiu a vela."
- **Virada:** "Ela disse que a padaria ia explodir."
- **Roteiro:**
  - 0 a 4 s · Dudu. "Era o meu aniversário e a Jurema proibiu a vela."
  - 4 a 5 s · "Ela disse que a padaria ia explodir."
  - 5 a 14 s · Dudu ri. "Eu ri. É farinha. Farinha é comida."
  - 14 a 24 s · Jurema sacode o pano de prato; a nuvem de farinha sobe e preenche o ar. "Aí ela sacudiu o pano e eu entendi o tamanho da nuvem em que eu trabalho."
  - 24 a 36 s · Ilustração: grão de farinha grande x pó fino, faísca, reação em cadeia. "Farinha no saco queima devagar. Mas pó fino de farinha espalhado no ar, num lugar fechado, com uma faísca, pega fogo tudo de uma vez. Isso é explosão de poeira. Já destruiu moinhos de verdade."
  - 36 a 44 s · Jurema leva o bolo para a calçada. "A gente cantou parabéns na calçada."
  - 44 a 50 s · Na calçada, vela acesa, tudo bem. A nuvem fica do lado de dentro, parada na porta, como se tivesse medo. "A nuvem não saiu com a gente. Ficou na porta."
  - 50 a 55 s · "E a Jurema? Dentro da nuvem, sem bolo. Ela nunca sai da padaria. Nunca."
- **Pipo:** saquinho de pipoca na prateleira; quando o isqueiro aparece ele se encolhe (tum-pim).
- **Fato:** pó fino de materiais orgânicos, entre eles a farinha, pode explodir quando forma uma nuvem no ar, num lugar fechado, e encontra uma fonte de ignição (explosão de poeira combustível; a OSHA lista "starch, flour" entre os pós de risco).
- **Fonte:** https://osha.gov/publications/shib073105 (conferida em 01/01/2027). Observação de segurança: cena de isqueiro e vela só em animação, sem ensinar como provocar; a fala explica o perigo, não o método.
- **Final:** Dudu olha pra dentro pela vitrine: Jurema, de costas, parada dentro da nuvem. Ponta: a nuvem tem exatamente o formato de uma pessoa a mais, ao lado dela.
- **Legenda:** "Por que a Jurema nunca sai da padaria? A) a nuvem não deixa B) ela é a nuvem C) ela mora no forno. Personagens fictícios. O fato é real."
- **Estampa:** nuvem de farinha em forma de cogumelo saindo de um saco de farinha, estilo pôster antigo; texto "NÃO ACENDE AQUI".

### C4 · Banho proibido (qui 21/01)

- **Capa A:** NÃO TOMA BANHO AGORA
- **Capa B:** Raio entra pela tomada?
- **1º quadro:** janela com céu roxo e um raio ao longe; Caio de toalha na cabeça no corredor, e Dona Celma bloqueando a porta do banheiro dele, coque com um para-raios espetado no topo.
- **1ª frase:** "A síndica me proibiu de tomar banho."
- **Virada:** "E desligou o relógio de luz do prédio inteiro."
- **Roteiro:**
  - 0 a 4 s · "A síndica me proibiu de tomar banho."
  - 4 a 5 s · Celma puxa a chave geral. "E desligou o relógio de luz do prédio inteiro."
  - 5 a 12 s · Grupo: "Síndica: em 10 min começa. Tira tudo da tomada." O céu ainda azul. "Ela mandou isso com o céu azul."
  - 12 a 20 s · Dez minutos depois, céu roxo, primeiro trovão. "Dez minutos depois."
  - 20 a 32 s · Ilustração: raio caindo perto do prédio, corrente correndo pelo fio, chegando à tomada e ao carregador. "Raio que cai perto da casa pode induzir corrente na rede elétrica. Essa corrente chega na tomada. E em quem estiver encostado num aparelho ligado no fio."
  - 32 a 42 s · Mapa do Brasil piscando de raios. "E aqui isso não é raro. O Brasil tem mais de 77 milhões de descargas por ano, segundo o INPE. É o país com mais raio do mundo."
  - 42 a 48 s · Caio no escuro, com vela de LED que Celma tirou do coque. "A gente ficou no escuro. Ela tinha lanterna pra todo mundo."
  - 48 a 55 s · O raio cai no para-raios do prédio; o para-raios tem a mesma forma do que estava no coque. "O raio caiu no prédio. No para-raios. Que eu juro que não tinha ontem."
- **Pipo:** vasinho no parapeito; na luz do raio, a sombra dela aparece enorme na parede por um instante (tum-pim), depois volta ao normal.
- **Fato:** o Brasil registra mais de 77 milhões de descargas elétricas por ano (INPE) e é apontado como o país com mais raios do mundo; um raio perto de casa pode induzir correntes na rede elétrica que chegam às tomadas, por isso evitar aparelhos ligados no fio durante temporal.
- **Fonte:** https://sbtnews.sbt.com.br/noticia/brasil/206488-brasil-e-o-pais-com-mais-incidencias-de-raios-no-mundo (SBT News, abr/2022, número atribuído ao INPE e explicação do pesquisador sobre as tomadas; conferida em 01/01/2027). Atenção: a matéria NÃO fala de chuveiro; a proibição do banho é só a cena da síndica, e a fala justifica pela tomada e aparelhos ligados. Se o Diretor quiser citar o chuveiro elétrico, buscar 2ª fonte (ELAT/INPE) antes. Evitar "100 milhões" (estimativa antiga e indireta, Pesquisa FAPESP 2001).
- **Final:** o grupo do prédio no celular de Caio, no escuro: "Síndica: pode tomar banho." O relógio marca o minuto exato em que a chuva para. Ponta: a mensagem foi enviada 1 minuto ANTES de a chuva parar.
- **Legenda:** "A Dona Celma A) vê a previsão do tempo B) manda na previsão do tempo C) é a previsão do tempo. Personagens fictícios. O fato é real."
- **Estampa:** silhueta do coque recortada contra um céu roxo, com um raio caindo exatamente no para-raios espetado nele; texto "TIRA DA TOMADA".

### B4 · As setinhas da roda (sex 22/01)

- **Capa A:** OLHA ESSA SETA
- **Capa B:** Pra que servem essas setinhas?
- **1º quadro:** roda do ônibus em close, com setinhas amarelas nas porcas apontando todas em círculo, menos uma, torta; Brito agachado, pochete arrastando no chão.
- **1ª frase:** "O Brito não deixa o ônibus sair sem olhar as rodas."
- **Virada:** "Hoje ele achou uma seta torta. E o motorista riu."
- **Roteiro:**
  - 0 a 4 s · Luana. "O Brito não deixa o ônibus sair sem olhar as rodas."
  - 4 a 5 s · "Hoje ele achou uma seta torta. E o motorista riu."
  - 5 a 14 s · Brito agachado, a pochete no chão como um saco de areia. "Todo dia, 6h05. Ele anda em volta do ônibus olhando as porcas."
  - 14 a 26 s · Close nas setas amarelas formando uma corrente, cada uma apontando para a próxima. "Aquelas setinhas de plástico em cada porca? São indicadores. Depois de apertar a roda, colocam todas apontando numa sequência."
  - 26 a 36 s · Uma seta fora do alinhamento, piscando. "Se uma porca afrouxa, ela gira. E a seta dela sai da fila. Dá pra ver de longe, sem ferramenta."
  - 36 a 44 s · Brito tira da pochete uma chave de roda do tamanho de um remo, aperta a porca, a seta volta pra fila. O motorista para de rir. "Ele tirou a chave da pochete. Apertou. A seta voltou pro lugar. O motorista parou de rir."
  - 44 a 50 s · O ônibus sai; Luana na janela. "Fiquei pensando: quantas vezes ele salvou a gente e ninguém viu."
  - 50 a 55 s · No ponto final, todos descem; Brito continua sentado, olhando pra frente, e o ônibus volta vazio pro começo. "No ponto final todo mundo desceu. Ele não. Nunca."
- **Pipo:** adesivo no vidro do fundo; quando a seta volta pro lugar, ela pisca (tum-pim).
- **Fato:** as setinhas de plástico nas porcas de roda (indicadores de porca solta) são alinhadas numa sequência depois do aperto; se uma porca afrouxa, a seta dela sai do alinhamento e o motorista vê numa volta rápida em torno do veículo.
- **Fonte:** https://jalopnik.com/this-is-what-those-little-plastic-arrows-on-wheel-nuts-1848307239 (conferida em 01/01/2027). Não afirmar que ônibus brasileiros usam obrigatoriamente; na história é hábito do Brito.
- **Final:** Luana olha para trás e vê, na janela do ônibus que vai embora, o Brito acenando. Ponta: no para-brisa, o letreiro troca de "7 TERMINAL" para "7 1979".
- **Legenda:** "Pra onde o Brito vai depois do ponto final? A) de volta pro começo B) pra 1979 C) pra dentro da pochete. Personagens fictícios. O fato é real."
- **Estampa:** roda vista de frente com as setinhas amarelas formando um círculo perfeito, uma fora; texto "OLHA A SETA".

### J4 · Ela sabe o seu pedido (sáb 23/01)

- **Capa A:** NÃO PEDE NADA
- **Capa B:** Cheiro de pão muda as pessoas?
- **1º quadro:** fila da padaria às 6h; Jurema já estendendo pacotes prontos para cada pessoa antes de elas abrirem a boca; cada pacote com o nome escrito.
- **1ª frase:** "Na padaria da Jurema ninguém faz pedido."
- **Virada:** "Ela entrega antes. Com o seu nome no saco."
- **Roteiro:**
  - 0 a 4 s · Dudu. "Na padaria da Jurema ninguém faz pedido."
  - 4 a 5 s · "Ela entrega antes. Com o seu nome no saco."
  - 5 a 14 s · Fila; um senhor recebe "4 pães e 1 sonho", uma moça "café pingado". "Quatro pães e um sonho. Pingado sem açúcar. Ela nunca errou."
  - 14 a 22 s · Dudu desconfia, vai lá fora e repara: na calçada, gente pegando coisas que os outros deixam cair e devolvendo. "Aí eu reparei numa coisa lá fora. Todo mundo fica gentil na frente da padaria."
  - 22 a 36 s · Ilustração: calçada com padaria x calçada com loja de roupa, alguém derruba uma luva. "Tem um experimento francês sobre isso. Deixaram cair uma luva ou um pacote de lenço na frente de uma padaria e na frente de uma loja de roupa, mais de 400 vezes. Na frente da padaria, 77% devolveram. Na frente da loja, 52%."
  - 36 a 44 s · Fumaça do forno saindo pela janela, fio de cheiro desenhado. "O cheiro de pão deixa as pessoas mais prestativas."
  - 44 a 50 s · Dudu volta: "Então é isso? Ela usa o cheiro?" Jurema só sorri de canto.
  - 50 a 56 s · Dudu abre a gaveta do caixa: um caderno com o pedido de todo mundo, com datas até dezembro de 2027. "Não era o cheiro. Tinha um caderno na gaveta. Com os pedidos do ano que vem."
- **Pipo:** saquinho de pipoca na prateleira; na última cena, ele também tem um nome escrito: "Pipo" (tum-pim).
- **Fato:** em experimento de campo da Universidade da Bretanha Sul, publicado no Journal of Social Psychology, desconhecidos devolveram o objeto caído em 77% das vezes na frente de uma padaria, contra 52% na frente de uma loja de roupas; o cheiro agradável foi associado a mais ajuda espontânea.
- **Fonte:** https://fundraising.co.uk/2012/11/18/power-freshly-baked-bread-stimulate-altruism/ (conferida em 01/01/2027; a matéria descreve o estudo, o autor principal costuma ser citado como Nicolas Guéguen, nome não confirmado nesta página). A fala diz "experimento francês", sem nome de autor.
- **Final:** Jurema fecha a gaveta com o quadril, sem olhar. Ponta: o último pedido do caderno tem data de hoje e diz "Dudu: vai descobrir o caderno. Dar um sonho."
- **Legenda:** "Como a Jurema sabe os pedidos do ano que vem? A) ela já viveu este ano B) o caderno escreve sozinho C) é o cheiro. Personagens fictícios. O fato é real."
- **Estampa:** saquinho de pão de papel com o nome escrito à mão e a nuvem de farinha saindo; texto "EU JÁ SEI O SEU PEDIDO".

### 4. Capas A x B (para a aposta 2)

Regra de desenho comum: palavra gigante em grotesca pesada, no máximo 5 palavras, rosto do personagem com a âncora visual ocupando 1/3 do quadro e a cena estranha já visível (como as capas que funcionam no QD, 10 §1). Pipo nunca na capa.

| Ep. | A (aviso/ordem) | B (como a casa faz hoje) |
|---|---|---|
| C1 | NÃO DEIXA NA JANELA | Garrafa d'água pode pegar fogo? |
| B1 | NÃO LÊ NO ÔNIBUS | Por que ler no ônibus dá enjoo? |
| J1 | NÃO PEDE ESSE PÃO | Pão francês é francês? |
| C2 | NÃO MISTURA ISSO | Água sanitária com vinagre limpa mais? |
| B2 | NÃO RASPA ISSO | Pra que servem esses pontinhos? |
| J2 | NÃO BOTA NA GELADEIRA | Pão na geladeira dura mais? |
| C3 | NÃO GUARDA ESSE PRATINHO | Ovo de mosquito vive 1 ano? |
| B3 | NÃO JOGA ESSA MOEDA | Moeda de 1 centavo ainda vale? |
| J3 | NÃO ACENDE AQUI | Farinha pode explodir? |
| C4 | NÃO TOMA BANHO AGORA | Raio entra pela tomada? |
| B4 | OLHA ESSA SETA | Pra que servem essas setinhas? |
| J4 | NÃO PEDE NADA | Cheiro de pão muda as pessoas? |

Sugestão de uso: capa A no Instagram e B no YouTube na 1ª semana, invertendo na 2ª, para não confundir rede com capa. A aposta 3 (Trial Reels) pode testar A x B do mesmo episódio antes da publicação.

### 5. Pendências e cuidados para o Diretor

1. Confirmar com 2ª fonte antes de produzir (REGRAS 1.2 pede prova; o cartão real-mystery pede 2 fontes): C3 (instrução de esfregar, Ministério da Saúde), B3 (validade legal da moeda, Banco Central), J1 (origem incerta, a fala já diz "a história mais contada"), J4 (nome do autor e revista no artigo original).
2. C4: o número do INPE (77 mi) é de matéria de 2022; checar se o ELAT tem número mais novo. Não usar o "100 milhões" de 2001.
3. J3 e C1 mostram fogo e isqueiro: só perigo explicado, sem passo a passo; portão confere tom.
4. Os nomes (Celma, Brito, Jurema, Caio, Luana, Dudu, Padaria Pão de Ouro, Jardim das Acácias, linha 7) são inventados; checar no portão se algum bate com perfil ou marca famosa antes de publicar (REGRAS 1.3 e 1.4).
5. Vozes: uma voz por narrador (Caio, Luana, Dudu), fixa nos 4 episódios; os personagens-título quase não falam (Celma e Jurema nunca mais que 3 palavras; Brito frases curtas).
6. Critério da aposta 1 (20 §4, escrito antes): um personagem vence se 2 dos 4 episódios passam de 3.000 de alcance no IG ou 3.000 views no YT no 1º dia, ou envios acima de 1/mil. Decisão em 26/01/2027.

## 6. Correções do Diretor ao texto do roteirista (01/01/2027)

- C1: 2ª fonte achada. Observador (Portugal), 07/06/2019, sobre demonstração dos bombeiros de Bainbridge (Geórgia, EUA): garrafa com água sobre papel passou de 120 °C em poucos segundos (https://observador.pt/2019/06/07/uma-garrafa-de-agua-pode-incendiar-o-seu-carro/). A fala dos 38 a 45 s fica genérica ("Bombeiros nos Estados Unidos queimaram papel com uma garrafinha dessas, só pra provar"), o que as duas fontes sustentam.
- C3, B3, J4 e C4: produção só depois da 2ª fonte pedida no §5 da fonte (pendências 1 e 2). Sem ela, o episódio troca de ordem com o seguinte do mesmo personagem ou vira short normal; nunca sai com fonte única.
- J1: a fala já diz "a história mais contada"; a 2ª fonte (Wikipedia) confirma que a origem é incerta.
- Estrutura de aposta: critério da aposta 1 (escrito antes): um personagem vence se 2 dos 4 episódios passam de 3.000 de alcance no IG ou 3.000 views no YT no 1º dia, ou envios acima de 1/mil. Decisão em 26/01/2027 (EXPERIMENTOS.md).
- C1, Pipo: no texto do roteirista ela reage na fumaça, mas a síndica (e a prancheta) não está no apartamento nessa hora. A reação com tum-pim passa para a porta, no fim, na prancheta debaixo do braço dela. Última fala ajustada para "Ela estava na porta antes de eu ouvir a campainha." e último quadro igual ao quadro 0 (emenda). Semente em `docs/diretor/series/personagens/2027-01-12_T1/`.
