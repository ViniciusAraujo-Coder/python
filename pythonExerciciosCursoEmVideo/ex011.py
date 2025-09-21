largura = float(input('Largura da parede(m): '))
altura = float(input('Altura da parede(m): '))
area = largura * altura
tinta = area / 2 #a cada 2m² precisa de 1l de tinta
print('-'*60)
print('Sua parede tem a dimensão de {}x{} e sua àrea é de {}m².'.format(largura, altura, area))
print('Para pintar essa parede, você precisará de {}l de tinta.'.format(tinta))
print('-'*60)
print('(Tendo em vista que a cada 2m² é necessário 1l de tinta)')