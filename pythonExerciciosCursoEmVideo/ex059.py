print('-' * 40)
print('{}Operações Matemáticas com Menu{}'.format('\033[1;35m', '\033[m'))
print('-' * 40)

menu = '''Digite a opção referente à operação desejada:
[ 1 ] Somar
[ 2 ] Multiplicar
[ 3 ] Maior ou Menor
[ 4 ] Mostrar Menu Novamente
[ 5 ] Sair do programa'''

print(menu)
opção = 0

while opção != 5:
    opção = int(input('>>>>> Opção: '))
    print('-' * 40)
    if opção == 1:
        n1 = int(input('Primeiro Valor: '))
        n2 = int(input('Segundo Valor: '))
        soma = n1 + n2
        print('A soma dos números {} e {} é: {}{}{}'.format(n1, n2, '\033[1;31m', soma, '\033[m'))
        print('-' * 40)

    elif opção == 2:
        n1 = int(input('Primeiro Valor: '))
        n2 = int(input('Segundo Valor: '))
        multiplicação = n1 * n2
        print('A multiplicação dos números {} e {} é: {}{}{}'.format(n1, n2, '\033[1;31m', multiplicação, '\033[m'))
        print('-' * 40)

    elif opção == 3:
        n1 = int(input('Primeiro Valor: '))
        n2 = int(input('Segundo Valor: '))
        if n1 > n2:
            maior = n1
            print('Entre {} e {} o maior é: {}{}{}'.format(n1, n2, '\033[1;31m', n1, '\033[m'))
        elif n2 > n1:
            maior = n2
            print('Entre {} e {} o maior é: {}{}{}'.format(n1, n2, '\033[1;31m', n2, '\033[m'))
        else:
            print('{}Não há maior, ambos são iguais{}'.format('\033[1;31m', '\033[m'))
        print('-' * 40)

    elif opção == 4:
        print(menu)
    elif opção == 5:
        print('Finalizando...')
        print('-' * 40)
    else:
        print('Opção inválida. Tente novamente.')
        print('-' * 40)

print('Fim do programa. Volte sempre!')
