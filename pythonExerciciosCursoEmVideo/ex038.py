print('-'*30)
print('{}Comparador de Números{}'.format('\033[1;32m', '\033[m'))
print('-'*30)

n1 = int(input('Digite o primeiro número: '))
n2 = int(input('Digite o segundo número: '))

print('-'*30)
if n1 > n2:
    print('{}{} é maior que {}, ou seja, o PRIMEIRO valor é maior!{}'.format('\033[1;32m', n1 , n2, '\033[m'))
elif n1 < n2:
    print('{}{} é menor que {}, ou seja, o SEGUNDO valor é maior!{}'.format('\033[1;32m', n1 , n2, '\033[m'))
else:
    print('{}{} é igual à {}, ou seja, os dois valores são IGUAIS!{}'.format('\033[1;32m', n1, n2, '\033[m'))
