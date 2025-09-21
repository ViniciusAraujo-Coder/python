cont = 1
while True:
    try:
        if cont == 1:  # Solicitar valor na primeira vez e quando cont for resetado
            n = int(input('Digite um valor: '))
            if n < 0:
                break

        if cont <= 10:
            print(f'{n} X {cont:2} = {n * cont:2}')
            cont += 1
        else:
            cont = 1  # Resetar cont para solicitar um novo valor
    except ValueError:
        print("Valor inválido. Por favor, digite um número inteiro.")
