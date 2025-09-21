print('Analisador de Triângulos')
a = float(input('Primeiro segmento: '))
b = float(input('Segundo segmento: '))
c = float(input('Terceiro segmento: '))

if a < b + c and b < a + c and c < a + b:
    print('Os seguimentos acima PODEM FORMAR triângulo')
else:
    print('Os seguimentos acima NÃO PODEM FORMAR triângulo')