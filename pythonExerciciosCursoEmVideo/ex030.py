numero = int(input('{}Digite um número qualquer: {}'.format('\033[1:34m', '\033[m')))
resultado = numero % 2
if resultado == 0:
    print('O número {} é {}PAR{}'.format(numero, '\033[1:35m', '\033[m'))
else:
    print('O número {} é {}IMPAR{}'.format(numero, '\033[1:35m', '\033[m'))
