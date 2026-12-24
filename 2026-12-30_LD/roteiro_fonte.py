# fonte unica do roteiro: (cap, fala PT, pausa depois, fala EN, texto de tela ou None). Cenas de luta: CENAS = nome -> (primeira fala, ultima fala)
import os
P=os.path.dirname(os.path.abspath(__file__))
CAPS=["O país que está em 2019","Quatro anos-novos","O dia que os marinheiros perderam","Uma linha que ninguém assinou","A sexta que não existiu","Ontem, Hoje e Amanhã","Quem decide"]
L=[
(0,"Existe um país que ainda está em dois mil e dezenove.",.30,"There is a country where it is still twenty nineteen.",None),
(0,"É a Etiópia. E ninguém lá está atrasado. O calendário é que é outro.",.30,"It's Ethiopia. And nobody there is behind. The calendar is simply a different one.",None),
(0,"Os dois contam os anos a partir de Jesus. Mas cada um calculou uma data, e a conta etíope dá sete ou oito anos a menos.",.30,"Both count the years from Jesus. But each one worked out its own date, and the Ethiopian count comes out seven or eight years lower.",None),
(0,"O nosso ataca com doze meses desiguais: trinta e um, vinte e oito, trinta.",.25,"Ours attacks with twelve uneven months: thirty-one, twenty-eight, thirty.",None),
(0,"O etíope responde com doze meses iguais, de trinta dias. E guarda um golpe.",1.05,"The Ethiopian one answers with twelve equal months, thirty days each. And it saves one blow.",None),
(0,"O mês treze. Ele tem só cinco dias. Às vezes, seis.",.35,"Month thirteen. It has only five days. Sometimes, six.",None),
(0,"Faz a soma, e dá empate: trezentos e sessenta e cinco dias pra cada lado.",.35,"Add it all up, and it's a tie: three hundred and sixty-five days on each side.",None),
(0,"O mesmo planeta, o mesmo Sol, e dois anos valendo ao mesmo tempo.",.9,"The same planet, the same Sun, and two different years, both true at once.",None),
(0,"Nesta semana, bilhões de pessoas vão contar de dez até zero. Parece que o mundo inteiro vira a página junto.",.5,"This week, billions of people will count down from ten to zero. It looks as if the whole world turns the page together.",None),
(0,"Não vira. Tem lugar onde o ano é outro. Tem lugar onde o dia é outro. E já teve país em que o dia simplesmente não veio.",.6,"It doesn't. In some places, the year is different. In some places, the day is different. And in one country, a day simply never came.",None),
(0,"Então, quem decide que dia é hoje?",3.6,"So, who decides what day it is today?",None),

(1,"Comece pelo ano. Em onze de setembro de dois mil e vinte e seis, uma sexta-feira, a Etiópia entrou em dois mil e dezenove.",.5,"Start with the year. On the eleventh of September, twenty twenty-six, a Friday, Ethiopia entered twenty nineteen.",("11 de setembro de 2026","1º dia de 2019 na Etiópia")),
(1,"Naquele mesmo dia, quando o Sol se pôs, começou outro ano-novo. O judaico. Ano cinco mil setecentos e oitenta e sete.",.5,"On that same day, as the Sun went down, another new year began. The Jewish one. Year five thousand, seven hundred and eighty-seven.",("5787","ano-novo judaico, ao pôr do sol")),
(1,"Dois anos-novos no mesmo dia, com quase quatro mil anos de diferença na conta.",.6,"Two new years on the same day, with almost four thousand years between their counts.",None),
(1,"O ano-novo chinês vem em seis de fevereiro. Ele espera a Lua nova, e por isso muda de data todo ano, entre janeiro e fevereiro.",.5,"Chinese New Year comes on the sixth of February. It waits for the new Moon, so its date shifts every year, between January and February.",("6 de fevereiro de 2027","ano-novo chinês")),
(1,"E o islâmico segue só a Lua. O ano tem uns trezentos e cinquenta e quatro dias, onze a menos que o nosso.",.45,"And the Islamic one follows only the Moon. Its year has about three hundred and fifty-four days, eleven fewer than ours.",("354 dias",None)),
(1,"Então, a cada ano, ele chega onze dias mais cedo. Uma pessoa que vive bastante vê esse ano-novo passar por todas as estações.",.6,"So every year it arrives eleven days earlier. Someone who lives long enough sees that new year pass through every season.",None),
(1,"Ninguém errou a conta. Uns olharam pro Sol. Outros, pra Lua. Outros tentaram agradar aos dois.",.5,"Nobody got it wrong. Some looked at the Sun. Others, at the Moon. Others tried to please both.",None),
(1,"E o nosso primeiro de janeiro nem no céu está: foi escolha de Roma, como a gente contou no domingo.",.6,"And our first of January isn't in the sky at all: it was Rome's choice, as we told you on Sunday.",None),
(1,"Tudo bem. O ano é um combinado. Mas o dia, não. O dia é o Sol que faz. Nasceu, é hoje. Certo?",.6,"Fine. The year is an agreement. But not the day. The Sun makes the day. It rises, it's today. Right?",None),
(1,"Em mil quinhentos e vinte e dois, dezoito homens descobriram que não.",.8,"In fifteen twenty-two, eighteen men found out that it isn't so.",None),

(2,"Eles eram o que restava da viagem de Fernão de Magalhães. Tinham saído da Espanha uns duzentos e setenta.",.5,"They were what was left of Ferdinand Magellan's voyage. Some two hundred and seventy had left Spain.",("1522","a primeira volta ao mundo")),
(2,"Quase três anos depois, com um navio só, eles param nas ilhas de Cabo Verde pra buscar comida.",.5,"Almost three years later, with a single ship, they stop at the Cape Verde islands to look for food.",None),
(2,"A bordo, um homem chamado Antonio Pigafetta tinha anotado cada dia da viagem. Sem pular nenhum. Pelo diário, era quarta-feira.",.5,"On board, a man named Antonio Pigafetta had written down every day of the voyage. Without skipping one. By his journal, it was Wednesday.",("Antonio Pigafetta","o diário dizia: quarta-feira")),
(2,"Em terra, responderam: hoje é quinta.",1.1,"On shore, they were told: today is Thursday.",None),
(2,"Ninguém tinha esquecido nada. O diário estava certo. E a ilha também.",.6,"Nobody had forgotten anything. The journal was right. And so was the island.",None),
(2,"Eles navegaram sempre pro oeste, fugindo do nascer do Sol. Cada dia a bordo durava um pouquinho mais.",.5,"They had always sailed west, running from the sunrise. Each day on board lasted a tiny bit longer.",None),
(2,"De pouquinho em pouquinho, a volta inteira engoliu um dia. Eles viram o Sol nascer uma vez a menos do que quem ficou em casa.",.7,"Bit by bit, the whole lap swallowed a day. They saw the Sun rise one time fewer than those who stayed home.",None),
(2,"Isso vale pra qualquer volta ao mundo. Em algum lugar do caminho, é preciso trocar de data. Alguém ia ter que riscar uma linha.",.5,"That holds for any trip around the world. Somewhere along the way, you have to change the date. Someone would have to draw a line.",None),
(2,"Só que ninguém queria essa linha passando no próprio quintal.",.8,"But nobody wanted that line running through their own backyard.",None),

(3,"Em mil oitocentos e oitenta e quatro, representantes de vários países se reuniram em Washington pra acertar os mapas e os relógios.",.45,"In eighteen eighty-four, delegates from many countries met in Washington to settle the maps and the clocks.",("1884","Conferência do Meridiano, Washington")),
(3,"O marco zero ficou em Greenwich, na Inglaterra. Do outro lado do mundo, sobrou o meio do Pacífico, quase só água.",.45,"The zero mark went to Greenwich, in England. On the far side of the world, that left the middle of the Pacific, almost nothing but water.",None),
(3,"É por ali que passa a linha da data. De um lado, é hoje. Do outro, ainda é ontem.",.5,"That's where the date line runs. On one side, it's today. On the other, it's still yesterday.",None),
(3,"E aqui vem a parte estranha. Nenhum tratado diz onde ela fica. Nenhuma lei internacional.",.5,"And here comes the strange part. No treaty says where it is. No international law.",("Nenhum tratado",None)),
(3,"Cada país escolhe a data do seu território. A linha do mapa só desenha o resultado. Por isso ela é toda torta.",.6,"Each country chooses the date for its own territory. The line on the map only draws the result. That's why it is so crooked.",None),
(3,"E tem país que já trocou de lado. As Filipinas contavam os dias junto com a América, por causa do comércio com o México.",.45,"And some countries have switched sides. The Philippines counted their days along with the Americas, because of trade with Mexico.",None),
(3,"Quando os negócios viraram pra Ásia, o governador mandou apagar um dia. Trinta e um de dezembro de mil oitocentos e quarenta e quatro.",.5,"When business turned toward Asia, the governor ordered a day erased. The thirty-first of December, eighteen forty-four.",("31 de dezembro de 1844","não existiu nas Filipinas")),
(3,"Justo a véspera de Ano-Novo.",.8,"New Year's Eve, of all days.",None),
(3,"Um século e meio depois, foi a vez de Kiribati, um país feito de ilhas espalhadas pelo Pacífico.",.45,"A century and a half later, it was the turn of Kiribati, a country made of islands scattered across the Pacific.",("Kiribati","1994")),
(3,"A linha cortava o país em dois. Uma parte vivia hoje. A outra, ontem. O governo só conseguia falar com as ilhas do leste quatro dias por semana.",.5,"The line cut the country in two. One part lived in today. The other, in yesterday. The government could only do business with the eastern islands four days a week.",None),
(3,"A saída foi a mesma. Nas ilhas do leste, o dia trinta e um de dezembro de mil novecentos e noventa e quatro foi cortado.",.5,"The way out was the same. In the eastern islands, the thirty-first of December, nineteen ninety-four, was cut.",None),
(3,"E a linha ganhou uma barriga enorme no mapa. Dentro dela está Kiritimati, a primeira ilha habitada a entrar em cada ano novo.",.6,"And the line grew a huge bulge on the map. Inside it is Kiritimati, the first inhabited island to enter each new year.",None),
(3,"Mas nenhum desses cortes foi tão recente, nem tão bem registrado, quanto o de um país vizinho.",.8,"But none of those cuts was as recent, or as well recorded, as the one in a neighboring country.",None),

(4,"Um país inteiro dormiu na quinta e acordou no sábado.",.30,"A whole country went to sleep on Thursday and woke up on Saturday.",None),
(4,"Foi em Samoa, um país de ilhas no Pacífico, no fim de dois mil e onze.",.30,"It happened in Samoa, an island country in the Pacific, at the end of twenty eleven.",None),
(4,"A linha que separa os dias deixava Samoa de um lado e os maiores parceiros dela do outro. Era sexta em Samoa, já era sábado na Nova Zelândia.",.30,"The line between the days left Samoa on one side and its biggest partners on the other. When it was Friday in Samoa, it was already Saturday in New Zealand.",None),
(4,"O primeiro-ministro fez a conta: dois dias de negócio perdidos, toda semana.",.35,"The prime minister did the math: two business days lost, every week.",None),
(4,"Então Samoa mudou a linha de lugar. E, pra linha passar, um dia tinha que cair.",1.05,"So Samoa moved the line. And for the line to pass, one day had to fall.",None),
(4,"Meia-noite. A sexta-feira, trinta de dezembro, nunca chegou.",.45,"Midnight. Friday, the thirtieth of December, never came.",None),
(4,"Depois da quinta, veio o sábado. E quem ia trabalhar na sexta? Recebeu o dia mesmo assim.",.9,"After Thursday came Saturday. And the people due to work that Friday? They were paid for it anyway.",None),
(4,"E não foi a primeira vez. Em mil oitocentos e noventa e dois, comerciantes americanos tinham convencido Samoa a ir pro lado oposto.",.45,"And it wasn't the first time. In eighteen ninety-two, American traders had persuaded Samoa to go to the opposite side.",("1892","a primeira troca")),
(4,"Daquela vez, sobrou um dia. O país viveu o quatro de julho duas vezes, a festa da independência dos Estados Unidos.",.5,"That time, there was a day to spare. The country lived the fourth of July twice, the American independence holiday.",("4 de julho, duas vezes",None)),
(4,"A conta levou cento e dezenove anos pra fechar. Um dia a mais em mil oitocentos e noventa e dois. Um dia a menos em dois mil e onze.",.6,"It took a hundred and nineteen years to balance the books. One day extra in eighteen ninety-two. One day less in twenty eleven.",None),
(4,"Ali do lado, a Samoa Americana não mudou. As ilhas são vizinhas, e uma está sempre um dia atrás da outra.",.5,"Right next door, American Samoa didn't move. The islands are neighbors, and one is always a day behind the other.",None),
(4,"E é essa vizinhança que cria o momento mais esquisito do planeta. Ele acontece todo dia. Hoje também aconteceu.",.8,"And that neighborhood creates the strangest moment on the planet. It happens every day. It happened today, too.",None),

(5,"Todo dia, a Terra tem três datas ao mesmo tempo.",.30,"Every day, the Earth has three dates at the same time.",None),
(5,"É das sete às oito da manhã, no horário de Brasília, contando só onde mora gente.",.30,"It lasts one hour, from ten to eleven in the morning, Universal Time, counting only the places where people live.",None),
(5,"Numa ponta, o Amanhã já nasceu. Em Kiritimati, no Pacífico, passou da meia-noite.",.30,"At one end, Tomorrow is already born. In Kiritimati, in the Pacific, it's past midnight.",None),
(5,"Na outra ponta, o Ontem se segura. Na Samoa Americana, ainda são onze da noite.",.30,"At the other end, Yesterday hangs on. In American Samoa, it's still eleven at night.",None),
(5,"E, no meio, o Hoje aguenta quase o planeta inteiro.",1.05,"And in the middle, Today holds almost the entire planet.",None),
(5,"Às oito, o último relógio vira. E o Ontem cai.",.40,"At eleven, the last clock turns. And Yesterday falls.",None),
(5,"Amanhã, às sete, a briga recomeça. Só que o Hoje vai ser o Ontem.",.9,"Tomorrow, the fight starts again. Only this time, Today will be Yesterday.",None),
(5,"É por isso que o Ano-Novo não é um instante. É uma onda.",.5,"That's why New Year isn't an instant. It's a wave.",None),
(5,"No dia trinta e um, ela começa em Kiritimati, quando em Brasília ainda são sete da manhã.",.45,"On the thirty-first, it starts in Kiritimati, when in Brasília it's still seven in the morning.",("7h em Brasília","meia-noite em Kiritimati")),
(5,"Passa por Samoa, pela Austrália, pela Ásia, pela África, pela Europa. Atravessa o Atlântico e chega aqui.",.45,"It passes Samoa, Australia, Asia, Africa, Europe. It crosses the Atlantic and reaches Brazil.",None),
(5,"E só termina na Samoa Americana, às oito da manhã do dia primeiro, no nosso horário. Uma meia-noite que leva vinte e cinco horas pra dar a volta.",.8,"And it only ends in American Samoa, at eight in the morning on the first, Brasília time. One midnight that takes twenty-five hours to go around.",("25 horas","a virada em volta do mundo")),

(6,"Então, quem decide que dia é hoje?",.7,"So, who decides what day it is today?",None),
(6,"O Sol decide quando clareia. A Lua puxa a maré. O nome do dia, não. Esse, fomos nós que demos.",.6,"The Sun decides when it gets light. The Moon pulls the tide. But not the name of the day. We gave it that.",None),
(6,"Foi um governador de olho no comércio. Um país cansado de viver partido em dois. Um primeiro-ministro que fez uma conta. E uma igreja que guardou a própria contagem por séculos.",.7,"It was a governor with an eye on trade. A country tired of living split in two. A prime minister who did the math. And a church that kept its own count for centuries.",None),
(6,"Quando os fogos subirem aqui, na Etiópia vai ser um dia comum. Vinte e três do quarto mês de dois mil e dezenove. Eles já fizeram a festa deles.",.7,"When the fireworks go up here, it will be an ordinary day in Ethiopia. The twenty-third of the fourth month, twenty nineteen. They have already had their party.",None),
(6,"E isso não estraga a virada. Talvez até explique por que ela é bonita. O céu não obriga ninguém a recomeçar.",.6,"And that doesn't spoil the moment. Maybe it even explains why it's beautiful. The sky doesn't force anyone to start over.",None),
(6,"A gente combina uma noite, olha pro mesmo relógio e recomeça porque quer.",2.4,"We agree on a night, look at the same clock, and start over because we want to.",None),
(6,"E por que a gente faz promessa justo nessa noite? Essa é a história de sexta.",1.2,"And why do we make promises on that very night? That's Friday's story.",None),
(6,"Se você gostou, curta o vídeo e siga o PipoPop. E conte nos comentários: que dia você apagaria do calendário?",.4,"If you enjoyed it, like the video and follow PipoPop. And tell us in the comments: which day would you erase from the calendar?",None),
]
FALA_FB="Se você gostou, siga o PipoPop. E conte nos comentários: que dia você apagaria do calendário?"
CENAS=dict(calendarios=(0,7),samoa=(43,49),datas=(55,61))
CURTOS=dict(calendarios=("2026-12-30_K1","Curta e siga o PipoPop pra mais histórias assim.","Siga o PipoPop pra mais histórias assim."),
            samoa=("2026-12-31_K1","Curta e siga o PipoPop pra mais histórias assim.","Siga o PipoPop pra mais histórias assim."),
            datas=("2027-01-01_K1","Curta e siga o PipoPop pra mais histórias assim.","Siga o PipoPop pra mais histórias assim."))
if __name__=='__main__':
    print(len(L),'falas',sum(len(l[1].split()) for l in L),'palavras')
    for k,(a,b) in CENAS.items(): print(k,'|',L[a][1],'|',L[b][1],sum(len(l[1].split()) for l in L[a:b+1]))
