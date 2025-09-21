print('{}{:-^31}{}'.format('\033[1;32m', 'CALCULADORA NÚMEROS PARES', '\033[m'))
soma = 0
cont = 0
for c in range(1,7 ):
    n = int(input('Digite {} número: '.format(c)))
    if n % 2 == 0:
            soma = soma + n
            cont = cont + 1
print('Você informou {} números PARES e a soma {}'.format(cont, soma))

