frase = str(input('Digite uma frase: ')).strip().upper()
palavras = frase.split()
junto = ''.join(palavras)
inverso = ''

for letra in range(len(junto) -1, -1, -1):
    inverso = inverso + junto[letra]

print('{} escrito ao contrário é {}'.format(junto, inverso))
if inverso == junto:
    print('Portanto, É UM PALÍNDROMO')
else:
    print('Portanto, NÃO É UM PALÍNDROMO')