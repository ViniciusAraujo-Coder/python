print('-' * 45)
print('{}Soma de valores ímpares e múltiplos de três{}'.format('\033[1;32m', '\033[m'))
print('-' * 45)

soma = 0 #Acumulador normalmente soma um valor
contador = 0 #Contador normalmente soma 1
for n in range(1, 501, 2):
    if n % 3 == 0:
        contador = contador + 1 #Sempre que ele achar um valor primo e multiplo ele soma 1.
        soma = soma + n #Sempre que ele achar um valor primo e multiplo ele soma ao anterior.
print('A soma de todos os {} valores solicitados é: {}'.format(contador, soma))