cont = soma = 0
while True:
    try:
        n = int(input('Digite um número: '))
        if n == 999:
            break
        cont += 1
        soma += n
    except ValueError:
        print("Valor inválido. Por favor, digite um número inteiro.")
print(f'Foram digitados {cont} valores, e a soma deles é igual a: {soma}')