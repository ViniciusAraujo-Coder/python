titulo = 'Verificador de Números Primos'

print('=' * 40)
print('{}{:^40}{}'.format('\033[1;34m', titulo, '\033[m'))
print('=' * 40)

np = int(input('Digite um número: '))
print('=' * 40)
contador = 0
caracteres_na_linha = 0

for c in range(1, np + 1):
    if np % c == 0:  # DIVISÍVEL
        contador += 1
        texto = '{}{}{}'.format('\033[1;32m', c, '\033[m')
    else:
        texto = '{}{}{}'.format('\033[1;31m', c, '\033[m')

    # Adiciona uma quebra de linha se necessário
    if caracteres_na_linha + len(str(c)) + 1 > 41:
        print()
        caracteres_na_linha = 0

    print(texto, end=' ')
    caracteres_na_linha += len(str(c)) + 1  # Conta o número e o espaço

print(' ')
print('=' * 40)
print('O número {} foi divisível {} vezes'.format(np, contador))

if contador == 2:
    print('{}Portanto, ele É PRIMO!{}'.format('\033[1;32m', '\033[m'))
else:
    print('{}Portanto, ele NÃO É PRIMO!{}'.format('\033[1;31m', '\033[m'))
