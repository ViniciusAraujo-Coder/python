print('-'*30)
print('{}Analisador de Triângulos{}'.format('\033[1;32m', '\033[m'))
print('-'*30)

a = float(input('Primeiro segmento: '))
b = float(input('Segundo segmento: '))
c = float(input('Terceiro segmento: '))

print('-'*30)

if a < b + c and b < a + c and c < a + b:
    print('Os seguimentos acima PODEM FORMAR um triângulo ', end='')
    if a == b == c:
        print('EQUILÁTERO!')
    elif a != b != c != a:
        print('ESCALENO!')
    else:
        print('ISÓSCELES!')
else:
    print('Os seguimentos acima NÃO PODEM FORMAR triângulo')