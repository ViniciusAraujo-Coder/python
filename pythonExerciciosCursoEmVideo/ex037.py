print('-'*30)
print('{}Calculadora base de conversão{}'.format('\33[35m', '\033[m'))
print('-'*30)
num = int(input('Digite um número inteiro: '))
print('''Escolha uma das bases para conversão:
[ 1 ] converter para BINÁRIO
[ 2 ] converter para OCTAL
[ 3 ] converter para HEXADECIMAL''')
print('-'*30)
opção = int(input('Sua opção: '))
print('-'*30)
if opção == 1:
    print('{} convertido para BINÁRIO é igual à {}'.format(num, bin(num)[2:]))
elif opção == 2:
    print('{} convertido para BINÁRIO é igual à {}'.format(num, oct(num)[2:]))
elif opção == 3:
    print('{} convertido para BINÁRIO é igual à {}'.format(num, hex(num)[2:]))
else:
    print('Opção inválida, tente novamente!')