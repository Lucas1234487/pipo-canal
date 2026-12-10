# Fatos (C 10/12, perception-test: ilusão do confete nos enfeites), checados em 10/12/2026 (WebSearch + WebFetch, páginas abertas)

## Bolas da mesma cor parecem de cores diferentes por causa das listras finas por cima
- Live Science, "This optical illusion tricks you into seeing different colors. How does it work?": as 12 esferas de "Confetti Spheres 5" (David Novick, UTEP) são "the same bland shade of beige"; listras verdes, vermelhas e azuis no primeiro plano cruzam as esferas e as fazem parecer vermelhas, roxas ou verdes; o fundo não muda o efeito; tirando as listras, a ilusão some; ligada à ilusão de Munker-White. https://www.livescience.com/confetti-munker-white-optical-illusion.html (aberta)
- Novick & Kitaoka, "Confetti illusions", Journal of Illusion (2021): listras de primeiro plano sobre discos da mesma cor base os fazem parecer diferentes ("appear to be shades of pink, orange, and yellow but are actually all of the same color"); é mudança de matiz aparente, não de luminância; estende a ilusão de Munker (1970); explicada por assimilação de cor (color spreading). https://www.psy.ritsumei.ac.jp/akitaoka/confetti_illusion-JOI2021-6152-Article.pdf (aberta)
- Apoio: página do Novick na UTEP, "In each illusion, the dots in the background are all the same color." https://www.utep.edu/engineering/novick/colors/confetti/confetti.html (aberta)

## Como a fala usa
- "every ball is the same plain beige": verdade no desenho (bola #E9D2B0 nas 3 e na 4ª sem listras); bate com o original (bege).
- "Each stripe leaks its color into the ball. Your brain blends them.": assimilação de cor (Novick & Kitaoka; Live Science).
- "confetti illusion": nome dado pelos autores; tela cita "Munker, 1970".
- Sem unidades de medida neste vídeo.

## Verificação no motor (o efeito acontece com as cores que vamos desenhar)
- Teste pycairo em 10/12, visto reduzido a 360x640 (tamanho de celular): bola #E9D2B0, listras #E0283C / #22A04A / #2C5BD8 de 5 px a cada 9 px (tela 1080x1920), só dentro do círculo: as bolas leem vermelha, verde e azul; sem listras, as três ficam bege iguais. Câmera parada no close para não gerar moiré.
