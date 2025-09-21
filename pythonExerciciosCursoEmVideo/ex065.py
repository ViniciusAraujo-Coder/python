opção = 'S'
contador = total  = 0
while opção in 'Ss':
    n = int(input('Digite um número: '))
    total = total + n
    contador = contador + 1

    if contador == 1:
        maior = menor = n # Inicializa maior e menor na primeira iteração
    else:
        if n > maior:
            maior = n
        if n < menor:
            menor = n

    opção = str(input('Quer continuar? [S/N] '))[0]

# Verifica se pelo menos um número foi digitado antes de calcular a média
if contador > 0:
    média = total / contador
    print('Você digitou {} números e a média foi {:.2f}'.format(contador, média))
    print('O maior valor foi {} e o menor foi {}'.format(maior, menor))
else:
    print('Nenhum número foi digitado.')
